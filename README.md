# DACH-GlüStV-Daten 2026: Offener Datensatz & Python-Fristenrechner (OASIS, LUGAS, BGS, GSpG)

Offenes, reproduzierbares Daten- und Skriptprojekt zur vergleichenden Analyse gesetzlicher Schutzfristen, Mindestsperrdauern, Einzahlungslimits und Aufsichtszuständigkeiten im regulierten Glücksspielrecht des DACH-Raums (**Deutschland, Österreich, Schweiz**, v1.1.1 Stand 29.12.2026 / Ausblick 2027).

> **Lizenz:** MIT (`LICENSE`) · **Projektseite (GitHub Pages):** `https://kindberggrice-code.github.io/dach-gluestv-daten-2026/` · **MkDocs-Referenz (Read the Docs):** `https://dach-gluestv-daten-2026.readthedocs.io/de/latest/`

---

## Projektstruktur

```text
dach-gluestv-daten-2026/
├── LICENSE                                  # MIT-Lizenz (2026 Markus Lindner)
├── README.md                                # Projektdokumentation & Replikationsanleitung
├── data/
│   ├── dach_sperrfristen_2026.csv           # 19 normierte Szenarien (DE/AT/CH, OASIS/LUGAS/BGS/GSpG/DSGVO)
│   └── bundeslaender_aufsicht_2026.json     # Strukturierter Behördenkatalog (GGL, RP Darmstadt, BaFin, FIU, ESBK, BMF)
├── scripts/
│   ├── oasis_fristen_rechner.py             # CLI-Rechner für § 8b GlüStV 2021 & §§ 187–193 BGB
│   └── lugas_limit_analyzer.py              # CLI-Simulation für § 6c GlüStV (1.000-€-Limit & 5-Minuten-Wartezeit)
└── docs/
    ├── index.html                           # Statische Projektdokumentation (GitHub Pages)
    ├── robots.txt                           # Crawler-Freigabe & Sitemap-Verweis
    └── sitemap.xml                          # XML-Sitemap
```

---

## Schnellstart (Python 3.10+, keine externen Abhängigkeiten)

### 1. OASIS-Schutzfristenrechner (`§ 8b GlüStV 2021` & `§§ 187–193 BGB`)

Berechnet das früheste zulässige Antragsdatum nach Ablauf der Mindestsperrdauer (`§ 8a Abs. 6 GlüStV 2021`) sowie das Ende der gesetzlichen Schutzfrist (1 Woche bei Selbstsperre gemäß `§ 8b Abs. 1`, 1 Monat bei Fremdsperre gemäß `§ 8b Abs. 2`) inklusive Wochenendverschiebung nach `§ 193 BGB`:

```bash
python scripts/oasis_fristen_rechner.py --sperrart selbstsperre --eintragung 2025-12-10 --monate 12
python scripts/oasis_fristen_rechner.py --sperrart fremdsperre --eintragung 2025-11-01 --monate 12
```

### 2. LUGAS-Limit- und Aktivitätsdatei-Analyzer (`§ 6c GlüStV 2021`)

Simuliert das anbieterübergreifende monatliche Einzahlungslimit (Regelwert `1.000 €`), die 7-tägige Schutzfrist bei Limiterhöhungen (`§ 6c Abs. 1 Satz 5`) sowie die 5-Minuten-Wartezeit beim Anbieterwechsel (`§ 6c Abs. 6 GlüStV 2021`):

```bash
python scripts/lugas_limit_analyzer.py --limit 1000
```

---

## Weiterführende Fachdokumentation & Rechtsgrundlagen

