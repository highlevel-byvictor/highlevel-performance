"""Akquise DM 08.12.2026: Küchenstudios (Instagram-Link auf der Website, Website schwach)."""
SITES = {}
for _m in ("sites_c",):
    SITES.update(__import__(_m).SITES)
