// Renders plos.json to a PLOS NTD-style manuscript: double spacing, continuous line numbers, page numbers,
// Vancouver references, table titles above / legends below, figure captions after the citing paragraph.
const fs = require("fs");
const { Document, Packer, Paragraph, TextRun, AlignmentType, Table, TableRow, TableCell, WidthType, BorderStyle, ImageRun, Footer,
  PageNumber, ExternalHyperlink, VerticalAlign, LineNumberRestartFormat, HeadingLevel, PageBreak } = require("docx");
const C = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const OUT = process.argv[3];
const FONT = "Times New Roman", TW = 9360, DBL = 480; // US Letter, 1" margins

function runs(text, o = {}) {
  const out = []; const re = /(\*\*[^*]+\*\*|\*[^*]+\*|https?:\/\/[^\s)\]]+)/g; let last = 0, m;
  const mk = (t, extra = {}) => new TextRun({ text: t, font: FONT, size: o.size || 24, bold: o.bold, italics: o.italics, ...extra });
  while ((m = re.exec(text))) {
    if (m.index > last) out.push(mk(text.slice(last, m.index)));
    const s = m[0];
    if (s.startsWith("**")) out.push(mk(s.slice(2, -2), { bold: true }));
    else if (s.startsWith("*")) out.push(mk(s.slice(1, -1), { italics: !o.italics }));
    else out.push(new ExternalHyperlink({ link: s, children: [mk(s, { style: "Hyperlink" })] }));
    last = m.index + s.length;
  }
  if (last < text.length) out.push(mk(text.slice(last)));
  return out;
}
const para = (children, o = {}) => new Paragraph({ children, alignment: o.align, spacing: { before: o.before || 0, after: o.after || 0, line: o.line || DBL }, keepNext: o.keepNext, pageBreakBefore: o.pb });
const P = (t, o = {}) => para(runs(t, o), o);
const HEAD = { 1: 36, 2: 32, 3: 28 };
const H = (t, l, o = {}) => new Paragraph({ heading: l === 1 ? HeadingLevel.HEADING_1 : l === 2 ? HeadingLevel.HEADING_2 : HeadingLevel.HEADING_3, keepNext: true,
  spacing: { before: 240, after: 0, line: DBL }, pageBreakBefore: o.pb, children: [new TextRun({ text: t, bold: true, font: FONT, size: HEAD[l] })] });

function pngSize(p) { const b = fs.readFileSync(p); return [b.readUInt32BE(16), b.readUInt32BE(20)]; }
const NB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" }, RB = { style: BorderStyle.SINGLE, size: 8, color: "000000" };
function table(b) {
  const tot = b.widths.reduce((a, x) => a + x, 0);
  let w = b.widths.map(x => Math.floor(x / tot * TW)); w[w.length - 1] += TW - w.reduce((a, x) => a + x, 0);
  const sz = (b.font || 9) * 2;
  const cell = (txt, j, head, lastRow) => new TableCell({ width: { size: w[j], type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
    margins: { top: 30, bottom: 30, left: 70, right: 70 }, borders: { top: NB, left: NB, right: NB, bottom: (head || lastRow) ? RB : NB },
    children: [new Paragraph({ alignment: j === 0 ? AlignmentType.LEFT : AlignmentType.CENTER, spacing: { before: 0, after: 0, line: 240 }, children: runs(txt, { size: sz, bold: head }) })] });
  const rows = [new TableRow({ tableHeader: true, cantSplit: true, children: b.header.map((h, j) => cell(h, j, true, false)) })];
  b.rows.forEach((r, i) => rows.push(new TableRow({ cantSplit: true, children: r.map((x, j) => cell(x, j, false, i === b.rows.length - 1)) })));
  const out = [para([new TextRun({ text: b.label + ". ", bold: true, font: FONT, size: 24 }), ...runs(b.title, { bold: true })], { before: 240, keepNext: true }),
    new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: w, borders: { top: RB, bottom: RB, left: NB, right: NB, insideHorizontal: NB, insideVertical: NB }, rows })];
  if (b.note) out.push(para(runs(b.note, { size: 20 }), { line: 240, before: 60, after: 240 }));
  return out;
}
function figure(b) {
  const [pw, ph] = pngSize(b.path); const wpx = 6.3 * 96, hpx = Math.round(wpx * ph / pw);
  return [new Paragraph({ alignment: AlignmentType.CENTER, keepNext: true, spacing: { before: 240, after: 120 },
      children: [new ImageRun({ type: "png", data: fs.readFileSync(b.path), transformation: { width: wpx, height: hpx } })] }),
    para([new TextRun({ text: b.label + ". ", bold: true, font: FONT, size: 24 }), ...runs(b.title, { bold: true }), ...(b.legend ? [new TextRun({ text: " ", font: FONT, size: 24 }), ...runs(b.legend)] : [])], { after: 240 })];
}

const body = [];
// title page
body.push(P(C.title, { bold: true, size: 36, after: 240 }));
body.push(P("Short title: " + C.short_title, { after: 240 }));
body.push(P(C.authors.join(", "), { bold: true, after: 240 }));
C.affil.forEach(a => body.push(P(a)));
body.push(P(C.corresp, { before: 240 }));
if (C.emails) body.push(P(C.emails));
// abstract
body.push(H("Abstract", 1, { pb: true }));
C.abstract.forEach(([h, t]) => { body.push(H(h, 2)); body.push(P(t)); });
body.push(H("Author summary", 1));
body.push(P(C.author_summary));
// body
let first = true;
C.body.forEach(b => {
  if (b.t === "h1") { body.push(H(b.text, 1, { pb: first })); first = false; }
  else if (b.t === "h2") body.push(H(b.text, 2));
  else if (b.t === "h3") body.push(H(b.text, 3));
  else if (b.t === "p") body.push(P(b.text));
  else if (b.t === "table") body.push(...table(b));
  else if (b.t === "fig") body.push(...figure(b));
});
body.push(H("References", 1, { pb: true }));
C.refs.forEach(r => body.push(P(r)));
body.push(H("Supporting information", 1));
C.si.forEach(([t, d]) => body.push(para([...runs(t, { bold: true }), new TextRun({ text: " ", font: FONT, size: 24 }), ...runs(d)], { after: 120 })));
body.push(H("Declarations", 1, { pb: true }));
body.push(P("*These statements must also be entered in the PLOS submission system.*"));
C.statements.forEach(([h, t]) => { body.push(H(h, 2)); body.push(P(t)); });

const doc = new Document({
  styles: { default: { document: { run: { font: FONT, size: 24 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 36, bold: true }, paragraph: { spacing: { before: 240, after: 0 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 32, bold: true }, paragraph: { spacing: { before: 240, after: 0 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 28, bold: true }, paragraph: { spacing: { before: 240, after: 0 }, keepNext: true, outlineLevel: 2 } }] },
  sections: [{ properties: { page: { size: { width: 12240, height: 15840 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } },
      lineNumbers: { countBy: 1, restart: LineNumberRestartFormat.CONTINUOUS, distance: 360 } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 24 })] })] }) },
    children: body }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(OUT, b));
