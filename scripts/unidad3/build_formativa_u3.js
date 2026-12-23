// Genera la guía de la formativa U3 en Markdown (guias/) y en Word (para el PDF del aula virtual; el Word no va al repositorio).
// Uso: node scripts/unidad3/build_formativa_u3.js /tmp/formativa_U3_hec_hms.docx guias/formativa_U3_hec_hms.md
const fs = require("fs");
const path = require("path");
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType, ShadingType,
  HeadingLevel, LevelFormat, AlignmentType, BorderStyle, Footer, PageNumber,
} = require("docx");
const BLOQUES = require(path.join(__dirname, "formativa_u3_contenido.js"));
const [SALIDA_DOCX, SALIDA_MD] = process.argv.slice(2);

const FUENTE = "Arial", ANCHO = 9638; // A4 con márgenes de 2 cm (DXA)
const AZUL = "1F4E79", GRIS = "D9E2F3";

// **negrita** y `código` → runs
function runs(texto, base = {}) {
  texto = texto.replace(/\[([^\]]+)\]\([^)]+\)/g, "$1");
  const out = [];
  for (const parte of texto.split(/(\*\*[^*]+\*\*|`[^`]+`|\*[^*\s][^*]*\*)/)) {
    if (!parte) continue;
    if (parte.startsWith("**")) out.push(new TextRun({ ...base, text: parte.slice(2, -2), bold: true }));
    else if (parte.length > 2 && parte.startsWith("*")) out.push(new TextRun({ ...base, text: parte.slice(1, -1), italics: true }));
    else if (parte.startsWith("`")) out.push(new TextRun({ ...base, text: parte.slice(1, -1), font: "Consolas" }));
    else out.push(new TextRun({ ...base, text: parte }));
  }
  return out;
}
const borde = { style: BorderStyle.SINGLE, size: 4, color: "8EA9DB" };
const bordes = { top: borde, bottom: borde, left: borde, right: borde };

function tabla(enc, filas, rel) {
  const tot = rel.reduce((a, b) => a + b, 0);
  const anchos = rel.map(r => Math.floor(ANCHO * r / tot));
  anchos[anchos.length - 1] += ANCHO - anchos.reduce((a, b) => a + b, 0);
  const celda = (t, i, cab) => new TableCell({
    width: { size: anchos[i], type: WidthType.DXA }, borders: bordes,
    margins: { top: 60, bottom: 60, left: 90, right: 90 },
    shading: cab ? { type: ShadingType.CLEAR, color: "auto", fill: GRIS } : undefined,
    children: [new Paragraph({ spacing: { before: 0, after: 0 }, children: runs(t, { size: 18, bold: cab || undefined }) })],
  });
  return new Table({
    width: { size: ANCHO, type: WidthType.DXA }, columnWidths: anchos,
    rows: [new TableRow({ tableHeader: true, children: enc.map((t, i) => celda(t, i, true)) }),
           ...filas.map(f => new TableRow({ cantSplit: true, children: f.map((t, i) => celda(t, i, false)) }))],
  });
}
function recuadro(etiqueta, texto, color, fondo) {
  const b = { style: BorderStyle.SINGLE, size: 18, color };
  return new Paragraph({
    spacing: { before: 80, after: 120 }, indent: { left: 200, right: 200 },
    border: { left: b }, shading: { type: ShadingType.CLEAR, color: "auto", fill: fondo },
    children: [new TextRun({ text: etiqueta + " ", bold: true, color }), ...runs(texto)],
  });
}

