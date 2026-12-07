from lib.page import header, peers_control, tabs
from lib.sections import s7

header("7 · Trade policy & major agreements")
peers = peers_control()
tabs({
    "Tariffs": lambda: s7.tariffs(peers),
    "PTAs": s7.ptas,
    "Regional bloc": s7.bloc,
    "NTMs": s7.ntms,
    "BITs": s7.bits,
    "SEZs": s7.sez,
    "Controversies": s7.controversies,
})
