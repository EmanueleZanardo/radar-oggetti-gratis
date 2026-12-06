#!/usr/bin/env python3
"""Incorpora offerte.json dentro index.html (tra i marcatori OFFERTE_START/END).

Uso: python3 aggiorna_offerte.py
Scarta le offerte sopra max_prezzo, ordina per prezzo e controlla i campi obbligatori.
"""
import json
import re
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent
OBBLIGATORI = ("titolo", "negozio", "prezzo", "valida_fino", "url")


def main():
    dati = json.loads((BASE / "offerte.json").read_text(encoding="utf-8"))
    for r in dati["ricerche"]:
        tenute = []
        for o in r["offerte"]:
            mancanti = [k for k in OBBLIGATORI if not o.get(k)]
            if mancanti:
                sys.exit(f"Offerta senza {mancanti}: {o.get('titolo')}")
            if o["prezzo"] <= r["max_prezzo"] and o.get("voto", 0) >= r.get("min_voto", 0):
                tenute.append(o)
        r["offerte"] = sorted(tenute, key=lambda o: o["prezzo"])

    html_path = BASE / "index.html"
    html = html_path.read_text(encoding="utf-8")
    blocco = "/*OFFERTE_START*/" + json.dumps(dati, ensure_ascii=False) + "/*OFFERTE_END*/"
    nuovo, n = re.subn(r"/\*OFFERTE_START\*/.*?/\*OFFERTE_END\*/", lambda m: blocco, html, flags=re.S)
    if n != 1:
        sys.exit("Marcatori OFFERTE_START/END non trovati in index.html")
    html_path.write_text(nuovo, encoding="utf-8")
    tot = sum(len(r["offerte"]) for r in dati["ricerche"])
    print(f"OK: {tot} offerte incorporate in index.html")


if __name__ == "__main__":
    main()