const hijos = [];
let lista = 0;
for (const [tipo, a, b, c] of BLOQUES) {
  if (tipo === "h1") hijos.push(new Paragraph({ heading: HeadingLevel.TITLE, children: runs(a) }));
  else if (tipo === "h2") hijos.push(new Paragraph({ heading: HeadingLevel.HEADING_1, children: runs(a) }));
  else if (tipo === "h3") hijos.push(new Paragraph({ heading: HeadingLevel.HEADING_2, children: runs(a) }));
  else if (tipo === "p" || tipo === "docx") hijos.push(new Paragraph({ children: runs(a) }));
  else if (tipo === "hr") hijos.push(new Paragraph({ border: { bottom: { style: BorderStyle.SINGLE, size: 6, color: "8EA9DB", space: 1 } }, children: [] }));
  else if (tipo === "bul") a.forEach(t => hijos.push(new Paragraph({ numbering: { reference: "vinetas", level: 0 }, children: runs(t) })));
  else if (tipo === "num") { lista++; a.forEach(t => hijos.push(new Paragraph({ numbering: { reference: "numeros", level: 0, instance: lista }, children: runs(t) }))); }
  else if (tipo === "table") { hijos.push(tabla(a, b, c)); hijos.push(new Paragraph({ spacing: { before: 0, after: 60 }, children: [] })); }
  else if (tipo === "no") hijos.push(recuadro("Así no:", a, "C00000", "FBE5E5"));
  else if (tipo === "si") hijos.push(recuadro("Así sí:", a, "2E7D32", "E8F3E8"));
  else if (tipo === "nota") hijos.push(recuadro("", a, AZUL, "EAF1FB"));
}

const doc = new Document({
  creator: "Cristian Paliz Acosta", title: "Guía del trabajo formativo U3 · Hidrología",
  styles: {
    default: { document: { run: { font: FUENTE, size: 22 }, paragraph: { spacing: { after: 120, line: 276 } } } },
    paragraphStyles: [
      { id: "Title", name: "Title", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FUENTE, size: 34, bold: true, color: AZUL }, paragraph: { spacing: { before: 0, after: 160 }, keepNext: true } },
      { id: "Heading1", name: "Heading 1", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FUENTE, size: 28, bold: true, color: AZUL }, paragraph: { spacing: { before: 280, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: "Heading2", name: "Heading 2", basedOn: "Normal", next: "Normal", quickFormat: true,
        run: { font: FUENTE, size: 24, bold: true, color: "2F5496" }, paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  },
  numbering: { config: [
    { reference: "vinetas", levels: [{ level: 0, format: LevelFormat.BULLET, text: "•", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
    { reference: "numeros", levels: [{ level: 0, format: LevelFormat.DECIMAL, text: "%1.", alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 300 } } } }] },
  ] },
  sections: [{
    properties: { page: { size: { width: 11906, height: 16838 }, margin: { top: 1134, bottom: 1134, left: 1134, right: 1134 } } },
    footers: { default: new Footer({ children: [new Paragraph({ alignment: AlignmentType.CENTER, children: [
      new TextRun({ text: "Hidrología · Trabajo formativo U3 · página ", size: 16, color: "666666" }),
      new TextRun({ children: [PageNumber.CURRENT], size: 16, color: "666666" })] })] }) },
    children: hijos,
  }],
});
Packer.toBuffer(doc).then(buf => fs.writeFileSync(SALIDA_DOCX, buf));

// Markdown para GitHub
const md = [];
const esc = t => t.replace(/\|/g, "\\|");
for (const [tipo, a, b] of BLOQUES) {
  if (tipo === "h1") md.push(`# ${a}\n`);
  else if (tipo === "h2") md.push(`## ${a}\n`);
  else if (tipo === "h3") md.push(`### ${a}\n`);
  else if (tipo === "p" || tipo === "md") md.push(`${a}\n`);
  else if (tipo === "hr") md.push("---\n");
  else if (tipo === "bul") md.push(a.map(t => `- ${t}`).join("\n") + "\n");
  else if (tipo === "num") md.push(a.map((t, i) => `${i + 1}. ${t}`).join("\n") + "\n");
  else if (tipo === "table") md.push([`| ${a.map(esc).join(" | ")} |`, `|${a.map(() => "---").join("|")}|`,
    ...b.map(f => `| ${f.map(esc).join(" | ")} |`)].join("\n") + "\n");
  else if (tipo === "no") md.push(`> ❌ **Así no:** ${a}\n`);
  else if (tipo === "si") md.push(`> ✅ **Así sí:** ${a}\n`);
  else if (tipo === "nota") md.push(`> ${a}\n`);
}
fs.writeFileSync(SALIDA_MD, "<!-- Generado por scripts/unidad3/build_formativa_u3.js; edita formativa_u3_contenido.js -->\n" + md.join("\n"));
