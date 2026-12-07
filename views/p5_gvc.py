from lib.page import header, peers_control, tabs
from lib.sections import s5

header("5 · Global value chains")
peers = peers_control()
tabs({
    "Foreign content": lambda: s5.foreign_content(peers),
    "Participation": lambda: s5.participation(peers),
    "Upstream / downstream": lambda: s5.position(peers),
    "Sectors": s5.sectors,
})
