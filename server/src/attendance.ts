import type {Pool} from 'pg';
import {AppError} from './errors.js';

// Fixed internal SQL, shared with real-PostgreSQL boundary tests. Keep both
// timestamps in PostgreSQL: JS Date would truncate their microseconds.
export const checkInOpenPredicate='observed_at >= starts_at';

export async function checkInParticipant(pool:Pool,eventId:string,registrationId:string,organizerId:string){
  const client=await pool.connect();
  try{
    await client.query('BEGIN');
    // All allocation/lifecycle writers also serialize on Event. Never acquire a
    // Participant lock after this lock: their order is Participant -> Event.
    const event=await client.query('SELECT id FROM events WHERE id=$1 AND organizer_id=$2 FOR UPDATE',[eventId,organizerId]);
    if(!event.rowCount)throw new AppError(404,'NOT_FOUND','Event not found.');
    const result=await client.query('SELECT status, checked_in_at FROM registrations WHERE id=$1 AND event_id=$2',[registrationId,eventId]);
    if(!result.rowCount)throw new AppError(404,'NOT_FOUND','Registration not found.');
    if(result.rows[0].status!=='ACTIVE')throw new AppError(409,'REGISTRATION_NOT_ACTIVE','Only active registrations can be checked in.');
    // Evaluate after acquiring the Event lock, not before waiting for it.
    const eligibility=await client.query(`SELECT ${checkInOpenPredicate} AS open FROM
      (SELECT clock_timestamp() AS observed_at,starts_at FROM events WHERE id=$1) AS boundary`,[eventId]);
    if(!result.rows[0].checked_in_at&&!eligibility.rows[0].open)throw new AppError(409,'CHECK_IN_NOT_OPEN','Check-in opens when the event starts.');
    const saved=await client.query(`UPDATE registrations SET
      checked_in_at=COALESCE(checked_in_at,clock_timestamp()), checked_in_by=COALESCE(checked_in_by,$3)
      WHERE id=$1 AND event_id=$2 RETURNING id,checked_in_at AS "checkedInAt",checked_in_by AS "checkedInBy"`,[registrationId,eventId,organizerId]);
    await client.query('COMMIT');
    return saved.rows[0];
  }catch(error){await client.query('ROLLBACK');throw error;}finally{client.release();}
}

export async function attendanceReport(pool:Pool,eventId:string,organizerId:string){
  // One SQL snapshot keeps counts and percentage consistent with one another.
  const result=await pool.query(`SELECT e.id AS "eventId",
    count(r.id) FILTER (WHERE r.status='ACTIVE')::int AS "activeRegistered",
    count(r.id) FILTER (WHERE r.status='ACTIVE' AND r.checked_in_at IS NOT NULL)::int AS "checkedIn",
    count(r.id) FILTER (WHERE r.status='ACTIVE' AND r.checked_in_at IS NULL)::int AS "notCheckedIn",
    COALESCE(round(100.0 * count(r.id) FILTER (WHERE r.status='ACTIVE' AND r.checked_in_at IS NOT NULL)
      / NULLIF(count(r.id) FILTER (WHERE r.status='ACTIVE'),0),2),0)::double precision AS "attendancePercent"
    FROM events e LEFT JOIN registrations r ON r.event_id=e.id
    WHERE e.id=$1 AND e.organizer_id=$2 GROUP BY e.id`,[eventId,organizerId]);
  if(!result.rowCount)throw new AppError(404,'NOT_FOUND','Event not found.');
  return result.rows[0];
}
