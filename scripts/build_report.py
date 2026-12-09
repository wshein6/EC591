"""Generate the Markdown file the guidelines require, from the same blocks the app shows.

Usage:  python scripts/build_report.py            (charts as PNG need `pip install kaleido` + Chrome)
Output: report/vietnam_country_report.md and report/img/*.png
"""
from __future__ import annotations

import datetime as dt
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from lib.config import PEERS  # noqa: E402
from lib.sections import s1, s2, s3, s4, s5, s6, s7, s9  # noqa: E402
from lib.ui import slug  # noqa: E402

OUT = ROOT / "report"
IMG = OUT / "img"

SECTIONS = [
    ("1. Country Profile", [s1.fact_card, lambda: s1.history(PEERS), lambda: s1.human_dev(PEERS)]),
    ("2. Macroeconomic Indicators, Business Climate, Governance and Institutions",
     [lambda: s2.gdp(PEERS), lambda: s2.poverty(PEERS), lambda: s2.business(PEERS), s2.governance,
      lambda: s2.corruption(PEERS), lambda: s2.logistics(PEERS), s2.scorecard]),
    ("3. Openness & Trade Patterns",
     [lambda: s3.openness(PEERS), s3.balance, s3.products, s3.partners, s3.concentration,
      lambda: s3.evolution(PEERS), s3.gravity]),
    ("4. Trade Specialization & Comparative Advantage",
     [lambda: s4.rca_peers(PEERS + ["CHN"]), s4.rca_shift, lambda: s4.endowments(PEERS), s4.ho_test, s4.exporters]),
    ("5. Position in Global Value Chains",
     [lambda: s5.foreign_content(PEERS), lambda: s5.participation(PEERS), lambda: s5.position(PEERS), s5.sectors]),
    ("6. Foreign Direct Investment",
     [s6.intro, lambda: s6.inflows(PEERS), s6.by_source, s6.by_sector, s6.modes, s6.motives, lambda: s6.outward(PEERS)]),
    ("7. Trade Policy & Major Agreements",
     [lambda: s7.tariffs(PEERS), s7.ptas, s7.bloc, s7.ntms, s7.bits, s7.sez, s7.controversies]),
    ("8. Case Study: the US–Shrimp Anti-Dumping Disputes",
     [s9.overview, s9.context, s9.timeline, s9.findings, s9.effects]),
]


def md_table(df, n=40):
    df = df.head(n).fillna("")
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in df.itertuples(index=False):
        lines.append("| " + " | ".join(str(round(v, 2) if isinstance(v, float) else v).replace("|", "/") for v in r) + " |")
    return "\n".join(lines)


def main():
    IMG.mkdir(parents=True, exist_ok=True)
    can_png = True
    lines = [f"# Vietnam: Trade and FDI Country Profile",
             f"EC 591 Country Team Project · generated {dt.date.today().isoformat()} from the app's data\n",
             "App link: <add Streamlit Cloud URL>\n"]
    missing = []
    for sec, fns in SECTIONS:
        lines.append(f"\n## {sec}\n")
        for fn in fns:
            try:
                blocks = fn()
            except Exception as e:
                lines.append(f"> Could not build this part: {e}\n")
                continue
            for b in blocks:
                lines.append(f"### {b.title}\n")
                if b.missing:
                    lines.append(f"> **Data pending:** {b.missing}\n")
                    missing.append(f"{sec}: {b.title}")
                    continue
                if b.text:
                    lines.append(b.text.strip() + "\n")
                if b.metrics:
                    lines.append(" · ".join(f"**{m[0]}:** {m[1]}" for m in b.metrics) + "\n")
                if b.fig is not None and can_png:
                    fn_img = IMG / f"{slug(sec)[:12]}_{slug(b.title)}.png"
                    try:
                        b.fig.update_layout(width=1000, height=max(480, b.fig.layout.height or 480))
                        b.fig.write_image(fn_img, scale=2)
                        lines.append(f"![{b.title}](img/{fn_img.name})\n")
                    except Exception as e:
                        print("PNG export failed for", b.title, "-", str(e)[:120])
                        if "kaleido" in str(e).lower() or "chrome" in str(e).lower():
                            can_png = False
                if b.table is not None and len(b.table):
                    lines.append(md_table(b.table) + "\n")
                if b.source:
                    lines.append(f"*{b.source}*\n")
                if b.footnote:
                    lines.append(f"*Note: {b.footnote}*\n")
                if b.takeaway:
                    lines.append(f"**Takeaway:** {b.takeaway}\n")
    from lib import apis
    offline = [k for k, m in apis.META.items() if not m.get("live", True)]
    if offline:
        lines.insert(3, f"> **DRAFT:** {len(offline)} live series came from saved copies, and {len(missing)} parts are "
                        "waiting for data, so some ranks cover only the economies in the saved copy. Re-run this "
                        "script where the World Bank/IMF/OECD APIs are reachable before submitting.\n")
    from lib.checks import all_checks
    lines.append("\n## Data checks\n")
    lines.append(md_table(all_checks(), 100) + "\n")
    from lib.datasources import table as src_table
    lines.append("\n## Data sources for sections 3 and 4: live WDI vs WITS files\n")
    lines.append("Sections 3 and 4 combine live World Bank WDI series (refreshed every 24 hours) with the team's WITS "
                 "(UN Comtrade-based) CSV files for partners, products, RCA and gravity, which are updated by hand.\n")
    for sec in ["3", "4"]:
        lines.append(f"**Section {sec}**\n")
        lines.append(md_table(src_table(sec)) + "\n")
    lines.append("ASEAN ranks are shown out of all 11 members; members with no data that year are named next to the "
                 "rank and do not count ahead of Vietnam.\n")
    lines.append("\n" + (ROOT / "data/manual/references.md").read_text().replace("# Sources and references", "## Sources and references"))
    OUT.mkdir(exist_ok=True)
    (OUT / "vietnam_country_report.md").write_text("\n".join(lines))
    print("wrote", OUT / "vietnam_country_report.md")
    if missing:
        print("Sections still waiting for data:\n - " + "\n - ".join(missing))


if __name__ == "__main__":
    main()
