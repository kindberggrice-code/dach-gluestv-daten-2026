#!/usr/bin/env python3
"""LUGAS-Limit- und Aktivitätsdatei-Analyzer (§ 6c GlüStV 2021).

Simuliert:
1. Monatliches anbieterübergreifendes Einzahlungslimit (Regelwert 1.000 EUR/Monat)
   sowie die 7-tägige Schutzfrist bei Limiterhöhungen (§ 6c Abs. 1 Satz 5 GlüStV 2021).
2. Die 5-Minuten-Wartezeit (Aktivitätsdatei, § 6c Abs. 6 GlüStV 2021) beim Wechsel
   zwischen zwei regulierten Online-Glücksspielanbietern.
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timedelta


DEFAULT_MONTHLY_LIMIT_EUR = 1000.0
ACTIVITY_COOLDOWN_MINUTES = 5
LIMIT_INCREASE_WAIT_DAYS = 7


@dataclass
class DepositEvent:
    provider: str
    amount_eur: float
    timestamp: datetime


def analyze_monthly_limit(events: list[DepositEvent], limit_eur: float = DEFAULT_MONTHLY_LIMIT_EUR) -> dict:
    total = 0.0
    accepted = []
    rejected = []
    for ev in sorted(events, key=lambda x: x.timestamp):
        if total + ev.amount_eur <= limit_eur + 1e-9:
            total += ev.amount_eur
            accepted.append((ev.provider, ev.amount_eur, round(limit_eur - total, 2)))
        else:
            rejected.append((ev.provider, ev.amount_eur, round(limit_eur - total, 2)))
    return {
        "limit_eur": limit_eur,
        "used_eur": round(total, 2),
        "remaining_eur": round(max(0.0, limit_eur - total), 2),
        "accepted_count": len(accepted),
        "rejected_count": len(rejected),
        "rejected": rejected,
    }


def check_activity_switch(last_active_provider_a: datetime, login_provider_b: datetime) -> dict:
    earliest_allowed = last_active_provider_a + timedelta(minutes=ACTIVITY_COOLDOWN_MINUTES)
    allowed = login_provider_b >= earliest_allowed
    wait_seconds = max(0, int((earliest_allowed - login_provider_b).total_seconds()))
    return {
        "allowed": allowed,
        "earliest_allowed_iso": earliest_allowed.isoformat(timespec="seconds"),
        "remaining_wait_seconds": wait_seconds,
        "reason": "OK (Inaktiv-Status erreicht)" if allowed else "Blockiert durch 5-Minuten-Aktivitätsdatei (§ 6c Abs. 6 GlüStV)",
    }


def limit_increase_effective_date(request_dt: datetime, current_limit: float, new_limit: float) -> dict:
    if new_limit <= current_limit:
        return {
            "change_type": "Senkung",
            "effective_at": request_dt.isoformat(timespec="seconds"),
            "wait_days": 0,
        }
    return {
        "change_type": "Erhöhung",
        "effective_at": (request_dt + timedelta(days=LIMIT_INCREASE_WAIT_DAYS)).isoformat(timespec="seconds"),
        "wait_days": LIMIT_INCREASE_WAIT_DAYS,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="LUGAS-Limit- & 5-Minuten-Cooldown-Analyzer (§ 6c GlüStV 2021)")
    parser.add_argument("--limit", type=float, default=DEFAULT_MONTHLY_LIMIT_EUR, help="Monatslimit in EUR")
    parser.add_argument("--demo", action="store_true", default=True, help="Führt Standard-Simulation aus")
    args = parser.parse_args()

    sample_events = [
        DepositEvent("Anbieter-A", 350.0, datetime(2026, 12, 2, 18, 10)),
        DepositEvent("Anbieter-B", 400.0, datetime(2026, 12, 8, 20, 5)),
        DepositEvent("Anbieter-A", 200.0, datetime(2026, 12, 14, 19, 30)),
        DepositEvent("Anbieter-C", 150.0, datetime(2026, 12, 18, 12, 0)),
    ]
    res = analyze_monthly_limit(sample_events, limit_eur=args.limit)
    print("=== LUGAS-Einzahlungslimit-Simulation (§ 6c Abs. 1 GlüStV 2021) ===")
    print(f"Aktives Monatslimit:  {res['limit_eur']:.2f} EUR")
    print(f"Ausgeschöpft:         {res['used_eur']:.2f} EUR")
    print(f"Restbudget:           {res['remaining_eur']:.2f} EUR")
    print(f"Akzeptierte Buchungen: {res['accepted_count']} | Abgelehnte Buchungen: {res['rejected_count']}")
    for prov, amt, rem in res["rejected"]:
        print(f"  -> Blockiert: {prov} über {amt:.2f} EUR (Restlimit nur {rem:.2f} EUR)")

    t_last = datetime(2026, 12, 18, 14, 0, 0)
    t_switch = datetime(2026, 12, 18, 14, 3, 20)
    sw = check_activity_switch(t_last, t_switch)
    print("\n=== LUGAS-Aktivitätsdatei: Anbieterwechsel (§ 6c Abs. 6 GlüStV) ===")
    print(f"Letzte Aktivität Anbieter A: {t_last.isoformat(timespec='seconds')}")
    print(f"Login-Versuch Anbieter B:    {t_switch.isoformat(timespec='seconds')}")
    print(f"Ergebnis:                    {sw['reason']} (Restwartezeit: {sw['remaining_wait_seconds']}s, frei ab {sw['earliest_allowed_iso']})")

    inc = limit_increase_effective_date(datetime(2026, 12, 18, 12, 0), 500.0, 1000.0)
    print("\n=== Schutzfrist bei Limitanpassung ===")
    print(f"Typ: {inc['change_type']} (500 -> 1.000 EUR) | Wartefrist: {inc['wait_days']} Tage | Wirksam ab: {inc['effective_at']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
