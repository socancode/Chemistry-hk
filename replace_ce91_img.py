import re
from pathlib import Path
p=Path('sq.html')
s=p.read_text(encoding='utf-8')
pattern=r'(<h2 id="ce91_04a">\s*CE91_04a\s*</h2>\s*<p>\s*A student used[\s\S]*?formula of an oxide of iron\.</p>\s*)(<p>[\s\S]*?</p>)'
newimg='''<p><img role="img" aria-label="image" src="assets/images/CE91_04a_L.png" alt="image" /></p>'''
new=s
m=re.search(pattern,s,flags=re.IGNORECASE)
if not m:
    print('Pattern not found, aborting')
else:
    new = s[:m.start(2)] + newimg + s[m.end(2):]
    p.write_text(new,encoding='utf-8')
    print('Replaced CE91_04a image block')
