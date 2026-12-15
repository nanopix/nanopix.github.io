# Tasks

## 1. Grundlage

- [x] 1.1 Engobe lokal versionieren und Wiederherstellung sowie Produktionsbuild ausführen.
- [x] 1.2 GitHub-Pages-Workflow und Platzhalterseite anlegen; den Produktionsbuild lokal prüfen.
- [x] 1.3 Pages-Konfiguration nach Repository-Freigabe aktivieren und erfolgreichen Workflow prüfen.

## 2. Bestandsaufnahme und Freigabe

- [x] 2.1 Bestehende Seiten, URLs und Inhalte inventarisieren; fehlende Inhalte und mögliche Weiterleitungen dokumentieren.
- [x] 2.2 HairCut-Version und Lizenzbedingungen einschließlich Medien und Attribution prüfen; Ergebnis dokumentieren.
- [ ] 2.3 Leistungen, Preise, Kontaktweg und Rechtstexte auf Basis des Bestands abstimmen; Freigaben in #1, #2, #3 und #4 dokumentieren.
- [x] 2.4 Formularvertrag, Sicherheitskonzept und benötigten Plugin- und Dienstumfang mit den beiden separaten Projekten abstimmen; Abhängigkeiten und Entscheidungen in `integrate-contact-form`, `add-multitenant-form-endpoint` und dem archivierten Plugin-Change dokumentieren.
- [x] 2.5 Übernahme des HairCut-Templates oder eigenständige Umsetzung entscheiden; Entscheidung und gewünschte Namensnennung dokumentieren.
- [ ] 2.6 Bedingungen für die GitHub-Entwicklungsvorschau und tatsächlich übernommene Fremdkomponenten klären; erforderliche Lizenz- und Urheberhinweise dokumentieren. HairCut-Verwendung vom Auftraggeber freigegeben; Prüfung der Vorschau und endgültige Komponentenauswahl sind noch offen.

## 3. Website umsetzen

- [ ] 3.1 Freigegebenes Design und responsive Navigation als Engobe-Theme umsetzen; Desktop, Mobilansicht und Tastaturbedienung prüfen. Eine getrennte lokale Vorschau mit responsiver Navigation ist erstellt und im Browser geprüft, einschließlich vergrößerter Schrift; finale Gestaltung und Integration stehen aus.
  - [x] Startseite und gemeinsame Navigation visuell überarbeiten; dunkle Grundgestaltung, lokale Ressourcen und erkennbare Vorschauhinweise beibehalten.
  - [x] Überarbeitetes Layout auf unterschiedlichen Bildschirmgrößen, mit vergrößerter Schrift und per Tastatur prüfen.
  - [x] Überarbeitete Gestaltungsrichtung mit dem Auftraggeber abstimmen; finale Gestaltung bleibt offen.
  - [x] Kundenzugänge zu Supportportal, Webmailer und Systemstatus auf allen Vorschauseiten verlinken und prüfen.
  - [x] Unternehmens-, Administrations-, Hosting- und Vereinsbereiche als einheitliches offenes Layout gestalten; Bereichslabels und responsive Darstellung prüfen.
  - [x] Footer mit Kontakt, Quicklinks und Kundenzugängen sowie gesonderter Lizenzleiste gestalten und responsiv prüfen.
  - [x] Bisherige Anschrift und dekorative Symbole für Anschrift und E-Mail im Footer ergänzen und responsiv sowie mit E-Mail-Fallback prüfen.
  - [x] Inhaltsbereiche in der einspaltigen Ansicht jeweils mit Text vor Bild darstellen; Desktop-Anordnung und Tastaturbedienung prüfen.
- [ ] 3.2 Freigegebene Inhalte, Kontaktweg und Rechtsseiten integrieren; sämtliche internen Links und Aktionen prüfen. Impressum und Datenschutz sind in der Vorschau als ungeprüfte Platzhalter angelegt; Formular und weitere Inhalte stehen noch aus.
  - [x] Vom Auftraggeber als gültig bestätigte Preise der bisherigen Website mit unveränderten Einheiten in die Vorschau integrieren und prüfen; weitere Konditionen bleiben offen.
  - [x] Bestätigten E-Mail-Kontakt aus #1 in der Vorschau bereitstellen; Verzicht auf Karte und geplanten Formularempfänger dokumentieren.
  - [x] E-Mail-Kontakt mit email-protect 2.0.0 auf Kontaktseite und im Footer verschleiern, ohne JavaScript lesbar halten und unter Root- und Unterpfad sowie im Browser prüfen.