### Strukturierte Verfahrensanalysen (DACH 2026/2027)
- [OASIS-Störung & Systemausfall (§ 8 Abs. 3 GlüStV) auf Spielerrecht.org](https://spielerrecht.org/sperrsysteme/oasis-stoerung-ausfall/)
- [Jahreswechsel-Analyse 2027 zu LUGAS-Reset und Verjährung (Spielerrecht.org)](https://spielerrecht.org/aktuelles/lugas-jahreswechsel-monatsreset-verjaehrung-2027/)
- [Technische Dokumentation zu LUGAS-Störungen und 5-Minuten-Wartezeit (§ 6c GlüStV)](https://spielerrecht.org/sperrsysteme/lugas-stoerung-fehler/)
- [Verfahrensübersicht zu OASIS-Schutzfristen und Antrag beim RP Darmstadt (§ 8b GlüStV)](https://spielerrecht.org/sperrsysteme/oasis-aufheben-dauer/)
- [Regulatorische Übersicht zum monatlichen 1.000-€-Einzahlungslimit](https://spielerrecht.org/sperrsysteme/lugas-limit/)
- [Aktualisierte Mustervorlage 2027 für den Aufhebungsantrag nach § 8b GlüStV (PDF)](https://spielerrecht.org/downloads/oasis-aufhebung-muster-2027.pdf)
- [Rechts- und Schnittstellenanalyse zu NEO.bet, ODDSET & Winamax (§§ 6c, 6h, 8 GlüStV)](https://spielerrecht.org/anbieter/neobet-oddset-winamax/)
- [Kontosperren-, LUGAS- und Auszahlungsleitfaden (§ 6b Abs. 7 GlüStV)](https://spielerrecht.org/anbieter/tipico-bwin-konto-entsperren/)
- [Übersicht zu OASIS & SCHUFA (§ 23 GlüStV, § 37a BDSG)](https://spielerrecht.org/sperrsysteme/oasis-sperre-schufa/)
- [Fachanalyse zu Zweitlotterien (§ 4 GlüStV) und EuGH C-440/23](https://spielerrecht.org/anbieter/lottohelden-lottoland-geld-zurueck/)
- [Spielerrecht.org: Unabhängiges DACH-Dokumentationsportal](https://spielerrecht.org/)

### Amtliche Primärquellen & Aufsichtsbehörden
- [Regierungspräsidium Darmstadt: Zentralstelle Spielersperrsystem OASIS](https://rp-darmstadt.hessen.de/sicherheit-und-kommunales/gluecksspiel/spielersperrsystem-oasis)
- [Gemeinsame Glücksspielbehörde der Länder (GGL Halle)](https://www.gluecksspiel-behoerde.de/)
- [Bayern.Recht: Glücksspielstaatsvertrag 2021 (GlüStV 2021)](https://www.gesetze-bayern.de/)
- [Bundesministerium der Justiz: §§ 195, 199 BGB (Verjährung)](https://www.gesetze-im-internet.de/bgb/__195.html)
- [Bundesministerium der Justiz: Bürgerliches Gesetzbuch (BGB §§ 187–193)](https://www.gesetze-im-internet.de/bgb/)

### Replikationsdatensätze & Weiterführende Primärquellen
- [Figshare Dataset #4 (DOI 10.6084/m9.figshare.35509534.v1): DACH-Regulierung 2027 (BGS, GSpG, GlüStV 2021, 20 Szenarien)](https://doi.org/10.6084/m9.figshare.35509534.v1)
- [Figshare Dataset #3 (DOI 10.6084/m9.figshare.35449867.v1): Zweitlotterien (§ 4 GlüStV) & Verjährungsmodellierung DACH 2026](https://doi.org/10.6084/m9.figshare.35449867.v1)
- [Figshare Dataset #2 (DOI 10.6084/m9.figshare.35348128.v1): Verwaltungsrechtliche Schutzfristen DACH 2026](https://doi.org/10.6084/m9.figshare.35348128.v1)
- [Figshare Dataset #1 (DOI 10.6084/m9.figshare.35305861): Empirische Modellierung § 40 RennwLottG & RTP 2026](https://doi.org/10.6084/m9.figshare.35305861)
- [Academia.edu Working Paper 2026: GwG (§§ 10, 15, 43–47), § 6b GlüStV & § 286 BGB](https://www.academia.edu/184299029/Working_Paper_2026_Geldw%C3%A4schepr%C3%A4vention_10_15_43_47_GwG_KYC_Auszahlungsfristen_6b_Gl%C3%BCStV_und_Verzugsrechte_286_288_BGB_im_europ%C3%A4ischen_Zahlungsverkehr)

---

*Hinweis: Alle Skripte und Datensätze dienen ausschließlich der sachlichen technischen und rechtssystematischen Dokumentation (Rechtsstand Dezember 2026) und stellen keine individuelle Rechtsberatung dar.*
