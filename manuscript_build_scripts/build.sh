set -e
S=/root/.claude/skills/synced/a851d330-5975-474a-8f02-e9966d02c96d_3b184156-c814-40fb-91f9-db9a8bf3e137/docx
python3 ms_content.py
for pass in 1 2 3; do
  node render.js content.json pages.json m.docx >/dev/null
  python3 post.py m.docx mf.docx >/dev/null
  timeout 300 python3 $S/scripts/office/soffice.py --headless --convert-to pdf mf.docx >/dev/null 2>&1
  python3 pages.py mf.pdf m.docx.entries.json pages_new.json
  if cmp -s pages.json pages_new.json; then echo "stable after pass $pass"; break; fi
  cp pages_new.json pages.json
done
