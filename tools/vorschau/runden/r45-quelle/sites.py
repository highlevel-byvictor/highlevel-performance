"""Akquise DM 15.12.2026: Küchenstudios (IG-Aktivität vor dem Bauen geprüft)."""
SITES = {}
for _m in ("sites_a",):
    SITES.update(__import__(_m).SITES)
