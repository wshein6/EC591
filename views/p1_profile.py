import streamlit as st

from lib.page import header, peers_control, tabs
from lib.sections import s1

header("1 · Country profile",
       "Vietnam went from one of the world's poorest countries in the 1980s to upper-middle income in 2026. The "
       "turning points were Đổi Mới (1986), opening to trade and FDI, and WTO entry (2007). Human development is high "
       "for its income and the business climate is improving, but governance is weak. In global value chains Vietnam "
       "is a downstream assembler: almost half of its export value is foreign content.")
peers = peers_control()
tabs({
    "Fact card": s1.fact_card,
    "History": lambda: s1.history(peers),
    "Human development": lambda: s1.human_dev(peers),
})
