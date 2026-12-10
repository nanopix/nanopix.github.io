# Tasks

## 1. Grundlage

- [x] 1.1 Engobe lokal versionieren und Wiederherstellung sowie Produktionsbuild ausführen.
- [x] 1.2 GitHub-Pages-Workflow und Platzhalterseite anlegen; den Produktionsbuild lokal prüfen.
- [x] 1.3 Pages-Konfiguration nach Repository-Freigabe aktivieren und erfolgreichen Workflow prüfen.

## 2. Bestandsaufnahme und Freigabe

- [x] 2.1 Bestehende Seiten, URLs und Inhalte inventarisieren; fehlende Inhalte und mögliche Weiterleitungen dokumentieren.
- [x] 2.2 HairCut-Version und Lizenzbedingungen einschließlich Medien und Attribution prüfen; Ergebnis dokumentieren.
- [ ] 2.3 Leistungen, Preise, Kontaktweg und Rechtstexte auf Basis des Bestands abstimmen; Freigaben in #1, #2, #3 und #4 dokumentieren.
- [ ] 2.4 Formularvertrag, Sicherheitskonzept und benötigten Plugin- und Dienstumfang mit den beiden separaten Projekten abstimmen; Abhängigkeiten und Entscheidungen dokumentieren.
- [x] 2.5 Übernahme des HairCut-Templates oder eigenständige Umsetzung entscheiden; Entscheidung und gewünschte Namensnennung dokumentieren.
- [ ] 2.6 Bedingungen für die GitHub-Entwicklungsvorschau und tatsächlich übernommene Fremdkomponenten klären; erforderliche Lizenz- und Urheberhinweise dokumentieren. HairCut-Verwendung vom Auftraggeber freigegeben; Prüfung der Vorschau und endgültige Komponentenauswahl sind noch offen.

## 3. Website umsetzen

- [ ] 3.1 Freigegebenes Design und responsive Navigation als Engobe-Theme umsetzen; Desktop, Mobilansicht und Tastaturbedienung prüfen. Eine getrennte lokale Vorschau mit responsiver Navigation ist erstellt und im Browser geprüft, einschließlich vergrößerter Schrift; finale Gestaltung und Integration stehen aus.
  - [x] Startseite und gemeinsame Navigation visuell überarbeiten; dunkle Grundgestaltung, lokale Ressourcen und erkennbare Vorschauhinweise beibehalten.
  - [x] Überarbeitetes Layout auf unterschiedlichen Bildschirmgrößen, mit vergrößerter Schrift und per Tastatur prüfen.
  - [x] Überarbeitete Gestaltungsrichtung mit dem Auftraggeber abstimmen; finale Gestaltung einschließlich Bildern bleibt offen.
- [ ] 3.2 Freigegebene Inhalte, Kontaktweg und Rechtsseiten integrieren; sämtliche internen Links und Aktionen prüfen. Kontakt, Impressum und Datenschutz sind in der lokalen Vorschau als ungeprüfte Platzhalter angelegt; Inhalte und Formular stehen noch aus.
- [x] 3.3 Entfällt auf Entscheidung des Auftraggebers: Alte Deeplinks müssen nicht erhalten und dafür keine Weiterleitungen eingerichtet werden.
- [ ] 3.4 Für die im Bildinventar erfassten und im finalen Layout benötigten Foto-Bildplätze eigene oder generierte Motive erstellen bzw. freigegebene Alternativen auswählen; Rechte, Bildausschnitte und Alternativtexte prüfen sowie ein Favicon aus dem eigenen Logo bereitstellen. Die Vorschau verwendet das eigene Logo als SVG-Favicon; finale Bildauswahl und Freigabe stehen aus.
  - [ ] Titelbild Hosting: Stilisierte Serverlandschaft in dunklem Blau als lokalen SVG-Entwurf erstellt; vorläufig bestätigt, abschließende Bildauswahl offen.
  - [ ] Titelbild Administration: SVG-Entwurf zu Verwaltung und Vernetzung vorläufig bestätigt; Einbindung und abschließende Bildauswahl offen.
  - [ ] Unternehmensbereich: SVG-Entwurf zu Beratung und Zusammenarbeit vorläufig bestätigt; Einbindung und abschließende Bildauswahl offen.
  - [ ] Preisbereich: SVG-Entwurf zu modularen Hosting-Paketen vorläufig bestätigt; Einbindung und abschließende Bildauswahl offen.
  - [ ] Vereinsangebot: SVG-Entwurf vorläufig bestätigt, responsiv in die Vorschau eingebunden und geprüft; abschließende Bildauswahl offen.
- [ ] 3.5 Benötigte Fremd-Assets mit Lizenzhinweisen lokal bereitstellen; im Browser bei Seitenaufruf und Bedienung einschließlich Formularversand prüfen, dass keine Anfragen an fremde Dienste erfolgen. Die lokale Vorschau benötigt keine Fremd-Assets; Seitenaufruf und Navigation wurden geprüft, Formular und finale Website stehen noch aus.

## 4. Integration und Veröffentlichung

- [ ] 4.1 Produktionsbuild und Assets unter Root- und Unterpfad-Basis-URL prüfen. Die lokale Vorschau wird automatisiert unter beiden Basis-URLs geprüft; der endgültige Produktionsbuild bleibt vor Go-live zu prüfen.
- [ ] 4.2 Engobe-Plugin und SMTP-Smarthosting-Dienst integrieren; Formularübermittlung und Fehlerfälle auf der Website Ende zu Ende prüfen.
- [ ] 4.3 Website zur Entwicklung auf GitHub Pages ohne eigene Domain prüfen. Die aktuelle Vorschau ist veröffentlicht und erreichbar; die Prüfung des endgültigen Entwicklungsstands steht noch aus.
  - [x] Workflow auf den Build unter `preview/` umstellen und die öffentliche Entwicklungsvorschau nach Deployment aufrufen und prüfen.
- [ ] 4.4 Produktives Hosting festlegen, separaten Deployment-Pfad vor dem Go-live einrichten und prüfen; produktive Umstellung erst nach erfolgreicher Formularintegration und gesonderter Freigabe durchführen.
