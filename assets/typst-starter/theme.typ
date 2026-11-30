// Editorial academic textbook theme for Typst.
// Apply from main.typ via: #show: textbook.with(title: "...", ...)

// Palette: restrained academic slate, deep teal accent, warm amber caution.
#let ink = rgb("1b2a38")
#let muted = rgb("526475")
#let accent = rgb("0e6b74")
#let accent-soft = rgb("f0f7f8")
#let warm = rgb("9a5b13")
#let warm-soft = rgb("fdf6ec")
#let neutral-soft = rgb("f4f6f8")
#let rule = rgb("d4dee5")

// Default fonts are embedded in every Typst binary for zero-warning portability.
// Override sans-font (e.g. "Libertinus Sans" or "Noto Sans") when installed.
#let serif-font = "Libertinus Serif"
#let sans-font = "Libertinus Serif"
#let mono-font = "DejaVu Sans Mono"

// Compact source-page provenance tag placed near section headings or proofs.
#let source-note(file, pages, label: "Source") = block(
  above: 2pt,
  below: 10pt,
  inset: (left: 7pt, y: 1.5pt),
  stroke: (left: 1.5pt + accent),
)[
  #text(font: sans-font, size: 8.2pt, fill: muted)[
    #text(weight: "semibold", fill: accent)[#label:] #raw(file), PDF #pages
  ]
]

// Shared styled callout primitive (breakable so long boxes never leave giant gaps).
#let _callout(kicker, title, body, fill: accent-soft, stripe: accent, kicker-color: accent) = block(
  width: 100%,
  above: 10pt,
  below: 10pt,
  inset: (left: 11pt, right: 11pt, top: 8.5pt, bottom: 9pt),
  radius: (right: 3pt),
  fill: fill,
  stroke: (left: 2.4pt + stripe, rest: 0.4pt + rule),
  breakable: true,
)[
  #if kicker != none {
    text(
      font: sans-font,
      size: 7.5pt,
      weight: "semibold",
      fill: kicker-color,
      tracking: 0.08em,
    )[#upper(kicker)]
    if title != none {
      h(6pt)
      text(font: sans-font, size: 9.8pt, weight: "bold", fill: ink)[#title]
    }
  } else if title != none {
    text(font: sans-font, size: 9.8pt, weight: "bold", fill: ink)[#title]
  }
  #v(4pt, weak: true)
  #body
]

#let definition(title, body, label: "Definition") = _callout(
  label, title, body,
  fill: accent-soft, stripe: accent, kicker-color: accent,
)

#let theorem(title, body, kind: "Key Result") = block(
  width: 100%,
  above: 10pt,
  below: 10pt,
  inset: (x: 11pt, top: 8.5pt, bottom: 9.5pt),
  radius: 3pt,
  fill: white,
  stroke: 0.75pt + accent,
  breakable: true,
)[
  #text(
    font: sans-font,
    size: 7.6pt,
    weight: "semibold",
    fill: accent,
    tracking: 0.08em,
  )[#upper(kind)]
  #if title != none {
    h(6pt)
    text(font: sans-font, size: 9.8pt, weight: "bold", fill: ink)[#title]
  }
  #v(4pt, weak: true)
  #body
]

#let worked-example(title, body, label: "Worked Example") = _callout(
  label, title, body,
  fill: neutral-soft, stripe: ink, kicker-color: muted,
)

#let pitfall(title: "Common Mistake", body, label: "Watch Out") = _callout(
  label, title, body,
  fill: warm-soft, stripe: warm, kicker-color: warm,
)

// Backward-compatible callout alias.
#let teaching-note(title, body) = _callout(
  none, title, body,
  fill: accent-soft, stripe: accent, kicker-color: accent,
)

