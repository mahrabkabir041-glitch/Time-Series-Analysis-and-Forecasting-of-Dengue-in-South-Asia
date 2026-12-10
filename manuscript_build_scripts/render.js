// Renders content.json into the manuscript .docx. Usage: node render.js content.json pages.json out.docx
const fs = require("fs");
const d = require("docx");
const { Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType, Table, TableRow, TableCell, WidthType, BorderStyle,
  ImageRun, Footer, PageNumber, NumberFormat, SectionType, TabStopType, LevelFormat, ExternalHyperlink, PageBreak, VerticalAlign, Tab } = d;

const C = JSON.parse(fs.readFileSync(process.argv[2], "utf8"));
const PAGES = fs.existsSync(process.argv[3]) ? JSON.parse(fs.readFileSync(process.argv[3], "utf8")) : {};
const OUT = process.argv[4];
const FONT = "Times New Roman", TW = 9026; // text width (A4, 1" margins)

// ---------------------------------------------------------------- numbering of headings, tables, figures, equations
let ch = 0, sec = 0, sub = 0, tabN = 0, figN = 0, eqN = 0, appLetter = "";
const refs = {}; const tocEntries = []; const lot = []; const lof = [];
function label(b, inApp) {
  if (b.t === "h1") {
    if (b.appendix) { appLetter = b.text.match(/^Appendix ([A-Z])/)[1]; tabN = 0; figN = 0; b.label = b.text; }
    else if (b.num === false) { b.label = b.text; }
    else { ch++; sec = 0; tabN = 0; figN = 0; eqN = 0; b.label = `${ch}. ${b.text}`; }
    tocEntries.push({ lvl: 1, text: b.label });
  } else if (b.t === "h2") { sec++; sub = 0; b.label = `${ch}.${sec} ${b.text}`; tocEntries.push({ lvl: 2, text: b.label }); }
  else if (b.t === "h3") { sub++; b.label = `${ch}.${sec}.${sub} ${b.text}`; }
  else if (b.t === "table") { tabN++; b.num = inApp ? `${appLetter}${tabN}` : `${ch}.${tabN}`; refs["tab:" + b.key] = `Table ${b.num}`; lot.push({ text: `Table ${b.num}`, title: b.title }); }
  else if (b.t === "fig") { figN++; b.num = inApp ? `${appLetter}${figN}` : `${ch}.${figN}`; refs["fig:" + b.key] = `Figure ${b.num}`; lof.push({ text: `Figure ${b.num}`, title: b.title }); }
  else if (b.t === "eq") { eqN++; b.num = `${ch}.${eqN}`; if (b.key) refs["eq:" + b.key] = b.num; }
}
const front = [{ t: "h1", text: "Abstract", num: false }, { t: "h1", text: "List of Tables", num: false }, { t: "h1", text: "List of Figures", num: false }, { t: "h1", text: "List of Abbreviations", num: false }];
front[0].first = true; C.body[0].first = true;
front.forEach(b => label(b, false));
C.body.forEach(b => label(b, false));
const refsHead = { t: "h1", text: "References", num: false }; label(refsHead, false);
C.appendix.forEach(b => label(b, true));

function sub_(s) { return s.replace(/\{(tab|fig|eq):([A-Za-z0-9_]+)\}/g, (m, k, n) => { const r = refs[`${k}:${n}`]; if (!r) { console.error("missing ref", m); return m; } return r; }); }

