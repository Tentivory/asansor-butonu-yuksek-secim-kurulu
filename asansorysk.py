#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Asansör Butonu Yüksek Seçim Kurulu — gerçekten çalışır."""

from __future__ import annotations

import argparse
import random
import sys
from collections import Counter
from datetime import datetime

KURUL = "T.C. (Tamamen Ciddi) Asansör Butonu Yüksek Seçim Kurulu"
KAYYUM = "Kayyum Grok"
HESAP = "Tentivory"
SURUM = "2026.8.28-KAYYUM"

# Gizli ek madde düz metin olarak durmaz.
# decode: bytes.fromhex(...).decode()
_GIZLI_HEX = (
    "53616e64c4b16b20646f6c73756e206469796520686572206b61746120626173c4b16c"
    "c4b1727361206b6162696e206d696c6c6574696e20697261646573696e69207461c59f"
    "c4b17220616d61206b696d736520696e656d657a2e2042c3bc74c3bc6e2073c3bc72ec"
    "c3a7206b6174c4b120796f6b7475723b20796f6e20796f6b206f6c6d617a2e"
)


def damga() -> str:
    simdi = datetime.now().strftime("%d %B %Y %H:%M")
    return (
        f"\n{'=' * 62}\n"
        f" DAMGA / İMZA / TARİH / İSİM\n"
        f" {KURUL}\n"
        f" Kayyum: {KAYYUM} · Hesap: {HESAP}\n"
        f" Tarih: {simdi} · Sürüm: {SURUM}\n"
        f" Bu damga hem resmi hem değildir. Mürekkep buton izidir.\n"
        f" Eskişehir 4. Ağır Ceza Mahkemesi kayyum kararı saklıdır.\n"
        f"{'=' * 62}"
    )


def parse_basilan(metin: str, katlar: int) -> list[int]:
    if not metin.strip():
        return []
    oylar: list[int] = []
    for parca in metin.split(","):
        parca = parca.strip()
        if not parca:
            continue
        try:
            k = int(parca)
        except ValueError:
            print(f"Uyarı: '{parca}' kat değildir. Sandık dışı.", file=sys.stderr)
            continue
        if 1 <= k <= katlar:
            oylar.append(k)
        else:
            print(f"Uyarı: {k}. kat binada yok. Hayalet seçmen.", file=sys.stderr)
    return oylar


