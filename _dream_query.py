import sqlite3
import json

conn = sqlite3.connect(r'C:\Users\ioioi\.local\share\mimocode\mimocode.db')
c = conn.cursor()

# Get recent sessions with project info
print("=== RECENT SESSIONS ===")
c.execute("""
    SELECT s.id, s.title, s.time_created, s.directory, s.project_id, p.name
    FROM session s
    LEFT JOIN project p ON s.project_id = p.id
    ORDER BY s.time_created DESC LIMIT 15
""")
for row in c.fetchall():
    sid, title, ts, directory, pid, pname = row
    print(f"\nSession: {sid}")
    print(f"  Title: {title}")
    print(f"  Time: {ts}")
    print(f"  Dir: {directory}")
    print(f"  Project: {pname} ({pid})")

# Get current project's sessions
print("\n\n=== CURRENT PROJECT SESSIONS ===")
c.execute("""
    SELECT s.id, s.title, s.time_created
    FROM session s
    WHERE s.directory LIKE '%image_processing%' OR s.directory LIKE '%git_demo%'
    ORDER BY s.time_created DESC LIMIT 10
""")
for row in c.fetchall():
    sid, title, ts = row
    print(f"\nSession: {sid} | {title} | {ts}")

# Get recent messages
print("\n\n=== RECENT MESSAGES (last 20) ===")
c.execute("""
    SELECT m.id, m.session_id, m.agent_id, m.time_created, m.data
    FROM message m
    ORDER BY m.time_created DESC LIMIT 20
""")
for row in c.fetchall():
    mid, sid, aid, ts, data = row
    d = json.loads(data) if data else {}
    role = d.get('role', '?')
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    content_preview = str(content)[:200] if content else ''
    print(f"\n  Msg {mid} (session={sid[:20]}..., role={role}, agent={aid or 'main'})")
    print(f"    Time: {ts}")
    print(f"    Content: {content_preview}")

# Get parts for recent sessions
print("\n\n=== RECENT PARTS (last 30) ===")
c.execute("""
    SELECT p.id, p.message_id, p.session_id, p.time_created, p.data
    FROM part p
    ORDER BY p.time_created DESC LIMIT 30
""")
for row in c.fetchall():
    pid, mid, sid, ts, data = row
    d = json.loads(data) if data else {}
    ptype = d.get('type', '?')
    tool = d.get('tool', '')
    text = d.get('text', '')[:120] if d.get('text') else ''
    state = d.get('state', {})
    state_preview = json.dumps(state, ensure_ascii=False)[:120] if state else ''
    print(f"\n  Part {pid} (msg={mid[:20] if mid else 'none'}..., session={sid[:20] if sid else 'none'}..., type={ptype})")
    print(f"    Time: {ts}")
    if tool:
        print(f"    Tool: {tool}")
        print(f"    State: {state_preview}")
    if text:
        print(f"    Text: {text}")

conn.close()
