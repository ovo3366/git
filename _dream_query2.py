import sqlite3
import json

conn = sqlite3.connect(r'C:\Users\ioioi\.local\share\mimocode\mimocode.db')
c = conn.cursor()

# Find sessions related to image processing
print("=== ALL IMAGE PROCESSING RELATED SESSIONS ===")
c.execute("""
    SELECT s.id, s.title, s.time_created, s.directory
    FROM session s
    WHERE s.title LIKE '%图像%' OR s.title LIKE '%image%' OR s.title LIKE '%优化%' OR s.title LIKE '%白%' OR s.title LIKE '%checkpoint%' OR s.directory LIKE '%image%'
    ORDER BY s.time_created DESC
""")
for row in c.fetchall():
    sid, title, ts, directory = row
    print(f"\nSession: {sid}")
    print(f"  Title: {title[:80]}")
    print(f"  Time: {ts}")
    print(f"  Dir: {directory}")

# Get user messages from the reorganization session (ses_0e4e25086ffePoSuyvmZ3QbqPd)
print("\n\n=== USER MESSAGES FROM REORG SESSION ===")
c.execute("""
    SELECT m.id, m.time_created, m.data
    FROM message m
    WHERE m.session_id = 'ses_0e4e25086ffePoSuyvmZ3QbqPd'
    AND json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created
""")
for row in c.fetchall():
    mid, ts, data = row
    d = json.loads(data) if data else {}
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    print(f"\n  User @ {ts}: {str(content)[:300]}")

# Get user messages from the bug fix session (ses_0e63d9947ffev3w7WVIeTMmKLw)
print("\n\n=== USER MESSAGES FROM BUG FIX SESSION ===")
c.execute("""
    SELECT m.id, m.time_created, m.data
    FROM message m
    WHERE m.session_id = 'ses_0e63d9947ffev3w7WVIeTMmKLw'
    AND json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created
""")
for row in c.fetchall():
    mid, ts, data = row
    d = json.loads(data) if data else {}
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    print(f"\n  User @ {ts}: {str(content)[:300]}")

# Get user messages from the optimization session (ses_0e3cd12efffeizxhgcY7zvzECf)
print("\n\n=== USER MESSAGES FROM OPTIMIZATION SESSION ===")
c.execute("""
    SELECT m.id, m.time_created, m.data
    FROM message m
    WHERE m.session_id = 'ses_0e3cd12efffeizxhgcY7zvzECf'
    AND json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created
""")
for row in c.fetchall():
    mid, ts, data = row
    d = json.loads(data) if data else {}
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    print(f"\n  User @ {ts}: {str(content)[:300]}")

# Get user messages from the white frame session (ses_0e1de0db5ffeHVDlAvCkWL0JJg)
print("\n\n=== USER MESSAGES FROM WHITE FRAME SESSION ===")
c.execute("""
    SELECT m.id, m.time_created, m.data
    FROM message m
    WHERE m.session_id = 'ses_0e1de0db5ffeHVDlAvCkWL0JJg'
    AND json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created
""")
for row in c.fetchall():
    mid, ts, data = row
    d = json.loads(data) if data else {}
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    print(f"\n  User @ {ts}: {str(content)[:300]}")

# Check for any user rules/preferences across sessions
print("\n\n=== USER RULES/DECISIONS SEARCH ===")
c.execute("""
    SELECT m.id, m.session_id, m.time_created, m.data
    FROM message m
    WHERE json_extract(m.data, '$.role') = 'user'
    ORDER BY m.time_created DESC LIMIT 50
""")
for row in c.fetchall():
    mid, sid, ts, data = row
    d = json.loads(data) if data else {}
    content = d.get('content', '')
    if isinstance(content, list):
        text_parts = [p.get('text', '') for p in content if isinstance(p, dict) and p.get('type') == 'text']
        content = ' '.join(text_parts)
    text = str(content)
    # Look for rule-like patterns
    keywords = ['always', 'never', 'remember', '规则', '必须', '不要', '不需要', '记住', '希望', '请', '帮我', '按']
    if any(kw in text.lower() for kw in keywords):
        print(f"\n  Session {sid[:20]}... @ {ts}: {text[:200]}")

conn.close()
