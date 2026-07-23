import sqlite3
import json

conn = sqlite3.connect(r'C:\Users\ioioi\.local\share\mimocode\mimocode.db')
c = conn.cursor()

# Look at raw message data format
print("=== RAW MESSAGE DATA SAMPLES ===")
c.execute("""
    SELECT m.id, m.session_id, m.time_created, m.data
    FROM message m
    WHERE json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created DESC LIMIT 10
""")
for row in c.fetchall():
    mid, sid, ts, data = row
    d = json.loads(data) if data else {}
    print(f"\nMsg {mid} (session={sid[:20]}...)")
    print(f"  Keys: {list(d.keys())}")
    print(f"  Full data: {json.dumps(d, ensure_ascii=False)[:500]}")

# Look at parts associated with user messages
print("\n\n=== PARTS FOR USER MESSAGES ===")
c.execute("""
    SELECT p.id, p.message_id, p.session_id, p.time_created, p.data
    FROM part p
    JOIN message m ON p.message_id = m.id
    WHERE json_extract(m.data, '$.role') = 'user'
    ORDER BY p.time_created DESC LIMIT 10
""")
for row in c.fetchall():
    pid, mid, sid, ts, data = row
    d = json.loads(data) if data else {}
    print(f"\nPart {pid} (msg={mid[:20]}..., session={sid[:20]}...)")
    print(f"  Type: {d.get('type', '?')}")
    print(f"  Keys: {list(d.keys())}")
    print(f"  Full: {json.dumps(d, ensure_ascii=False)[:500]}")

# Check parts from the reorg session
print("\n\n=== PARTS FROM REORG SESSION ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    WHERE p.session_id = 'ses_0e4e25086ffePoSuyvmZ3QbqPd'
    ORDER BY p.time_created LIMIT 30
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    ptype = d.get('type', '?')
    text = d.get('text', '')[:150] if d.get('text') else ''
    tool = d.get('tool', '')
    state = d.get('state', {})
    state_preview = json.dumps(state, ensure_ascii=False)[:150] if state else ''
    print(f"\n  Part {pid} (type={ptype}, msg={mid[:20] if mid else 'none'}...)")
    if text:
        print(f"    Text: {text}")
    if tool:
        print(f"    Tool: {tool}")
        print(f"    State: {state_preview}")

# Check parts from the bug fix session
print("\n\n=== PARTS FROM BUG FIX SESSION (text only) ===")
c.execute("""
    SELECT p.id, p.message_id, p.time_created, p.data
    FROM part p
    WHERE p.session_id = 'ses_0e63d9947ffev3w7WVIeTMmKLw'
    AND json_extract(p.data, '$.type') = 'text'
    ORDER BY p.time_created LIMIT 20
""")
for row in c.fetchall():
    pid, mid, ts, data = row
    d = json.loads(data) if data else {}
    text = d.get('text', '')[:200]
    print(f"\n  Part {pid}: {text}")

conn.close()