// ---------------------------------------------------------------- inline markup: **bold**, *italic*, URLs
function runs(text, o = {}) {
  text = sub_(text);
  const out = []; const re = /(\*\*[^*]+\*\*|\*[^*]+\*|https?:\/\/\S+)/g; let last = 0, m;
  const mk = (t, extra = {}) => new TextRun({ text: t, font: o.font || FONT, size: o.size || 24, bold: o.bold, italics: o.italics, ...extra });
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
const P = (text, opts = {}) => new Paragraph({ children: runs(text, opts), alignment: opts.align, indent: opts.indent, spacing: opts.spacing, keepNext: opts.keepNext, style: opts.style });

// ---------------------------------------------------------------- blocks
let listInst = 0;
function pngSize(p) { const b = fs.readFileSync(p); return [b.readUInt32BE(16), b.readUInt32BE(20)]; }
const NB = { style: BorderStyle.NONE, size: 0, color: "FFFFFF" }, RB = { style: BorderStyle.SINGLE, size: 8, color: "000000" };
function table(b) {
  const tot = (b.widths || b.header.map(() => 1)).reduce((a, x) => a + x, 0);
  let w = (b.widths || b.header.map(() => 1)).map(x => Math.floor(x / tot * TW)); w[w.length - 1] += TW - w.reduce((a, x) => a + x, 0);
  const sz = (b.font || 9) * 2;
  const leftCol = b.header.map((h, j) => j === 0 || b.rows.some(r => (r[j] || "").length > 22));
  const cell = (txt, j, isHead, isLast, groupRow) => new TableCell({
    width: { size: w[j], type: WidthType.DXA }, verticalAlign: VerticalAlign.CENTER,
    margins: { top: 30, bottom: 30, left: 70, right: 70 },
    borders: { top: NB, left: NB, right: NB, bottom: (isHead || isLast) ? RB : NB },
    children: [new Paragraph({ alignment: (leftCol[j] || groupRow) ? AlignmentType.LEFT : AlignmentType.CENTER, spacing: { before: 0, after: 0, line: 240 },
      children: runs(txt, { size: sz, bold: isHead || groupRow, font: FONT }) })] });
  const rows = [new TableRow({ tableHeader: true, cantSplit: true, children: b.header.map((h, j) => cell(h, j, true, false)) })];
  b.rows.forEach((r, i) => {
    const groupRow = r.slice(1).every(x => x === "") && r[0] !== "" && b.header.length > 2 && r[0].length > 12;
    rows.push(new TableRow({ cantSplit: true, children: r.map((x, j) => cell(x, j, false, i === b.rows.length - 1, groupRow)) }));
  });
  const out = [
    new Paragraph({ keepNext: true, spacing: { before: 240, after: 0, line: 240 }, children: [new TextRun({ text: `Table ${b.num}`, bold: true, font: FONT, size: 24 })] }),
    new Paragraph({ keepNext: true, spacing: { before: 60, after: 120, line: 240 }, children: runs(b.title, { italics: true }) }),
    new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: w, borders: { top: RB, bottom: RB, left: NB, right: NB, insideHorizontal: NB, insideVertical: NB }, rows }),
  ];
  if (b.note) out.push(new Paragraph({ spacing: { before: 60, after: 240, line: 240 }, children: [new TextRun({ text: "Note. ", italics: true, font: FONT, size: 20 }), ...runs(b.note, { size: 20 })] }));
  else out.push(new Paragraph({ spacing: { before: 0, after: 120 }, children: [] }));
  return out;
}
function figure(b) {
  const [pw, ph] = pngSize(b.path); const wIn = Math.min(b.width || 6.2, 6.27); let wpx = wIn * 96, hpx = wpx * ph / pw;
  if (hpx > 8.2 * 96) { hpx = 8.2 * 96; wpx = hpx * pw / ph; }
  const out = [
    new Paragraph({ keepNext: true, spacing: { before: 240, after: 0, line: 240 }, children: [new TextRun({ text: `Figure ${b.num}`, bold: true, font: FONT, size: 24 })] }),
    new Paragraph({ keepNext: true, spacing: { before: 60, after: 120, line: 240 }, children: runs(b.title, { italics: true }) }),
    new Paragraph({ alignment: AlignmentType.CENTER, keepNext: !!b.note, spacing: { after: b.note ? 60 : 240 }, children: [new ImageRun({ type: "png", data: fs.readFileSync(b.path), transformation: { width: Math.round(wpx), height: Math.round(hpx) }, altText: { title: b.title, description: b.title, name: b.key } })] }),
  ];
  if (b.note) out.push(new Paragraph({ spacing: { before: 0, after: 240, line: 240 }, children: [new TextRun({ text: "Note. ", italics: true, font: FONT, size: 20 }), ...runs(b.note, { size: 20 })] }));
  return out;
}
function block(b) {
  switch (b.t) {
    case "h1": return [new Paragraph({ heading: HeadingLevel.HEADING_1, pageBreakBefore: !b.first, children: [new TextRun({ text: b.label })] })];
    case "h2": return [new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun({ text: b.label })] })];
    case "h3": return [new Paragraph({ heading: HeadingLevel.HEADING_3, children: [new TextRun({ text: b.label })] })];
    case "p": return [new Paragraph({ children: runs(b.text), keepNext: !!b.keep, indent: b.keep ? undefined : { firstLine: 0 }, style: "Body" })];
    case "bullets": return b.items.map(t => new Paragraph({ style: "Body", numbering: { reference: "bul", level: 0 }, children: runs(t) }));
    case "numbers": { listInst++; return b.items.map(t => new Paragraph({ style: "Body", numbering: { reference: "num", level: 0, instance: listInst }, children: runs(t) })); }
    case "eq": return [new Paragraph({ spacing: { before: 120, after: 120 }, tabStops: [{ type: TabStopType.CENTER, position: Math.round(TW / 2) }, { type: TabStopType.RIGHT, position: TW }],
      children: [new TextRun({ text: "\t" + b.text, font: "Cambria Math", size: 23 }), new TextRun({ text: `\t(${b.num})`, font: FONT, size: 24 })] })];
    case "table": return table(b);
    case "fig": return figure(b);
    case "pagebreak": return [new Paragraph({ children: [new PageBreak()] })];
  }
  throw new Error("unknown block " + b.t);
}

