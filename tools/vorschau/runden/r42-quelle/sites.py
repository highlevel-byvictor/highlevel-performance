"""Akquise DM 10.12.2026 (Do): Handwerk (Instagram-Link auf der Website, Website schwach)."""
SITES = {}
for _m in ("sites_a", "sites_b"):
    SITES.update(__import__(_m).SITES)
