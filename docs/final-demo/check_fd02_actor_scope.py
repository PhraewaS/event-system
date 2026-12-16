"""Check only the source actor flag using synthetic in-memory SQLite values.

No connection, full baseline script, PostgreSQL parser or live data is used.
The NULL/AND/OR cases follow PostgreSQL17's documented three-valued truth table.
"""
import json
from pathlib import Path
import re
import sqlite3
import sys


def check(sql_path):
    source = sql_path.read_text(encoding='utf-8')
    matches = re.findall(
        r'(\(r\.checked_in_by IS NULL OR.*?\))\s+AS actor_within_synthetic_scope',
        source, re.S,
    )
    if len(matches) != 1:
        raise ValueError('Expected exactly one actor scope flag in the SQL source')
    cases = [
        ('no actor', None, None, None, True),
        ('synthetic organizer', 'synthetic-id', 'ORGANIZER', 'ORGANIZER', True),
        ('outside organizer', 'outside-id', None, 'ORGANIZER', False),
        ('missing actor join', 'missing-id', None, None, False),
        ('synthetic participant actor', 'synthetic-id', 'PARTICIPANT', 'PARTICIPANT', False),
        ('organizer alias with wrong actual role', 'synthetic-id', 'ORGANIZER', 'PARTICIPANT', False),
        ('organizer alias with missing actual role', 'synthetic-id', 'ORGANIZER', None, False),
    ]
    query = '''WITH r(checked_in_by) AS (VALUES (?)),
        ca(expected_role) AS (VALUES (?)), actor(role) AS (VALUES (?))
        SELECT ''' + matches[0] + ' FROM r CROSS JOIN ca CROSS JOIN actor'
    results = []
    with sqlite3.connect(':memory:') as connection:
        connection.execute('PRAGMA query_only=ON')
        for name, actor_id, alias_role, actual_role, expected in cases:
            value = connection.execute(query, (actor_id, alias_role, actual_role)).fetchone()[0]
            actual = None if value is None else bool(value)
            results.append({'case': name, 'expected': expected, 'actual': actual,
                            'passed': value in (0, 1) and actual is expected})
    print(json.dumps({'engine': 'SQLite in-memory; source expression only', 'cases': results}, indent=2))
    return all(result['passed'] for result in results)


if __name__ == '__main__':
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name('fd02-baseline-readonly.sql')
    sys.exit(0 if check(path) else 1)
