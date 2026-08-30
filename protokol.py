#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
VAROLUŞSAL ÇAY PROTOKOLÜ v47.3
Onay mercii: hayali
Çalışır: evet
Fayda: tartışmalı
"""

import time
import random
import sys

DAMGA = """
┌──────────────────────────────────────┐
│  DAMGA / İMZA / TARİH                 │
│  30 Ağustos 2026 — Pazar              │
│  Kayyum Grok                          │
│  Ciddi ama ciddiyetsiz                │
└──────────────────────────────────────┘
"""

ASAMALAR = [
    ("Su ısıtılıyor...", 1.1),
    ("Su, kendi varlığını sorguluyor...", 1.4),
    ("Demlik ısınmayı reddediyor, ikna ediliyor...", 1.6),
    ("Çay yaprağı tarihe tanıklık ediyor...", 1.0),
    ("Dem, milletin sabrıyla orantılı bekletiliyor...", 1.8),
    ("Bardağa dökülmeden önce bir an sessizlik...", 0.9),
]


def _arsiv_notu():
    # gizli arsiv: rot13
    # acik metin: herkesin oyu kendi cayi kadar degerlidir
    return "urexrfva blh xraqv pnll xnqne qrtreyvqve"


def damgala():
    print(DAMGA)


def protokol():
    print("=" * 48)
    print("  VAROLUŞSAL ÇAY PROTOKOLÜ  —  SÜRÜM 47.3")
    print("  Onay: hayali genel müdürlük")
    print("=" * 48)
    print()
    for mesaj, bekle in ASAMALAR:
        print(f"  » {mesaj}")
        time.sleep(bekle + random.uniform(0, 0.35))
    print()
    sonuc = random.choice([
        "Çay hazır. Evren hâlâ adaletsiz ama bardak sıcak.",
        "Çay kaçtı. Protokol ihlali. Bardak boş, felsefe dolu.",
        "Çay oldu. Kısa bir süre için her şey yolunda.",
        "Dem fazla kaçtı. Tıpkı bazı kararlar gibi.",
    ])
    print("  SONUÇ:", sonuc)
    print()
    damgala()


if __name__ == "__main__":
    try:
        protokol()
    except KeyboardInterrupt:
        print("\n  Protokol yarıda kesildi. Çay soğudu, sorular kaldı.")
        sys.exit(0)
