# Datensätze, DOI-Referenzen & Behördenkatalog

Diese Seite dokumentiert das Datenschema der im Repository enthaltenen CSV- und JSON-Dateien sowie die zugehörigen wissenschaftlich archivierten Replikationsdatensätze (Figshare DOIs, Working Paper) und weiterführenden technischen Quellen aus dem Jahr 2026.

---

## Schema-Dokumentation

### 1. `data/dach_sperrfristen_2026.csv` (19 normierte Szenarien)

| Spalte | Datentyp | Beschreibung |
| :--- | :--- | :--- |
| `scenario_id` | String | Eindeutige Kennung (`DE-01` bis `DE-19`). |
| `jurisdiction` | String | Rechtsraum (`DE`, `CH`, `AT`, `DE/EU`). |
| `system` | String | Betroffenes System (`OASIS`, `LUGAS`, `KYC/GlüStV`, `BGS`, `GSpG`, `DSGVO`). |
| `sperrart` | String | Kurzbezeichnung des Verfahrens- oder Fristenszenarios. |
| `rechtsgrundlage` | String | Maßgebliche Norm (`GlüStV 2021`, `BGS`, `GSpG`, `DSGVO`). |
| `mindestdauer_monate` | Integer | Gesetzliche Mindestsperrdauer in Monaten (`0` falls keine Mindestdauer). |
| `schutzfrist_aufhebung_tage` | Integer | Gesetzliche Schutz- bzw. Wartefrist in Tagen (`7` = 1 Woche, `30` = 1 Monat). |
| `antrag_erforderlich` | Enum (`ja`/`nein`) | Ob ein ausdrücklicher Antrag erforderlich ist oder die Frist automatisch endet. |
| `behoerde` | String | Zuständige Behörde oder regulierte Stelle. |
| `hinweis_2026` | String | Kompakte verfahrensrechtliche Erläuterung (Rechtsstand Dezember 2026). |

### 2. `data/bundeslaender_aufsicht_2026.json`

JSON-Struktur (`schema_version: "2026.12"`, Lizenz `MIT`) mit sechs zentralen Aufsichtsstellen: `ggl-halle`, `rp-darmstadt`, `bafin`, `fiu-zoll`, `esbk-ch` und `bmf-at`, jeweils inklusive Zuständigkeitsliste (`competence`), Rechtsgrundlagen (`legal_basis`) und amtlicher Referenz-URL (`official_url`).

---

## Archivierte Replikationsdatensätze & Wissenschaftliche DOIs (2026)

Für die quantitative Replikation einzelner Teilbereiche (Einsatzsteuer/RTP, DACH-Schutzfristen, Zweitlotterien/Verjährung sowie GwG/KYC-Auszahlungsfristen) stehen folgende öffentlich archivierte Datenpakete unter `CC BY 4.0` bzw. Open Access bereit:

