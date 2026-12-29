# LUGAS-Aktivitätsdatei, Störungslogik & 1.000-€-Limit (§§ 6c, 6h GlüStV 2021)

Das **Länderübergreifende Glücksspielaufsichtssystem (LUGAS)** wird von der [Gemeinsamen Glücksspielbehörde der Länder (GGL)](https://www.gluecksspiel-behoerde.de/) betrieben und umfasst zwei getrennte Zentraldateien, die im Skript `scripts/lugas_limit_analyzer.py` deterministisch modelliert werden:

1. **Limitdatei (`§ 6c Abs. 1 GlüStV 2021`):** Anbieterübergreifendes monatliches Einzahlungslimit (Regelwert `1.000,00 €` pro Kalendermonat). Maßgeblich ist gemäß `§ 6c Abs. 1 Satz 7 GlüStV 2021` die **Bruttosumme der Einzahlungen** — Auszahlungen oder Gewinne werden nicht gegengerechnet.
2. **Aktivitätsdatei (`§ 6h GlüStV 2021`):** Technisches Verbot des parallelen Spielens bei mehreren erlaubten Online-Anbietern inklusive obligatorischer **5-Minuten-Wartezeit** nach einer regulären Abmeldung, bevor ein Statuswechsel von `aktiv` auf `inaktiv` freigegeben wird.

---

## Technischer Ablauf & Fehlerklassen bei LUGAS-Schnittstellen

Im Produktivbetrieb erlaubter Anbieter treten regelmäßig Zustandsabweichungen zwischen lokaler Spielersitzung, Zahlungsdienstleister (PSP) und zentralem LUGAS-Safe-Server auf. Das System arbeitet nach dem **Fail-Closed-Prinzip** (`§ 6c Abs. 6 GlüStV 2021`): Ist die Zentraldatei im Wartungsfenster oder liefert sie keinen positiven Abgleich, muss der Anbieter die Transaktion bzw. Spielteilnahme blockieren.

| Fehlerbild / Status | Normgrundlage | Technische Ursache | Dokumentierte Prüf- und Abhilfeschritte |
| :--- | :--- | :--- | :--- |
| **5-Minuten-Pause trotz fehlendem Parallelspiel** | `§ 6h Abs. 2–5 GlüStV 2021` | Verwaiste Session (App ohne explizites *Abmelden* geschlossen oder aktiver Hintergrund-Tab). Ein neuer Login-Versuch kann den Timer verlängern. | Alle Browser-Tabs/Apps regulär abmelden; ohne Abmeldung greift erst das Inaktivitäts-Timeout (> 30 Min.). Nach regulärem Logout 6 volle Minuten ohne neuen Versuch abwarten. |
| **60-Minuten-Spielunterbrechung (Slots)** | `§ 6h Abs. 7` & `§ 22a Abs. 9 GlüStV 2021` | Gesetzlich vorgeschriebener Realitätscheck nach 60 Minuten Spielzeit zzgl. 5 Minuten Pause bei virtuellen Automatenspielen. | Keine Schnittstellenstörung und keine OASIS-Sperre; reguläres Systemverhalten. |
| **Abbuchung erfolgt, aber keine Gutschrift („Hold“)** | `§ 6c Abs. 1 & 6 GlüStV 2021` | PSP-Autorisierung (z. B. PayPal/Klarna) erfolgt vor negativer LUGAS-Limitantwort (Fail-Closed). | Keine zweite Einzahlung anstoßen; Transaktions-ID und Zeitstempel sichern; Anbieter um Abgleich- und Clearing-Protokoll bitten (`Art. 15 DSGVO`). |
| **Limiterhöhung greift nicht sofort** | `§ 6c Abs. 1 Satz 5 GlüStV 2021` | Gesetzliche 7-Tage-Schutzfrist für jede Erhöhung (Senkungen greifen dagegen sofort). | Änderungszeitstempel prüfen; erst nach exakt `7 × 24` Stunden ist das neue Limit aktiv. |

Für detaillierte Fehlerbilder, praxisnahe Störungsdiagnosen und die rechtliche Abgrenzung von Zahlungsvormerkungen verweist das Projekt auf die fortlaufend gepflegte [Technische Dokumentation zu LUGAS-Störungen und 5-Minuten-Wartezeit (§§ 6c, 6h GlüStV) auf Spielerrecht.org](https://spielerrecht.org/sperrsysteme/lugas-stoerung-fehler/) sowie auf die [Regulatorische Übersicht zum monatlichen 1.000-€-Einzahlungslimit (§ 6c GlüStV)](https://spielerrecht.org/sperrsysteme/lugas-limit/). Anbieterbezogene Unterschiede beim Schnittstellen-Handshake, beim App-Wechsel und bei der Guthabenabrechnung nach Kontoschließung ergänzen die [Rechts- und Schnittstellenanalyse zu NEO.bet, ODDSET & Winamax (§§ 6c, 6h, 8 GlüStV)](https://spielerrecht.org/anbieter/neobet-oddset-winamax/) sowie der [Kontosperren-, LUGAS- und Auszahlungsleitfaden (§ 6b Abs. 7 GlüStV)](https://spielerrecht.org/anbieter/tipico-bwin-konto-entsperren/).

### Jahreswechsel 2026/2027: Kalendermonatsreset und 7-Tage-Schutzfrist

Das zentrale Einzahlungslimit setzt sich technisch nicht rollierend nach 30 Tagen zurück, sondern strikt am **1. Kalendertag um 00:00 Uhr MEZ** (am Jahreswechsel also am `01.01.2027, 00:00 Uhr`). Limiterhöhungen, die erst zwischen den Feiertagen (etwa am `29.12.2026`) beantragt werden, unterliegen weiter der vollen 7-Tage-Frist nach `§ 6c Abs. 1 Satz 5 GlüStV 2021` und greifen erst ab `06.01.2027`. Eine detaillierte Auswertung der Stichtage zum Jahreswechsel sowie der parallel laufenden BGB-Verjährungsregeln dokumentiert der Beitrag [LUGAS-Monatsreset zum Jahreswechsel 2027 und Verjährungsfristen (§§ 195, 199 BGB)](https://spielerrecht.org/aktuelles/lugas-jahreswechsel-monatsreset-verjaehrung-2027/).

---

## API- und CLI-Referenz: `scripts/lugas_limit_analyzer.py`

Das Skript kapselt drei reine Python-Funktionen für reproduzierbare Plausibilitätsprüfungen:

### 1. `analyze_monthly_limit(events, limit_eur=1000.0)`

Sortiert eine Liste von `DepositEvent(provider, amount_eur, timestamp)` chronologisch und prüft jede Buchung gegen die kumulierte Monatsobergrenze:

```python
from datetime import datetime
from scripts.lugas_limit_analyzer import DepositEvent, analyze_monthly_limit

events = [
    DepositEvent("Anbieter-A", 350.0, datetime(2026, 12, 2, 18, 10)),
    DepositEvent("Anbieter-B", 400.0, datetime(2026, 12, 8, 20, 5)),
    DepositEvent("Anbieter-A", 200.0, datetime(2026, 12, 14, 19, 30)),
    DepositEvent("Anbieter-C", 150.0, datetime(2026, 12, 18, 12, 0)),
]
result = analyze_monthly_limit(events, limit_eur=1000.0)
# result["used_eur"] == 950.0, result["remaining_eur"] == 50.0, result["rejected_count"] == 1
```

### 2. `check_activity_switch(last_active_provider_a, login_provider_b)`

Validiert den frühesten zulässigen Wechselzeitpunkt (`last_active_provider_a + 5 Minuten`) und gibt die exakte Restwartezeit in Sekunden (`remaining_wait_seconds`) zurück.

### 3. `limit_increase_effective_date(request_dt, current_limit, new_limit)`

Unterscheidet deterministisch zwischen einer **Senkung** (`wait_days = 0`, sofortige Wirkung) und einer **Erhöhung** (`wait_days = 7`, Wirkung nach 7 Tagen Schutzfrist gemäß `§ 6c Abs. 1 Satz 5 GlüStV 2021`).

### Beispielausgabe der Kommandozeile

```text
$ python scripts/lugas_limit_analyzer.py --limit 1000
=== LUGAS-Einzahlungslimit-Simulation (§ 6c Abs. 1 GlüStV 2021) ===
Aktives Monatslimit:  1000.00 EUR
Ausgeschöpft:         950.00 EUR
Restbudget:           50.00 EUR
Akzeptierte Buchungen: 3 | Abgelehnte Buchungen: 1
  -> Blockiert: Anbieter-C über 150.00 EUR (Restlimit nur 50.00 EUR)

=== LUGAS-Aktivitätsdatei: Anbieterwechsel (§ 6c Abs. 6 GlüStV) ===
Letzte Aktivität Anbieter A: 2026-12-18T14:00:00
Login-Versuch Anbieter B:    2026-12-18T14:03:20
Ergebnis:                    Blockiert durch 5-Minuten-Aktivitätsdatei (§ 6c Abs. 6 GlüStV) (Restwartezeit: 100s, frei ab 2026-12-18T14:05:00)
```

---

## Amtliche Rechtsgrundlagen (Co-Citations)

- [GGL — FAQ für Spielende zu LUGAS](https://www.gluecksspiel-behoerde.de/de/fuer-spielende/informationen-fuer-spielende-faqs/faq-fuer-spielende-lugas)
- [Bayern.Recht — Volltext des Glücksspielstaatsvertrags 2021 (GlüStV 2021)](https://www.gesetze-bayern.de/Content/Document/StVGlueStV2021)
