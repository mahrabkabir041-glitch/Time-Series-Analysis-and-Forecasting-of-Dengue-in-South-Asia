# Finds the printed page number of every heading, table and figure caption in the rendered PDF.
import sys, json, subprocess, re
pdf, entries_f, out = sys.argv[1:4]
E = json.load(open(entries_f))
n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout).group(1))
pages = [subprocess.run(["pdftotext", "-layout", "-f", str(i), "-l", str(i), pdf, "-"], capture_output=True, text=True).stdout for i in range(1, n + 1)]
lines = [[re.sub(r"\s+", " ", l).strip() for l in p.splitlines()] for p in pages]
def is_entry(l): return bool(re.search(r"\.{4,}|…{2,}", l))
def find(text, start):
    t = re.sub(r"\s+", " ", text).strip()[:45]
    for i in range(start, n):
        for l in lines[i]:
            if l.startswith(t) and not is_entry(l) and (len(t) >= 15 or l == text):
                return i
    return None
# body start = page of first numbered chapter heading
res = {}; cur = 1
toc = E["toc"]
first_body = None
for e in toc:
    i = find(e["text"], cur)
    if i is None: print("NOT FOUND", e["text"]); continue
    cur = i; res["h:" + e["text"]] = i
    if first_body is None and re.match(r"^1\. ", e["text"]): first_body = i
def roman(k):
    vals = [(10, "x"), (9, "ix"), (5, "v"), (4, "iv"), (1, "i")]; s = ""
    for v, r in vals:
        while k >= v: s += r; k -= v
    return s
def printed(i): return str(i - first_body + 1) if i >= first_body else roman(i)  # page 1 (title) is index 0; abstract index 1 -> i
out_ = {k: printed(v) for k, v in res.items()}
cur = first_body
for t in E["lot"] + E["lof"]:
    cur0 = first_body
    i = None
    for j in range(cur0, n):
        if t in lines[j]: i = j; break
    if i is None: print("NOT FOUND", t); continue
    out_[t] = printed(i)
json.dump(out_, open(out, "w"), indent=0)
print("first body page index", first_body, "entries", len(out_))