// ---------------------------------------------------------------- front matter
const pg = k => (PAGES[k] !== undefined ? String(PAGES[k]) : "00");
const titlePage = [
  new Paragraph({ spacing: { before: 1800, after: 240 }, alignment: AlignmentType.CENTER, children: [new TextRun({ text: C.front.title, bold: true, size: 36, font: FONT })] }),
  new Paragraph({ spacing: { after: 960 }, alignment: AlignmentType.CENTER, children: [new TextRun({ text: C.front.subtitle, size: 28, font: FONT })] }),
  new Paragraph({ spacing: { after: 960 }, alignment: AlignmentType.CENTER, children: [new TextRun({ text: C.front.kind, italics: true, size: 24, font: FONT })] }),
  ...C.front.lines.map(l => new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 120 }, children: [new TextRun({ text: l, size: 24, font: FONT })] })),
];
const leader = [{ type: TabStopType.RIGHT, position: TW, leader: "dot" }];
const fm = [];
fm.push(...block(front[0]));
C.abstract.forEach(t => fm.push(new Paragraph({ style: "Body", children: runs(t) })));
fm.push(new Paragraph({ style: "Body", children: [new TextRun({ text: "Keywords: ", italics: true, font: FONT, size: 24 }), new TextRun({ text: C.keywords, font: FONT, size: 24 })] }));
// table of contents (cached entries between markers; converted to a Word TOC field afterwards)
fm.push(new Paragraph({ pageBreakBefore: true, style: "TOCHeading", children: [new TextRun({ text: "Table of Contents" })] }));
fm.push(new Paragraph({ children: [new TextRun("@@TOCSTART@@")] }));
tocEntries.forEach(e => fm.push(new Paragraph({ style: e.lvl === 1 ? "TOC1" : "TOC2", tabStops: leader, children: [new TextRun({ text: e.text + "\t" + pg("h:" + e.text) })] })));
fm.push(new Paragraph({ children: [new TextRun("@@TOCEND@@")] }));
fm.push(...block(front[1]));
lot.forEach(e => fm.push(new Paragraph({ style: "TOC2", indent: { left: 1200, hanging: 1200 }, tabStops: [{ type: TabStopType.LEFT, position: 1200 }, ...leader], children: [new TextRun({ text: `${e.text}\t${sub_(e.title)}\t${pg(e.text)}` })] })));
fm.push(...block(front[2]));
lof.forEach(e => fm.push(new Paragraph({ style: "TOC2", indent: { left: 1200, hanging: 1200 }, tabStops: [{ type: TabStopType.LEFT, position: 1200 }, ...leader], children: [new TextRun({ text: `${e.text}\t${sub_(e.title)}\t${pg(e.text)}` })] })));
fm.push(...block(front[3]));
fm.push(new Table({ width: { size: TW, type: WidthType.DXA }, columnWidths: [2000, TW - 2000], borders: { top: NB, bottom: NB, left: NB, right: NB, insideHorizontal: NB, insideVertical: NB },
  rows: C.abbrev.map(([a, b]) => new TableRow({ children: [a, b].map((t, j) => new TableCell({ width: { size: j ? TW - 2000 : 2000, type: WidthType.DXA }, borders: { top: NB, bottom: NB, left: NB, right: NB },
    children: [new Paragraph({ spacing: { before: 20, after: 20, line: 240 }, children: [new TextRun({ text: t, bold: j === 0, font: FONT, size: 22 })] })] })) })) }));

