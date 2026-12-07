from lib.page import header, tabs
from lib.sections import s9

header("9 · Case study: the US–Shrimp disputes")
tabs({
    "Overview": lambda: s9.overview() + s9.context(),
    "Timeline": s9.timeline,
    "Findings": s9.findings,
    "Measured effects": s9.effects,
})
