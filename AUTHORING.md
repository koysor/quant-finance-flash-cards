# Writing cards for this site

What the card skills, and anyone writing by hand, need to know beyond the format
in [CONTRIBUTING.md](CONTRIBUTING.md) and the topics and headings in
[site.toml](site.toml).

## Audience and language

- Revision for quantitative finance exams and interviews
- Pitched at A Level mathematics standard: accessible but rigorous. Explain technical terms
- British English throughout (normalised, behaviour, colour, recognise, modelled)
- One concept per card, no padding

## Sections

- **Definition:** one or two sentences stating precisely what the concept is
- **Key Formula:** the central equation(s), with every symbol defined
- **Example:** a short worked example with concrete numbers, not abstract symbols
- **Remember:** the most important section. The key insight, connected to a specific quantitative finance application. It must not be a pure maths summary or say only "used in finance"

## Tags and edges

- Tags are relevant to quantitative finance
- An edge's `description` says why the two concepts are linked in quantitative finance, for example: "Parametric VaR assumes returns are normally distributed, so the 1% loss quantile is simply the mean minus a fixed multiple of the standard deviation."
- Suggested new cards should be relevant to quantitative finance at the level above

## Sources

Two websites and two videos per card in `resources.json`.

Websites, in order of preference:

1. Investopedia, for finance concepts
2. Corporate Finance Institute
3. Khan Academy, for maths foundations
4. Wikipedia, for formal definitions
5. Paul's Online Math Notes, for calculus
6. Brilliant

Videos: Khan Academy, 3Blue1Brown (maths intuition), StatQuest with Josh Starmer (statistics and machine learning), Investopedia, MIT OpenCourseWare, The Organic Chemistry Tutor (maths mechanics).