1. **Figshare DOI #4 (DACH-Regulierung 2027, 20 Szenarien DE/AT/CH):**
   [DACH-Regulierung 2027: Vergleichende Modellierung zu BGS (Schweiz), GSpG (Österreich) und GlüStV 2021 (Deutschland) (DOI 10.6084/m9.figshare.35509534.v1)](https://doi.org/10.6084/m9.figshare.35509534.v1)
2. **Figshare DOI #3 (Zweitlotterien & Verjährungsmodellierung 2026):**
   [Zivilrechtliche Rückabwicklung, Zweitlotterien (§ 4 Abs. 4 GlüStV) und Verjährungsmodellierung (§§ 195, 199 BGB, § 1478 ABGB) nach EuGH C-440/23 (DOI 10.6084/m9.figshare.35449867.v1)](https://doi.org/10.6084/m9.figshare.35449867.v1)
3. **Figshare DOI #2 (DACH-Schutzfristen & Datenschutz 2026):**
   [Verwaltungsrechtliche Schutzfristen, Mindestsperrdauer und Aufhebungsverfahren im DACH-Raum (DOI 10.6084/m9.figshare.35348128.v1)](https://doi.org/10.6084/m9.figshare.35348128.v1)
4. **Figshare DOI #1 (Einsatzsteuer & RTP 2026):**
   [Empirische Modellierung der Einsatzsteuer (§ 40 RennwLottG) und RTP-Abweichung (DOI 10.6084/m9.figshare.35305861)](https://doi.org/10.6084/m9.figshare.35305861)
5. **Academia.edu Working Paper (GwG / KYC / BGB 2026):**
   [Working Paper 2026: Geldwäscheprävention (§§ 10, 15, 43–47 GwG), KYC-Auszahlungsfristen (§ 6b GlüStV) und Verzugsrechte (§§ 286, 288 BGB)](https://www.academia.edu/184299029/Working_Paper_2026_Geldw%C3%A4schepr%C3%A4vention_10_15_43_47_GwG_KYC_Auszahlungsfristen_6b_Gl%C3%BCStV_und_Verzugsrechte_286_288_BGB_im_europ%C3%A4ischen_Zahlungsverkehr)

---

## Begleitende Projekt- und Fachveröffentlichungen

- **Statische Projektseite (GitHub Pages):** [DACH-GlüStV-Daten 2026/2027: Open Data & Python CLI (GitHub Pages)](https://kindberggrice-code.github.io/dach-gluestv-daten-2026/)
- **Pressemeldung Jahreswechsel 2026/2027 (.de):** [Jahreswechsel 2026/2027 im Sportwetten- und Limitrecht: LUGAS-Monatsgrenze und Kundenrechte (fair-news.de)](https://www.fair-news.de/3841830/jahreswechsel-2026-2027-im-sportwetten-und-limitrecht-lugas-monatsgrenze-verifizierung-und-kundenrechte)
- **Presse- und Verfahrensmeldung OASIS (.de):** [OASIS-Spielersperre aufheben 2026: Fristen nach § 8b GlüStV und Antrag beim RP Darmstadt (fair-news.de)](https://www.fair-news.de/3840572/oasis-spielersperre-aufheben-2026-fristen-nach-%c2%a7-8b-gluestv-und-antrag-beim-rp-darmstadt)
- **Fachmitteilung Österreich & KYC 2027 (.de):** [Glücksspielrecht Österreich & Sportwetten-Verifizierung 2027 (PortalDerWirtschaft.de #421776)](https://www.portalderwirtschaft.de/politik-recht-gesellschaft/421776/glcksspielrecht-sterreich-sportwetten-verifizierung-2027-ogh-linie-kontoprfungen-und-art-15-dsgvo.html)
- **Fachmitteilung GwG & Kontosperrung (.de):** [Kontosperrung nach Auslandsüberweisung 2026: Source of Funds & § 675h BGB (business-presse.de)](https://www.business-presse.de/de/press/271795/Kontosperrung-nach-Auslands%C3%BCberweisung-2026-Source-of-Funds.-Source-of-Wealth-und-K%C3%BCndigungsfristen-nach-675h-BGB.html)
- **LUGAS- & Spielhallen-Dossier:** [LUGAS-Aktivitätsdatei, 1.000-€-Limit & terrestrische Sperrprüfung (§§ 6c, 6h, 8 GlüStV)](https://kindberggrice.bigcartel.com/product/lugas-aktivit%C3%A4tsdatei-1000-limit-2026-st%C3%B6rungen-6h-gl%C3%BCstv-merkur-sperre)
- **OASIS- & SCHUFA-Dossier:** [OASIS & SCHUFA 2026: Datenschutzrechtliche Trennung nach § 23 GlüStV und § 37a BDSG](https://kindberggrice.bigcartel.com/product/oasis-schufa-2026-datenschutz-23-gl%C3%BCstv-37a-bdsg-fristen-8b-gl%C3%BCstv)
- **Zentrales DACH-Verbraucherportal:** [Spielerrecht.org](https://spielerrecht.org/)

---

## Zitierhinweis (BibTeX)

```bibtex
@misc{lindner2026dachgluestv,
  author       = {Lindner, Markus},
  title        = {{DACH-GlüStV-Daten 2026: Schutzfristen, LUGAS-Limits und Aufsichtsregister}},
  year         = {2026},
  month        = dec,
  publisher    = {GitHub / Read the Docs},
  howpublished = {\url{https://dach-gluestv-daten-2026.readthedocs.io/de/latest/}},
  note         = {MIT License}
}
```
