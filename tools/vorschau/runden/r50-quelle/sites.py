"""Akquise DM 22.12.2026: Küchenstudios."""
SITES = {}
for _m in ("sites_b",):
    SITES.update(__import__(_m).SITES)
