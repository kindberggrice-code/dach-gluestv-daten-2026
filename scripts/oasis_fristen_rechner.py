#!/usr/bin/env python3
"""CLI-Rechner für OASIS-Mindestsperrdauern und Schutzfristen nach § 8b GlüStV 2021 & §§ 187–193 BGB.

Berechnet:
1. Frühestes zulässiges Antragsdatum nach Ablauf der Mindestsperrdauer (§ 8a Abs. 6 GlüStV 2021)
2. Fristende der gesetzlichen Schutzfrist ab Antragseingang (§ 8b Abs. 1: 1 Woche bei Selbstsperre,
   § 8b Abs. 2: 1 Monat bei Fremdsperre) unter Berücksichtigung von § 193 BGB (Wochenende).
"""

from __future__ import annotations

import argparse
import calendar
from dataclasses import dataclass
from datetime import date, timedelta


def add_months(base: date, months: int) -> date:
    """Addiert Kalendermonate analog §§ 187 Abs. 1, 188 Abs. 2 BGB."""
    total_months = (base.month - 1) + months
    year = base.year + total_months // 12
    month = (total_months % 12) + 1
    last_day = calendar.monthrange(year, month)[1]
    day = min(base.day, last_day)
    return date(year, month, day)


def adjust_bgb_193(target: date) -> tuple[date, bool]:
    """Verschiebt Fristende auf den nächsten Werktag, falls Samstag/Sonntag (§ 193 BGB)."""
    if target.weekday() == 5:  # Samstag
        return target + timedelta(days=2), True
    if target.weekday() == 6:  # Sonntag
        return target + timedelta(days=1), True
    return target, False


@dataclass
class OasisCalculation:
    sperrart: str
    eintragung: date
    mindestdauer_monate: int
    fruehester_antrag: date
    antragsdatum: date
    schutzfrist_ende_roh: date
    schutzfrist_ende_bgb193: date
    bgb193_verschoben: bool
    frueheste_entsperrung: date


def berechne_oasis_fristen(
    sperrart: str,
    eintragung: date,
    mindestdauer_monate: int = 12,
    antragsdatum: date | None = None,
) -> OasisCalculation:
    sperrart = sperrart.lower().strip()
    if sperrart not in {"selbstsperre", "fremdsperre"}:
        raise ValueError("sperrart muss 'selbstsperre' oder 'fremdsperre' sein.")
    if sperrart == "selbstsperre" and mindestdauer_monate < 3:
        raise ValueError("Reguläre Selbstsperre nach § 8a Abs. 6 GlüStV erfordert mindestens 3 Monate.")
    if sperrart == "fremdsperre" and mindestdauer_monate < 12:
        mindestdauer_monate = 12

    # Ablauf der Mindestsperrfrist nach § 188 Abs. 2 BGB -> Antrag am Folgetag zulässig
    ablauf_mindest = add_months(eintragung, mindestdauer_monate)
    fruehester_antrag = ablauf_mindest + timedelta(days=1)

    effektiver_antrag = antragsdatum if (antragsdatum and antragsdatum >= fruehester_antrag) else fruehester_antrag

    if sperrart == "selbstsperre":
        # § 8b Abs. 1 GlüStV 2021: Schutzfrist 1 Woche ab Eingang beim RP Darmstadt
        schutz_roh = effektiver_antrag + timedelta(days=7)
    else:
        # § 8b Abs. 2 GlüStV 2021: Schutzfrist 1 Monat ab Eingang
        schutz_roh = add_months(effektiver_antrag, 1)

    schutz_193, verschoben = adjust_bgb_193(schutz_roh)
    frueheste_entsperrung = schutz_193 + timedelta(days=1)

    return OasisCalculation(
        sperrart=sperrart,
        eintragung=eintragung,
        mindestdauer_monate=mindestdauer_monate,
        fruehester_antrag=fruehester_antrag,
        antragsdatum=effektiver_antrag,
        schutzfrist_ende_roh=schutz_roh,
        schutzfrist_ende_bgb193=schutz_193,
        bgb193_verschoben=verschoben,
        frueheste_entsperrung=frueheste_entsperrung,
    )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="OASIS-Schutzfristenrechner (§ 8b GlüStV 2021 & §§ 187–193 BGB)"
    )
    parser.add_argument("--sperrart", choices=["selbstsperre", "fremdsperre"], default="selbstsperre")
    parser.add_argument("--eintragung", default="2025-12-10", help="Datum der Sperre (YYYY-MM-DD)")
    parser.add_argument("--monate", type=int, default=12, help="Mindestsperrdauer in Monaten (3-12+)")
    parser.add_argument("--antrag", default="", help="Optionales Eingangsdatum des Antrags (YYYY-MM-DD)")
    args = parser.parse_args()

    eintrag = date.fromisoformat(args.eintragung)
    antrag = date.fromisoformat(args.antrag) if args.antrag else None
    res = berechne_oasis_fristen(args.sperrart, eintrag, args.monate, antrag)

    print("=== OASIS-Schutzfristenrechner (Rechtsstand 2026) ===")
    print(f"Sperrart:                     {res.sperrart.capitalize()}")
    print(f"Eintragungsdatum:             {res.eintragung.isoformat()}")
    print(f"Mindestdauer:                 {res.mindestdauer_monate} Monate")
    print(f"Frühester zulässiger Antrag:  {res.fruehester_antrag.isoformat()}")
    print(f"Zugrunde gelegter Antrag:     {res.antragsdatum.isoformat()}")
    print(f"Ende Schutzfrist (§ 188 BGB): {res.schutzfrist_ende_roh.isoformat()}")
    if res.bgb193_verschoben:
        print(f"Fristende nach § 193 BGB:     {res.schutzfrist_ende_bgb193.isoformat()} (Wochenend-Verschiebung)")
    print(f"Früheste Entsperrung:         {res.frueheste_entsperrung.isoformat()}")
    print("Hinweis: Landesspezifische Feiertage (Hessen / RP Darmstadt) zusätzlich prüfen.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
