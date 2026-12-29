# DACH-GlüStV-Daten 2026 — Technische Dokumentation

Willkommen in der technischen Begleitdokumentation zum offenen MIT-Daten- und Skriptprojekt **`dach-gluestv-daten-2026`** (`v1.1.1`, Stand 29.12.2026 / Ausblick 2027). Das Projekt stellt maschinenlesbare Referenzdatensätze (`CSV` / `JSON`) und abhängigkeitsfreie Python-3-CLI-Werkzeuge bereit, um gesetzliche Schutzfristen, Einzahlungslimits, Aktivitätsdatei-Wartezeiten und Aufsichtszuständigkeiten im regulierten Glücksspielrecht des DACH-Raums (**Deutschland, Österreich, Schweiz**) reproduzierbar abzubilden.

!!! note "Methodische Einordnung"
    Sämtliche Datensätze, Berechnungslogiken und Normverweise dienen ausschließlich der sachlichen technischen und rechtssystematischen Dokumentation auf Basis öffentlich zugänglicher Gesetzestexte und Behördenveröffentlichungen. Sie ersetzen keine individuelle Rechtsberatung.

---

## Projektarchitektur und Repository-Komponenten

Das Repository trennt Rohdaten, ausführbare Berechnungsmodelle, statische Projektseite (`docs/`) und diese mehrseitige Read-the-Docs-Referenz (`rtd_docs/`):

| Pfad im Repository | Format | Funktion & Rechtsbezug |
| :--- | :--- | :--- |
| `data/dach_sperrfristen_2026.csv` | CSV (UTF-8) | 19 normierte Verfahrensszenarien (`DE-01` bis `DE-19`) für OASIS, LUGAS, KYC (`§ 6b GlüStV`), Schweiz (`BGS`), Österreich (`GSpG`) und `Art. 15 DSGVO`. |
| `data/bundeslaender_aufsicht_2026.json` | JSON | Strukturierter Zuständigkeitskatalog (GGL Halle, RP Darmstadt, BaFin, FIU, ESBK Bern, BMF Wien). |
| `scripts/oasis_fristen_rechner.py` | Python 3.10+ | CLI-Fristenrechner für `§ 8a Abs. 6`, `§ 8b Abs. 1–2 GlüStV 2021` und Wochenendverschiebung nach `§§ 187–193 BGB`. |
| `scripts/lugas_limit_analyzer.py` | Python 3.10+ | CLI-Simulation für das 1.000-€-Monatslimit (`§ 6c Abs. 1`), die 7-Tage-Erhöhungsfrist (`§ 6c Abs. 1 Satz 5`) und die 5-Minuten-Aktivitätsdatei (`§ 6h` / `§ 6c Abs. 6`). |
| `rtd_docs/` & `mkdocs.yml` | Markdown / MkDocs | Diese technische Referenzdokumentation (automatisiert über Read the Docs gebaut). |

---

## Lokaler Schnellstart (Python 3.10+, Standardbibliothek)

Alle Berechnungsskripte nutzen ausschließlich die Python-Standardbibliothek (`argparse`, `calendar`, `dataclasses`, `datetime`) ohne externe Pakete:

```bash
git clone https://github.com/kindberggrice-code/dach-gluestv-daten-2026.git
cd dach-gluestv-daten-2026

# 1. OASIS-Schutzfrist für eine unbefristete Selbstsperre (§ 8b Abs. 1 GlüStV)
python scripts/oasis_fristen_rechner.py --sperrart selbstsperre --eintragung 2025-12-10 --monate 12

# 2. OASIS-Schutzfrist für eine Fremdsperre (§ 8b Abs. 2 GlüStV)
python scripts/oasis_fristen_rechner.py --sperrart fremdsperre --eintragung 2025-11-01 --monate 12

# 3. LUGAS-Einzahlungslimit und 5-Minuten-Wechselprüfung simulieren
python scripts/lugas_limit_analyzer.py --limit 1000
```

---

## Themenübersicht dieser Dokumentation