- [x] 3.3 Entfällt auf Entscheidung des Auftraggebers: Alte Deeplinks müssen nicht erhalten und dafür keine Weiterleitungen eingerichtet werden.
- [ ] 3.4 Für die im Bildinventar erfassten und im finalen Layout benötigten Foto-Bildplätze eigene oder generierte Motive erstellen bzw. freigegebene Alternativen auswählen; Rechte, Bildausschnitte und Alternativtexte prüfen sowie ein Favicon aus dem eigenen Logo bereitstellen. Die Motive und das SVG-Favicon sind in der Vorschau eingebunden; ihre Verwendung im endgültigen Layout bleibt zu prüfen.
  - [x] Titelbild Hosting: SVG-Entwurf bestätigt und in der Vorschau eingebunden.
  - [x] Titelbild Administration: SVG-Entwurf bestätigt und im Administrationsbereich der Vorschau eingebunden.
  - [x] Unternehmensbereich: SVG-Entwurf bestätigt und in der Vorschau eingebunden.
  - [x] Preisbereich: SVG-Entwurf bestätigt und in der Vorschau eingebunden.
  - [x] Vereinsangebot: SVG-Entwurf bestätigt und in der Vorschau eingebunden.
- [x] 3.5 Benötigte Fremd-Assets mit Lizenzhinweisen lokal bereitstellen; im Browser bei Seitenaufruf und Bedienung einschließlich Formularversand prüfen, dass keine Anfragen an fremde Dienste erfolgen. Das Kontaktformular und ALTCHA-Widget werden samt Lizenz lokal ausgeliefert; Challenge und Submission sprechen nur `formmail.nanopix.de`, der Mailversand wurde live bestätigt.

## 4. Integration und Veröffentlichung

- [x] 4.1 Produktionsbuild und Assets unter Root- und Unterpfad-Basis-URL prüfen. Der Release-Build und die internen Links sind automatisiert unter beiden Basis-URLs geprüft.
- [x] 4.2 Engobe-Plugin und SMTP-Smarthosting-Dienst integrieren; Formularübermittlung und Fehlerfälle auf der Website Ende zu Ende prüfen. Am 15.12.2026 meldete der Live-Dienst `202 accepted_by_mailcow`; der Betreiber bestätigte den Maileingang. Ungültige E-Mail wurde mit `400 invalid_email` abgelehnt, Eingaben blieben erhalten.
  - [x] Den in #1 bestätigten Formularempfänger serverseitig konfigurieren und die Zustellung testen; Empfänger `hallo@nanopix.de`, Maileingang vom Betreiber bestätigt.
- [x] 4.3 Website zur Entwicklung auf GitHub Pages ohne eigene Domain prüfen. Die integrierte Vorschau ist unter `https://nanopix.github.io/kontakt/` veröffentlicht und erreichbar.
  - [x] Workflow auf den Build unter `preview/` umstellen und die öffentliche Entwicklungsvorschau nach Deployment aufrufen und prüfen.
  - [ ] Pages-Workflow auf Actions mit Node.js 24 aktualisieren, bisheriges Artefaktverhalten bewahren und die Veröffentlichung nach dem nächsten Push prüfen.
- [ ] 4.4 Produktives Hosting festlegen, separaten Deployment-Pfad vor dem Go-live einrichten und prüfen; produktive Umstellung erst nach erfolgreicher Formularintegration und gesonderter Freigabe durchführen. Vor einem Umzug auf `https://nanopix.de` muss diese Apex-Origin auf `www` weiterleiten oder im Form-Service freigegeben werden; aktuell sind `nanopix.github.io` und `www.nanopix.de` freigegeben.
