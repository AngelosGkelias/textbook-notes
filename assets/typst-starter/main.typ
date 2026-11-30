#import "theme.typ": *

#show: textbook.with(
  title: "Visual Study Notes",
  subtitle: "A replaceable demonstration chapter verifying typography, math, figures, and callouts",
  course: "Course Code · Starter Template",
)

= A First-Order Charging Model

#source-note("starter-example.pdf", "pp. 1–3")

This demonstration verifies the starter's typography, equations, booktabs tables,
callouts, figures, and answered self-tests. Replace it with the actual course
content and source map.

== Intuition and Assumptions

A resistor limits the current charging a capacitor. At the instant the switch
closes, the capacitor is uncharged, so the full source voltage $V_S$ sits across
the resistor and drives the maximum initial current $V_S / R$. As charge
accumulates, the capacitor voltage $v_C (t)$ rises and opposes $V_S$, shrinking
the voltage across the resistor and slowing further charging.

#definition("Ideal First-Order RC Model")[
  A constant voltage source $V_S$ drives a constant positive resistance $R$ in
  series with a constant positive capacitance $C$ starting from $v_C (0) = 0$.
  The model neglects leakage current, wire inductance, and voltage-dependent
  capacitance.
]

#let feedback-diagram = {
  let node(title, sub, tint: neutral-soft, edge: ink) = box(
    width: 96pt,
    inset: (x: 7pt, y: 6pt),
    radius: 3pt,
    fill: tint,
    stroke: 0.7pt + edge,
    align(center)[
      #text(font: sans-font, size: 8.5pt, weight: "semibold", fill: ink)[#title] \
      #text(size: 8pt, fill: muted)[#sub]
    ],
  )
  let arrow = text(size: 13pt, fill: accent)[$arrow.r$]
  align(center)[
    #grid(
      columns: (auto, auto, auto, auto, auto),
      column-gutter: 6pt,
      align: center + horizon,
      node("Drive Voltage", $V_S - v_C (t)$, tint: accent-soft, edge: accent),
      arrow,
      node("Series Resistor", $i(t) = (V_S - v_C)/R$),
      arrow,
      node("Capacitor", $v_C (t) = 1/C integral i thin d t$),
    )
    #v(5pt)
    #text(font: sans-font, size: 8pt, fill: muted)[
      Negative feedback: rising $v_C (t)$ reduces $V_S - v_C (t)$, causing exponential decay of the charging rate.
    ]
  ]
}

#teaching-figure(
  feedback-diagram,
  [Causal feedback structure of series RC charging. Native Typst diagrams can be passed directly to `teaching-figure`.],
  source: [Original illustrative diagram.],
) <fig:rc-mechanism>

== Notation and Governing Equation

#table(
  columns: (0.9fr, 2.8fr, 0.9fr),
  table.header([Symbol], [Meaning], [Units]),
  $R$, [Series resistance], [Ω],
  $C$, [Capacitance], [F],
  $V_S$, [Constant source voltage], [V],
  $v_C (t)$, [Capacitor voltage at time $t >= 0$], [V],
  $tau = R C$, [Time constant governing charging speed], [s],
)

Equating the capacitor current $C (d v_C)/(d t)$ to the resistor current
$(V_S - v_C)/R$ yields the governing differential equation:
$ C (d v_C)/(d t) = (V_S - v_C)/R. $ <eq:rc-ode>

Separating variables and integrating with the initial condition $v_C (0) = 0$
gives the closed-form charging response:

#theorem("First-Order Step Response")[
  For $t >= 0$ under the ideal RC model (@eq:rc-ode) with $v_C (0) = 0$,
  $ v_C (t) = V_S (1 - e^(-t / tau)), quad tau = R C. $ <eq:rc-sol>
  The result is exact within the stated ideal assumptions. Differentiating
  gives $(d v_C)/(d t) = (V_S / tau) e^(-t / tau)$, which satisfies @eq:rc-ode
  directly, starts at $v_C (0) = 0$, and approaches $V_S$ asymptotically as
  $t -> infinity$.
]

Check dimensions before trusting any exponential: the exponent $-t / tau$ must
be dimensionless, and indeed $[R C] = "Ω" dot "F" = ("V"/"A") dot ("C"/"V") = "s"$.

#teaching-figure(
  "demo-curve.svg",
  [Normalized analytical response $v_C / V_S = 1 - e^(-t / tau)$. After one time
   constant ($t = tau$), the capacitor reaches $1 - e^(-1) approx 63.2%$ of $V_S$.],
  source: [Original analytical plot (`generate_demo_curve.py`).],
  alt: "Normalized exponential charging curve with a marked point at one time constant and 63.2 percent of final voltage.",
) <fig:charging>

As @fig:charging shows, $tau$ sets the characteristic time scale rather than a
completion deadline: each additional interval of length $tau$ closes $63.2%$ of
the *remaining* gap to $V_S$.

== Worked Application

#worked-example("Charging Voltage and Scaling")[
  *Problem:* A series circuit has $R = 10 " kΩ"$, $C = 100 " nF"$, and
  $V_S = 5 " V"$ with $v_C (0) = 0$. Find $tau$ and $v_C$ at $t = 1 " ms"$ and
  $t = 3 " ms"$.

  *Applicability:* The source is constant, components are ideal, and the
  capacitor starts uncharged, so @eq:rc-sol applies directly.

  *Calculation:*
  $ tau = R C = (10 times 10^3 " Ω")(100 times 10^(-9) " F") = 1.0 " ms". $
  - At $t = 1 " ms" = tau$: $v_C (1 " ms") = 5 (1 - e^(-1)) " V" approx 3.16 " V"$.
  - At $t = 3 " ms" = 3 tau$: $v_C (3 " ms") = 5 (1 - e^(-3)) " V" approx 4.75 " V"$.

  *Interpretation:* Both voltages lie strictly between $0 " V"$ and $5 " V"$,
  and the jump during the first millisecond ($3.16 " V"$) is much larger than
  the jump across the next two milliseconds combined ($1.59 " V"$), matching the
  slowing mechanism in @fig:rc-mechanism.
]

#pitfall(title: "Confusing Normalized Time with Duration")[
  The time constant $tau$ has units of seconds, while the normalized horizontal
  axis $t / tau$ in @fig:charging is dimensionless. Never plug a raw duration in
  milliseconds directly into $1 - e^(-x)$ without dividing by $tau$ in matching
  units.
]

== Recap and Self-Test

#qa(
  [1. What happens to the charging curve if $R$ is doubled while $C$ and $V_S$ stay fixed?],
  [Because $tau = R C$ doubles, every milestone (such as reaching $63.2%$ of $V_S$) takes twice as long. The final asymptote $V_S$ does not change, because steady state occurs when current reaches zero regardless of $R$.],
)

#qa(
  [2. Suppose the capacitor starts pre-charged at $v_C (0) = V_0$ instead of $0$. Why does @eq:rc-sol fail, and what replaces it?],
  [@eq:rc-sol assumes $v_C (0) = 0$. Only the initial gap $(V_S - V_0)$ decays exponentially, giving $v_C (t) = V_S - (V_S - V_0) e^(-t / tau)$, which reduces to @eq:rc-sol when $V_0 = 0$.],
)
