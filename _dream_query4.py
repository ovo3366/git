import sqlite3
import json

conn = sqlite3.connect(r'C:\Users\ioioi\.local\share\mimocode\mimocode.db')
c = conn.cursor()

# Get user text parts from the reorg session
print("=== USER TEXT PARTS FROM REORG SESSION ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    JOIN message m ON p.message_id = m.id
    WHERE p.session_id = 'ses_0e4e25086ffePoSuyvmZ3QbqPd'
    AND json_extract(m.data, '$.role') = 'user'
    AND json_extract(p.data, '$.type') = 'text'
    ORDER BY p.time_created
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    text = d.get('text', '')
    # Skip system reminders
    if '<system-reminder>' in text:
        text = text[:100] + '...'
    print(f"\n  User part @ {ts}: {text[:300]}")

# Get user text parts from the bug fix session
print("\n\n=== USER TEXT PARTS FROM BUG FIX SESSION ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    JOIN message m ON p.message_id = m.id
    WHERE p.session_id = 'ses_0e63d9947ffev3w7WVIeTMmKLw'
    AND json_extract(m.data, '$.role') = 'user'
    AND json_extract(p.data, '$.type') = 'text'
    ORDER BY p.time_created
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    text = d.get('text', '')
    if '<system-reminder>' in text:
        text = text[:100] + '...'
    print(f"\n  User part @ {ts}: {text[:300]}")

# Get user text parts from the optimization session
print("\n\n=== USER TEXT PARTS FROM OPTIMIZATION SESSION ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    JOIN message m ON p.message_id = m.id
    WHERE p.session_id = 'ses_0e3cd12efffeizxhgcY7zvzECf'
    AND json_extract(m.data, '$.role') = 'user'
    AND json_extract(p.data, '$.type') = 'text'
    ORDER BY p.time_created
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    text = d.get('text', '')
    if '<system-reminder>' in text:
        text = text[:100] + '...'
    print(f"\n  User part @ {ts}: {text[:300]}")

# Get user text parts from the white frame session
print("\n\n=== USER TEXT PARTS FROM WHITE FRAME SESSION ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    JOIN message m ON p.message_id = m.id
    WHERE p.session_id = 'ses_0e1de0db5ffeHVDlAvCkWL0JJg'
    AND json_extract(m.data, '$.role') = 'user'
    AND json_extract(p.data, '$.type') = 'text'
    ORDER BY p.time_created
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    text = d.get('text', '')
    if '<system-reminder>' in text:
        text = text[:100] + '...'
    print(f"\n  User part @ {ts}: {text[:300]}")

# Get all assistant text parts with tool calls from the reorg session to understand what was done
print("\n\n=== ASSISTANT TOOL CALLS FROM REORG SESSION ===")
c.execute("""
    SELECT p.id, p.time_created, p.data
    FROM part p
    WHERE p.session_id = 'ses_0e4e25086ffePoSuyvmZ3QbqPd'
    AND json_extract(p.data, '$.type') = 'tool'
    ORDER BY p.time_created
""")
for row in c.fetchall():
    pid, ts, data = row
    d = json.loads(data) if data else {}
    tool = d.get('tool', '')
    state = d.get('state', {})
    inp = state.get('input', {})
    out = state.get('output', '')
    status = state.get('status', '')
    if tool in ('write', 'edit', 'bash'):
        inp_preview = json.dumps(inp, ensure_ascii=False)[:200] if inp else ''
        print(f"\n  Tool {tool} @ {ts} (status={status})")
        print(f"    Input: {inp_preview}")
        if out and status == 'completed':
            print(f"    Output: {str(out)[:150]}")

conn.close()
