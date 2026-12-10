# Turns the cached TOC block into a real Word TOC field and drops ZIP directory entries.
import sys, zipfile, re, shutil
src, dst = sys.argv[1], sys.argv[2]
zin = zipfile.ZipFile(src); items = {n: zin.read(n) for n in zin.namelist()}
x = items["word/document.xml"].decode("utf8")
def para_with(marker):
    i = x.index(marker); a = x.rindex("<w:p>", 0, i) if "<w:p>" in x[:i] else None
    a = max(x.rfind("<w:p>", 0, i), x.rfind("<w:p ", 0, i)); b = x.index("</w:p>", i) + 6; return a, b
a, b = para_with("@@TOCSTART@@")
x = x[:a] + '<w:p><w:r><w:fldChar w:fldCharType="begin"/></w:r><w:r><w:instrText xml:space="preserve"> TOC \\o "1-2" \\h \\z \\u </w:instrText></w:r><w:r><w:fldChar w:fldCharType="separate"/></w:r></w:p>' + x[b:]
a, b = para_with("@@TOCEND@@")
x = x[:a] + '<w:p><w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>' + x[b:]
items["word/document.xml"] = x.encode("utf8")
with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED) as z:
    for n, v in items.items():
        if not n.endswith("/"): z.writestr(n, v)
print("post ok")
