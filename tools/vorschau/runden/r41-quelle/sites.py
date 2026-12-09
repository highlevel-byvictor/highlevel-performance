"""Akquise DM 09.12.2026: Kosmetikstudios."""
SITES = {}
for _m in ("sites_a", "sites_b"):
    try:
        SITES.update(__import__(_m).SITES)
    except ModuleNotFoundError as e:
        if e.name != _m: raise