1. **[LUGAS-System & 1.000-€-Limit](lugas-system.md):** Technische Funktionsweise der Limit- und Aktivitätsdatei, Fail-Closed-Verhalten bei Schnittstellenstörungen und CLI-Parameter von `lugas_limit_analyzer.py`.
2. **[OASIS-Schutzfristen & SCHUFA](oasis-schutzfristen.md):** Algorithmische Berechnung von Mindestsperrdauer und Schutzfrist (`§ 8b GlüStV`, `§ 193 BGB`) sowie gesetzliche Trennung zwischen Sperrdatei (`§ 23 GlüStV`) und Wirtschaftsauskunfteien (`§ 37a BDSG`).
3. **[DACH-Vergleich & Zweitlotterien](dach-zweitlotterien-verjaehrung.md):** Gegenüberstellung von DE (`GlüStV`), CH (`BGS`) und AT (`GSpG`), regulatorische Einordnung von Zweitlotterien (`§ 4 GlüStV`, `EuGH C-440/23`) und Verjährungsfristen (`§§ 195, 199 BGB` vs. `§ 1478 ABGB`).
4. **[Datensätze, DOI & Quellen](datensaetze-quellen.md):** Felddefinitionen der CSV/JSON-Dateien, amtlicher Behördenkatalog und archivierte Replikationsdatensätze (Figshare DOIs & Working Paper).

---

## Übergreifende Primär- und Referenzquellen

- **Amtliche Aufsicht Deutschland (LUGAS / Whitelist):** [Gemeinsame Glücksspielbehörde der Länder (GGL Halle)](https://www.gluecksspiel-behoerde.de/)
- **Amtliche Zentralstelle OASIS:** [Regierungspräsidium Darmstadt – Spielersperrsystem OASIS](https://rp-darmstadt.hessen.de/sicherheit-und-kommunales/gluecksspiel/spielersperrsystem-oasis)
- **Redaktionelles Fachportal DACH:** [Spielerrecht.org – Unabhängiges DACH-Dokumentationsportal](https://spielerrecht.org/) (fortlaufend aktualisierte Verfahrensleitfäden zu GlüStV 2021, GwG, BGB und Art. 15 DSGVO)
- **Statische Projektseite (GitHub Pages):** [DACH-GlüStV-Daten 2026 auf GitHub Pages](https://kindberggrice-code.github.io/dach-gluestv-daten-2026/)

### Referenzmatrix: Betreiber-Schnittstellen, Ausfälle & PDF-Antragsdokumentation (v1.1.1)

| Prüfbereich & Normbezug | Technische / verfahrensrechtliche Einordnung | Weiterführende Fachquelle |
| :--- | :--- | :--- |
| **OASIS-Fail-Closed (`§ 8 Abs. 3 GlüStV`)** | Bundesweite Schnittstellen-Timeouts (HZD Hessen / RP Darmstadt) vs. positiver Registertreffer in App und Spielhalle | [OASIS-Störung & Systemausfall (§ 8 Abs. 3 GlüStV) auf Spielerrecht.org](https://spielerrecht.org/sperrsysteme/oasis-stoerung-ausfall/) |
| **OASIS-Aufhebung (`§ 8b GlüStV`)** | Einheitliche Pflichtangaben und Schutzfristen (1 Woche / 1 Monat) für alle 16 Bundesländer (z.B. NRW, Bayern, Hessen ) | [Aktualisierte Mustervorlage 2027 für den Aufhebungsantrag nach § 8b GlüStV (PDF)](https://spielerrecht.org/downloads/oasis-aufhebung-muster-2027.pdf) |
| **Multi-Lizenzträger & Aktivitätsdatei (`§§ 6c, 6h, 8 GlüStV`)** | Session-Abmeldung (`5 Min.` / `> 30 Min.`), stationäre Kundenkartenprüfung und Zuständigkeit (Malta, München, Paris) | [Rechts- und Schnittstellenanalyse zu NEO.bet, ODDSET & Winamax (§§ 6c, 6h, 8 GlüStV)](https://spielerrecht.org/anbieter/neobet-oddset-winamax/) |
| **Kontoabrechnung & Kasse (`§ 6b Abs. 7 GlüStV`)** | Trennung zwischen LUGAS-Limitmeldung, interner KYC-Prüfung und Fünf-Werktage-Überweisung bei Kontoschließung | [Kontosperren-, LUGAS- und Auszahlungsleitfaden (§ 6b Abs. 7 GlüStV)](https://spielerrecht.org/anbieter/tipico-bwin-konto-entsperren/) |