// ---------------------------------------------------------------- body, references, appendices
const body = []; C.body.forEach(b => body.push(...block(b)));
body.push(...block(refsHead));
C.refs.forEach(r => { const i = r.indexOf("\t"); body.push(new Paragraph({ style: "Ref", children: i < 0 ? runs(r) : [new TextRun(r.slice(0, i)), new TextRun({ children: [new Tab()] }), ...runs(r.slice(i + 1))] })); });
C.appendix.forEach(b => body.push(...block(b)));

const footer = new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [new TextRun({ children: [PageNumber.CURRENT], font: FONT, size: 22 })] })] });
const doc = new Document({
  creator: "Mahrab Kabir", title: C.front.title, description: "BS project report",
  styles: {
    default: { document: { run: { font: FONT, size: 24 } } },
    paragraphStyles: [
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 32, bold: true }, paragraph: { spacing: { before: 0, after: 360 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 26, bold: true }, paragraph: { spacing: { before: 360, after: 120 }, keepNext: true, outlineLevel: 1 } },
      { id: "Heading3", name: "Heading 3", basedOn: "Normal", next: "Normal", quickFormat: true, run: { font: FONT, size: 24, bold: true, italics: true }, paragraph: { spacing: { before: 240, after: 120 }, keepNext: true, outlineLevel: 2 } },
      { id: "Body", name: "Body Text", basedOn: "Normal", run: { font: FONT, size: 24 }, paragraph: { spacing: { before: 0, after: 160, line: 360 }, alignment: AlignmentType.JUSTIFIED } },
      { id: "Ref", name: "Reference", basedOn: "Normal", run: { font: FONT, size: 24 }, paragraph: { spacing: { before: 0, after: 120, line: 276 }, indent: { left: 720, hanging: 720 } } },
      { id: "TOCHeading", name: "TOC Heading", basedOn: "Normal", run: { font: FONT, size: 32, bold: true }, paragraph: { spacing: { after: 360 } } },
      { id: "TOC1", name: "toc 1", basedOn: "Normal", run: { font: FONT, size: 24, bold: true }, paragraph: { spacing: { before: 120, after: 40 } } },
      { id: "TOC2", name: "toc 2", basedOn: "Normal", run: { font: FONT, size: 22 }, paragraph: { spacing: { before: 0, after: 40 }, indent: { left: 360 } } },
    ],
  },
  numbering: { config: [
    { reference: "bul", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] },
    { reference: "num", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT, style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
  ] },
  sections: [
    { properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 } } }, children: titlePage },
    { properties: { type: SectionType.NEXT_PAGE, page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 }, pageNumbers: { start: 1, formatType: NumberFormat.LOWER_ROMAN } } },
      footers: { default: footer }, children: fm },
    { properties: { type: SectionType.NEXT_PAGE, page: { size: { width: 11906, height: 16838 }, margin: { top: 1440, bottom: 1440, left: 1440, right: 1440 }, pageNumbers: { start: 1, formatType: NumberFormat.DECIMAL } } },
      footers: { default: footer }, children: body },
  ],
});
// export lists for the page-number pass
fs.writeFileSync(OUT + ".entries.json", JSON.stringify({ toc: tocEntries, lot: lot.map(e => e.text), lof: lof.map(e => e.text), refs }, null, 0));
Packer.toBuffer(doc).then(buf => { fs.writeFileSync(OUT, buf); console.log("written", OUT); });
