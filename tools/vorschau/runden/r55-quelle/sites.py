"""Akquise DM 29.12.2026: Küchenstudios."""
SITES = {}
for _m in ("sites_c",):
    SITES.update(__import__(_m).SITES)
