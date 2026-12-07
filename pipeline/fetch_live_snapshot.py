"""Save a fresh copy of every live API series to data/snapshot/ (the app's fallback).

Run weekly by .github/workflows/refresh.yml, or by hand: python -m pipeline.fetch_live_snapshot
"""
import sys

from lib import apis
from lib.config import OPTIONAL_PEERS, PEERS, FOCUS

WDI_CODES = [
    # Section 1
    "AG.SRF.TOTL.K2", "SP.POP.TOTL", "SP.URB.TOTL.IN.ZS", "NY.GNP.PCAP.CD", "NY.GDP.PCAP.KD", "NY.GDP.MKTP.KD.ZG",
    "NV.AGR.TOTL.ZS", "NV.IND.TOTL.ZS", "NV.IND.MANF.ZS", "NV.SRV.TOTL.ZS", "SP.DYN.LE00.IN", "SE.ADT.LITR.ZS",
    "SE.SEC.ENRR", "SE.TER.ENRR",
    # Section 2
    "NY.GDP.MKTP.CD", "NY.GDP.MKTP.PP.CD", "NY.GDP.PCAP.CD", "NY.GDP.PCAP.PP.CD", "SI.POV.DDAY", "SI.POV.GINI",
    "IC.BUS.EASE.XQ", "LP.LPI.OVRL.XQ", "LP.LPI.CUST.XQ", "LP.LPI.INFR.XQ", "LP.LPI.ITRN.XQ", "LP.LPI.LOGS.XQ",
    "LP.LPI.TRAC.XQ", "LP.LPI.TIME.XQ",
    # Sections 3-4
    "NE.TRD.GNFS.ZS", "NE.EXP.GNFS.ZS", "NE.IMP.GNFS.ZS", "BX.GSR.MRCH.CD", "BM.GSR.MRCH.CD", "BX.GSR.NFSV.CD",
    "BM.GSR.NFSV.CD", "TX.VAL.MANF.ZS.UN", "TX.VAL.FOOD.ZS.UN", "TX.VAL.FUEL.ZS.UN", "TX.VAL.TECH.MF.ZS",
    "NY.GDP.TOTL.RT.ZS",
    # Sections 6-7
    "BX.KLT.DINV.WD.GD.ZS", "BM.KLT.DINV.WD.GD.ZS", "TM.TAX.MRCH.SM.AR.ZS",
]


def main():
    bad = []
    apis.countries()
    for c in WDI_CODES:
        d = apis.wdi(c)
        print(f"{c}: {len(d)} rows, live={apis.META.get(c, {}).get('live')}")
        if not apis.META.get(c, {}).get("live"):
            bad.append(c)
    from lib.sections.s2 import WGI, wgi
    for c in WGI.values():
        d = wgi(c)
        print(f"{c}: {len(d)} rows, live={apis.META.get(c, {}).get('live')}")
    isos = [FOCUS, *PEERS, *OPTIONAL_PEERS]
    apis.imf("NGDP_RPCH", [FOCUS])
    apis.pip(isos, 2.15, 2017)
    for n in apis.NOTICES:
        print("NOTICE:", n)
    return 1 if len(bad) > len(WDI_CODES) // 2 else 0


if __name__ == "__main__":
    sys.exit(main())