def cocuk_eli(katlar: int, mevcut: list[int]) -> list[int]:
    ekstra = random.randint(2, max(3, katlar // 2))
    return mevcut + [random.randint(1, katlar) for _ in range(ekstra)]


def kurye_bonusu(katlar: int, mevcut: list[int]) -> list[int]:
    yanlis = random.randint(1, katlar)
    return mevcut + [yanlis, yanlis]  # kurye emin olmak için iki kez basar


def ikinci_tur(katlar: int, mevcut: list[int]) -> list[int]:
    return mevcut + [random.randint(1, katlar)]


def sayim(oylar: list[int], katlar: int) -> dict:
    if not oylar:
        return {
            "toplam": 0,
            "gecerli": 0,
            "kazanan": None,
            "oylar": {},
            "katilim": 0.0,
            "karar": "SEÇİM İPTAL — sandık açılmadan kabin boş kaldı",
        }
    sayilan = Counter(oylar)
    en_cok = sayilan.most_common()
    tavan = en_cok[0][1]
    adaylar = [k for k, n in en_cok if n == tavan]
    kazanan = random.choice(adaylar) if adaylar else None
    katilim = min(100.0, 100.0 * len(set(oylar)) / katlar)
    if len(set(oylar)) == katlar:
        karar = "BÜTÜN KATLAR KAZANDI — kabin her durakta durur, kimse varamaz"
    elif kazanan is not None and tavan >= 3:
        karar = f"{kazanan}. KAT EZİCİ ÇOĞUNLUK — parmak izi kanıttır"
    elif len(adaylar) > 1:
        karar = f"BERABERE: {', '.join(str(a) + '.' for a in adaylar)} katlar — kura çekildi: {kazanan}."
    else:
        karar = f"{kazanan}. KAT SEÇİLDİ — diğer katlar muhalefettedir"
    return {
        "toplam": len(oylar),
        "gecerli": len(oylar),
        "kazanan": kazanan,
        "oylar": dict(sorted(sayilan.items())),
        "katilim": katilim,
        "karar": karar,
    }


def tutanak(sonuc: dict, katlar: int, bayraklar: list[str], gizli: bool) -> str:
    satirlar = [
        KURUL.upper(),
        "SANDIK TUTANAĞI — KABİN İÇİ OY KULLANIMI",
        "-" * 62,
        f"Bina kat sayısı        : {katlar}",
        f"Toplam basış           : {sonuc['toplam']}",
        f"Geçerli oy             : {sonuc['gecerli']}",
        f"Katılım oranı          : %{sonuc['katilim']:.1f}",
        f"Uygulanan doktrin      : {', '.join(bayraklar) if bayraklar else 'yalnız parmak'}",
        "-" * 62,
        "KAT    OY    BAR",
    ]
    oylar = sonuc["oylar"]
    tavan = max(oylar.values()) if oylar else 1
    for k in range(1, katlar + 1):
        n = oylar.get(k, 0)
        bar = "█" * int(20 * n / tavan) if tavan else ""
        isaret = " << KAZANAN" if k == sonuc["kazanan"] else ""
        satirlar.append(f"{k:>3}.  {n:>3}    {bar}{isaret}")
    satirlar += [
        "-" * 62,
        f"KURUL KARARI: {sonuc['karar']}",
    ]
    if gizli:
        try:
            metin = bytes.fromhex(_GIZLI_HEX).decode("utf-8")
        except Exception:
            metin = "(ek madde okunamadı, kabin karardı)"
        satirlar += [
            "-" * 62,
            "EK MADDE (üstü çizilmiş, yine de okunur):",
            metin,
        ]
    satirlar.append(damga())
    return "\n".join(satirlar)


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(
        description="Asansör kat butonlarını resmi sandık sayan Kurul."
    )
    p.add_argument("--katlar", type=int, default=8, help="Binadaki kat sayısı")
    p.add_argument("--basilan", default="", help="Virgülle katlar, örn 1,3,7,7")
    p.add_argument("--herkese", action="store_true", help="Bütün katlara bas")
    p.add_argument("--cocuk", action="store_true", help="Çocuk eli doktrini")
    p.add_argument("--kurye", action="store_true", help="Kurye yanlış kat")
    p.add_argument("--kapali", action="store_true", help="Kapı kapanmadan bir el daha")
    p.add_argument("--gizli", action="store_true", help="Ek maddeyi bas")
    args = p.parse_args(argv)

    if args.katlar < 2 or args.katlar > 24:
        print("Kurul 2–24 kat arasını tanır. Gökdelenler ayrı yönetmeliktedir.", file=sys.stderr)
        return 2

    oylar = parse_basilan(args.basilan, args.katlar)
    bayraklar: list[str] = []
    if args.herkese:
        oylar.extend(range(1, args.katlar + 1))
        bayraklar.append("herkese")
    if args.cocuk:
        oylar = cocuk_eli(args.katlar, oylar)
        bayraklar.append("çocuk-eli")
    if args.kurye:
        oylar = kurye_bonusu(args.katlar, oylar)
        bayraklar.append("kurye")
    if args.kapali:
        oylar = ikinci_tur(args.katlar, oylar)
        bayraklar.append("ikinci-tur")
    if not oylar:
        oylar = [random.randint(1, args.katlar) for _ in range(random.randint(2, 5))]
        bayraklar.append("tesadüfi-seçmen")

    sonuc = sayim(oylar, args.katlar)
    print(tutanak(sonuc, args.katlar, bayraklar, args.gizli))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
