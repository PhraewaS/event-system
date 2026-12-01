ALTER TABLE registrations ADD COLUMN checked_in_at timestamptz;
ALTER TABLE registrations ADD COLUMN checked_in_by uuid REFERENCES users(id) ON DELETE RESTRICT;
ALTER TABLE registrations ADD CONSTRAINT registrations_attendance_state CHECK (
  (checked_in_at IS NULL AND checked_in_by IS NULL) OR
  (checked_in_at IS NOT NULL AND checked_in_by IS NOT NULL AND status='ACTIVE')
);
