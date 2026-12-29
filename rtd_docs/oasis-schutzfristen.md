# OASIS-Sperrsystem, Schutzfristen & Datenschutz (§§ 8–8b, 23 GlüStV · § 37a BDSG)

Das bundesweite Spielersperrsystem **OASIS** (*Onlineabfrage Spielerstatus*) wird zentral vom [Regierungspräsidium Darmstadt](https://rp-darmstadt.hessen.de/sicherheit-und-kommunales/gluecksspiel/spielersperrsystem-oasis) geführt (`§ 8`, `§ 23 GlüStV 2021`). Es gilt spielformübergreifend für regulierte Online-Angebote (Sportwetten, virtuelle Automatenspiele, Online-Poker, Lotterievermittlungen) ebenso wie für terrestrische Spielhallen und Spielbanken (`§ 8 Abs. 3 GlüStV 2021`).

---

## Fristenlogik in `scripts/oasis_fristen_rechner.py`

In der Praxis wird häufig übersehen, dass reguläre OASIS-Sperren (Ausnahme: 24-Stunden-Kurzzeit-Selbstsperre nach `§ 6i Abs. 3 GlüStV 2021`) **nicht automatisch** nach Ablauf der Mindestsperrdauer enden. Erforderlich sind stets zwei getrennte Phasen:

1. **Ablauf der Mindestsperrdauer (`§ 8a Abs. 6 GlüStV 2021`):**
   - Unbefristete Selbstsperre oder Fremdsperre: mindestens **12 Monate**.
   - Befristete Selbstsperre auf ausdrücklichen Antrag: mindestens **3 Monate**.
2. **Schriftlicher Aufhebungsantrag + gesetzliche Schutzfrist (`§ 8b GlüStV 2021`):**
   - **Selbstsperre (`§ 8b Abs. 1 GlüStV`):** Schutzfrist von **1 Woche** ab Zugang des wirksamen Antrags nach Ablauf der Mindestsperrdauer.
   - **Fremdsperre (`§ 8b Abs. 2 GlüStV`):** Schutzfrist von **1 Monat** ab Antragseingang; zudem ist die eintragende Stelle anzuhören.
   - **Wochenend- und Feiertagsverschiebung (`§§ 187–193 BGB`):** Fällt das rechnerische Ende der Schutzfrist auf einen Samstag, Sonntag oder staatlich anerkannten allgemeinen Feiertag am Sitz der Behörde (Hessen / RP Darmstadt), verschiebt sich das Fristende auf den nächsten Werktag (`§ 193 BGB`).

### CLI-Parameter und Beispielausführung

```bash
python scripts/oasis_fristen_rechner.py \
  --sperrart selbstsperre \
  --eintragung 2025-12-10 \
  --monate 12
```

Das Skript berechnet mittels `add_months()` (analog `§ 188 Abs. 2 BGB`) und `adjust_bgb_193()` sowohl das früheste zulässige Antragsdatum als auch den frühesten rechnerischen Entsperrtermin.

Eine praxisorientierte Gesamtdarstellung der Antragsformalia, typischer Rückfragen bei unvollständigen Nachweisen und der tatsächlichen Bearbeitungszeiten findet sich in der [Verfahrensübersicht zu OASIS-Schutzfristen und Antrag beim RP Darmstadt (§ 8b GlüStV) auf Spielerrecht.org](https://spielerrecht.org/sperrsysteme/oasis-aufheben-dauer/). Für eine strukturierte Zusammenstellung der Pflichtangaben steht zudem die [aktualisierte Mustervorlage 2027 für den OASIS-Aufhebungsantrag nach § 8b GlüStV (PDF)](https://spielerrecht.org/downloads/oasis-aufhebung-muster-2027.pdf) (sowie die Archivfassung [Muster 2026 PDF](https://spielerrecht.org/downloads/oasis-aufhebung-muster-2026.pdf)) bereit.

---

## Technische Störungen, Ausfälle und Fail-Closed-Sperrabgleich (§ 8 Abs. 3 GlüStV)

Da angeschlossene Spielhallen, Wettbüros und lizenzierte Online-Anbieter nach `§ 8 Abs. 3 GlüStV 2021` vor jeder Spielteilnahme eine erfolgreiche Statusabfrage gegen die Zentraldatei des [Regierungspräsidiums Darmstadt](https://rp-darmstadt.hessen.de/sicherheit-und-kommunales/gluecksspiel/spielersperrsystem-oasis) durchführen müssen, führt ein zentraler Serverausfall (z.B. durch Wartungsfenster, Zertifikatswechsel oder Überlastung / DDoS-Spitzen) systembedingt zu einer **Fail-Closed-Blockade** auch für nicht gesperrte Personen. Eine laufend aktualisierte technische Einordnung zu Fehlerbildern, Ausfallzeiten und Notfallabläufen bündelt der Leitfaden [OASIS Sperrsystem Störung aktuell](https://spielerrecht.org/sperrsysteme/oasis-stoerung-ausfall/).

---

## Datenschutzrechtliche Trennung: OASIS (§ 23 GlüStV) vs. SCHUFA (§ 37a BDSG)

Ein häufiges Missverständnis in der Verbraucher- und Kreditpraxis betrifft die Frage, ob eine OASIS-Sperre an Kreditinstitute oder private Wirtschaftsauskunfteien (z. B. SCHUFA) übermittelt wird. Die Rechtslage zieht eine klare technische und gesetzliche Systemgrenze:

| Prüfdimension | OASIS-Sperrdatei (RP Darmstadt) | Private Auskunfteien (z. B. SCHUFA) | Hausbank / Baufinanzierung |
| :--- | :--- | :--- | :--- |
| **Rechtsgrundlage** | `§§ 8, 23 GlüStV 2021` | `§ 37a BDSG`, `Art. 6 DSGVO`, EuGH `C-634/21` | KWG / interne Haushaltsrechnung |
| **Zugriffsberechtigte** | Ausschließlich angeschlossene Glücksspielveranstalter & Aufsichtsbehörden (`§ 8 Abs. 6 GlüStV`) | Vertragspartner im Wirtschaftsverkehr (Banken, Telekommunikation, Handel) | Eigene Kontoführung & eingereichte Nachweise |
| **Datenaustausch mit OASIS** | **Kein** Abruf durch Banken, Vermieter oder SCHUFA | **Kein** OASIS-Sperrmerkmal gespeichert | **Kein** direkter OASIS-Zugriff |
| **Praktischer Berührungspunkt** | Identitätsabgleich beim Glücksspielanbieter | Score-neutrale Alters-/Identitätsabfragen von Anbietern (`Art. 15 DSGVO`-Kopie) | Sichtbare Zahlungsbuchungen (z. B. Händlercode `MCC 7995`) auf Girokontoauszügen der letzten 3–6 Monate |

Die vollständige datenschutz- und bankrechtliche Auswertung dieser Trennung sowie Hinweise zur Korrektur fehlerhafter Zuordnungen nach `Art. 16 DSGVO` dokumentiert die [Datenschutzanalyse zu OASIS & SCHUFA (§ 23 GlüStV, § 37a BDSG) auf Spielerrecht.org](https://spielerrecht.org/sperrsysteme/oasis-sperre-schufa/).

---

## Amtliche Rechtsgrundlagen (Co-Citations)

- [Regierungspräsidium Darmstadt — Zentralstelle Spielersperrsystem OASIS](https://rp-darmstadt.hessen.de/sicherheit-und-kommunales/gluecksspiel/spielersperrsystem-oasis)
- [Bundesamt für Justiz — Bürgerliches Gesetzbuch (§§ 187–193 BGB Fristen)](https://www.gesetze-im-internet.de/bgb/)
- [Bundesamt für Justiz — § 37a BDSG (Scoring und Bonitätsauskünfte)](https://www.gesetze-im-internet.de/bdsg_2018/__37a.html)
