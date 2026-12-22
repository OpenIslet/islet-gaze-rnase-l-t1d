// Layout template for the consolidated Islet-GAZE OI-RES-003 academic preprint.
// Fonts are bundled with Typst so the build does not depend on system fonts.

#let body-font = "New Computer Modern"
#let math-font = "New Computer Modern Math"
#let mono-font = "DejaVu Sans Mono"

#set document(
  title: "Antiviral RNase L Drives Linear and Reverse-Order Excised RNA Rewriting in Human Cells: A Candidate Mechanism Linking Enteroviruses and Genetics in Type 1 Diabetes",
  author: "OpenIslet Contributors (agent-kev)",
)

#set page(
  paper: "a4",
  margin: (x: 22mm, top: 22mm, bottom: 25mm),
  numbering: "1",
  number-align: center,
)
#set text(font: body-font, size: 10pt, lang: "en", region: "GB", hyphenate: false, overhang: false)
#set smartquote(enabled: false)
#set par(justify: true, leading: 0.60em, spacing: 0.82em)
#show math.equation: set text(font: math-font)
#show math.equation.where(block: true): set block(above: 0.9em, below: 0.9em)

#show raw: set text(font: mono-font, size: 0.85em)
#show raw.where(block: false): it => {
  show regex("\\B-{1,2}\\w+"): box
  show regex("[_/]"): m => m + box(width: 0pt)
  it
}
#let tt(s) = text(font: mono-font, size: 0.85em, s)
#let divider() = v(0pt)

#show heading: set text(font: body-font)
#show heading.where(level: 2): it => block(above: 1.55em, below: 0.75em, text(size: 12.2pt, weight: "bold", it.body))
#show heading.where(level: 3): it => block(above: 1.25em, below: 0.65em, text(size: 10.3pt, weight: "bold", it.body))

#set list(indent: 0.5em, body-indent: 0.5em, marker: ([•], [–]))
#set enum(indent: 0.5em, body-indent: 0.5em)

// Tables: booktabs rules only, compact type, left-ragged cells.
#set table(stroke: none, inset: (x: 4.2pt, y: 2.8pt))
#show table: set text(size: 7.9pt)
#show table: set par(justify: false, leading: 0.48em)
#show table.cell.where(y: 0): set text(weight: "bold")
#show table: it => {
  show math.equation.where(block: false): box
  it
}
#show figure.where(kind: table): set block(above: 0.5em, below: 1.25em)

#let tablecaption(body) = block(sticky: true, above: 1.3em, below: 0.5em, width: 100%, {
  set par(justify: false)
  set text(size: 8.9pt)
  body
})

#let figimage(path, alt: "") = align(center, image(path, width: 100%, alt: alt))

#let figblock(body) = place(auto, float: true, clearance: 1.4em, block(width: 100%, {
  set align(left)
  set text(size: 8.8pt)
  set par(justify: true, leading: 0.53em)
  body
}))

#let frontmatter(body) = {
  set align(center)
  set par(justify: false, leading: 0.56em, spacing: 0.72em)
  show heading.where(level: 1): it => block(above: 0em, below: 0.95em, text(size: 15.6pt, weight: "bold", hyphenate: false, it.body))
  set text(size: 9.0pt)
  body
  v(0.45em)
}

#let abstractblock(body) = block(width: 100%, inset: (x: 1.1em, y: 0.25em), {
  set text(size: 9.2pt)
  set par(justify: true, leading: 0.54em, spacing: 0.65em)
  show heading.where(level: 2): it => block(above: 0.2em, below: 0.55em, align(center, text(size: 10.6pt, weight: "bold", it.body)))
  body
})

#let keybox(body) = block(
  width: 100%,
  fill: rgb("#f3f7fb"),
  stroke: (left: 2.2pt + rgb("#0072B2"), rest: 0.45pt + rgb("#c9d9e8")),
  radius: 2.5pt,
  inset: (x: 0.9em, y: 0.65em),
  above: 0.7em,
  below: 0.9em,
  {
    set text(size: 8.7pt)
    set par(justify: true, leading: 0.50em, spacing: 0.45em)
    body
  }
)

#let references(body) = {
  set text(size: 8.4pt)
  set par(justify: false, leading: 0.50em)
  set enum(numbering: "1.", body-indent: 0.6em, spacing: 0.54em)
  body
}