// Figure wrapper supporting either an image path (string) or native Typst content.
#let teaching-figure(
  visual,
  caption,
  source: none,
  width: 85%,
  height: auto,
  alt: none,
) = figure(
  if type(visual) == str {
    image(visual, width: width, height: height, fit: "contain", alt: alt)
  } else {
    visual
  },
  caption: if source == none {
    caption
  } else {
    [#caption #text(style: "italic", fill: muted)[#source]]
  },
)

// Answered self-test prompt keeping question and reasoned solution visually distinct.
#let qa(question, answer, answer-label: "Reasoning") = block(
  width: 100%,
  above: 6pt,
  below: 8pt,
  breakable: true,
)[
  #text(weight: "semibold", fill: ink)[#question]
  #block(
    width: 100%,
    above: 4pt,
    below: 0pt,
    inset: (left: 9pt, y: 2pt),
    stroke: (left: 1.4pt + rule),
  )[
    #text(font: sans-font, size: 8.5pt, weight: "semibold", fill: accent)[#answer-label: ]
    #answer
  ]
]

#let textbook(
  title: "Study Notes",
  subtitle: "",
  course: "",
  author: "",
  date: "",
  kicker: "Textbook Study Notes",
  chapter-label: "Chapter",
  toc-title: "Contents",
  language: "en",
  toc: true,
  body,
) = {
  set document(title: title, author: if author != "" { author } else { () })

  set text(
    font: serif-font,
    size: 10.5pt,
    lang: language,
    fill: ink,
  )
  set par(
    justify: true,
    leading: 0.68em,
    first-line-indent: 0pt,
    spacing: 0.85em,
  )

  set page(
    paper: "a4",
    margin: (top: 25mm, bottom: 24mm, left: 24mm, right: 24mm),
    header-ascent: 32%,
    footer-descent: 30%,
    header: context {
      let page-num = here().page()
      let starts-chapter = query(heading.where(level: 1)).any(
        h => h.location().page() == page-num,
      )
      if not starts-chapter {
        let prev = query(selector(heading.where(level: 1)).before(here()))
        let chapter-text = if prev.len() > 0 {
          let h = prev.last()
          if h.numbering != none {
            let num = counter(heading).at(h.location())
            [#numbering(h.numbering, ..num) #h.body]
          } else {
            h.body
          }
        } else {
          []
        }
        block(
          width: 100%,
          below: 0pt,
          inset: (bottom: 4pt),
          stroke: (bottom: 0.45pt + rule),
        )[
          #text(font: sans-font, size: 8pt, fill: muted)[
            #title #h(1fr) #chapter-text
          ]
        ]
      }
    },
    footer: context {
      align(center, text(font: sans-font, size: 8.5pt, fill: muted)[
        #counter(page).display("1")
      ])
    },
  )

  // Headings: numbered chapters and sections, anti-orphan protection.
  set heading(numbering: "1.1")
  show heading: set block(sticky: true)

  show heading.where(level: 1): it => {
    pagebreak(weak: true)
    if it.numbering != none {
      counter(math.equation).update(0)
    }
    block(width: 100%, sticky: true, above: 4pt, below: 16pt)[
      #if it.numbering != none {
        text(
          font: sans-font,
          size: 8.5pt,
          weight: "semibold",
          fill: accent,
          tracking: 0.12em,
        )[#upper(chapter-label) #counter(heading).display(it.numbering)]
        v(4pt, weak: true)
      }
      #text(size: 21pt, weight: "bold", fill: ink)[#it.body]
      #v(7pt, weak: true)
      #line(length: 100%, stroke: 0.9pt + accent)
    ]
  }

  show heading.where(level: 2): it => block(sticky: true, above: 16pt, below: 7pt)[
    #text(size: 13.5pt, weight: "bold", fill: ink)[#it]
  ]

  show heading.where(level: 3): it => block(sticky: true, above: 12pt, below: 5pt)[
    #text(font: sans-font, size: 10.5pt, weight: "semibold", fill: accent)[#it]
  ]

  // Equations: chapter-scoped numbering (e.g., (1.1)) and comfortable vertical rhythm.
  set math.equation(numbering: n => context {
    let h = counter(heading).get()
    if h.len() > 0 and h.first() > 0 {
      [(#h.first().#n)]
    } else {
      [(#n)]
    }
  })
  show math.equation.where(block: true): set block(above: 9pt, below: 9pt)

  // Links and cross-references.
  show ref: set text(fill: accent)
  show link: set text(fill: accent)

  // Figures and captions.
  set figure(gap: 8pt)
  show figure: set block(above: 12pt, below: 12pt)
  show figure.caption: it => block(width: 92%, {
    set align(left)
    set par(justify: true, leading: 0.58em)
    text(size: 9pt, fill: muted)[
      #text(font: sans-font, weight: "semibold", fill: ink)[
        #it.supplement #context it.counter.display(it.numbering)#it.separator
      ]
      #it.body
    ]
  })

  // Booktabs-style tables: horizontal rules only, soft header tint, generous padding.
  set table(
    stroke: (_, y) => (
      top: if y == 0 { 1pt + ink } else if y == 1 { 0.65pt + ink } else { none },
      bottom: 0.4pt + rule,
    ),
    fill: (_, y) => if y == 0 { neutral-soft } else { none },
    inset: (x: 8pt, y: 5.5pt),
    align: left + horizon,
  )
  show table.cell.where(y: 0): set text(
    font: sans-font,
    size: 8.8pt,
    weight: "semibold",
    fill: ink,
  )
  show table: set block(above: 10pt, below: 10pt)

  // Code: clean inline pills and soft framed blocks.
  show raw: set text(font: mono-font)
  show raw.where(block: false): it => box(
    fill: neutral-soft,
    inset: (x: 2.2pt, y: 0pt),
    outset: (y: 1.8pt),
    radius: 2pt,
    text(size: 8.6pt, fill: ink, it),
  )
  show raw.where(block: true): it => block(
    width: 100%,
    above: 9pt,
    below: 9pt,
    inset: (x: 10pt, y: 8pt),
    radius: 3pt,
    fill: neutral-soft,
    stroke: 0.5pt + rule,
    breakable: true,
    text(size: 8.6pt, fill: ink, it),
  )

  // Editorial title page.
  page(header: none, footer: none, margin: (top: 28mm, bottom: 26mm, left: 26mm, right: 26mm))[
    #line(length: 44pt, stroke: 3pt + accent)
    #v(14pt)
    #text(
      font: sans-font,
      size: 9.5pt,
      weight: "semibold",
      fill: accent,
      tracking: 0.14em,
    )[#upper(kicker)]
    #if course != "" {
      v(5pt, weak: true)
      text(font: sans-font, size: 11pt, fill: muted)[#course]
    }
    #v(26pt)
    #text(size: 31pt, weight: "bold", fill: ink)[#title]
    #if subtitle != "" {
      v(10pt)
      text(size: 14.5pt, fill: muted)[#subtitle]
    }
    #v(1fr)
    #line(length: 100%, stroke: 0.6pt + rule)
    #v(8pt)
    #text(font: sans-font, size: 9.2pt, fill: muted)[
      #let meta = (author, date).filter(s => s != "")
      #if meta.len() > 0 {
        meta.join("  ·  ")
      } else {
        [Self-contained explanations, derivations, worked examples, and teaching visuals]
      }
    ]
  ]

  // Table of contents (frontmatter uses lowercase Roman numerals).
  if toc {
    set page(footer: context {
      align(center, text(font: sans-font, size: 8.5pt, fill: muted)[
        #counter(page).display("i")
      ])
    })
    counter(page).update(1)
    show outline.entry.where(level: 1): it => {
      v(6pt, weak: true)
      strong(it)
    }
    outline(title: toc-title, depth: 2, indent: auto)
    pagebreak(weak: true)
  }

  counter(page).update(1)
  body
}
