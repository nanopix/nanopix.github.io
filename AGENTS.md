# Arbeitsweise

- Änderungen werden mit OpenSpec geplant. Dafür vor der Umsetzung einen Change unter `openspec/changes/` mit Proposal, Spezifikationen und Aufgaben anlegen und aktuell halten.
- Ein Pull Request gegen `main` darf erst erstellt werden, wenn der Change vollständig umgesetzt und geprüft ist, alle Aufgaben abgeschlossen sind und die Spezifikationen durch Archivierung des Changes nach `openspec/specs/` übernommen wurden.
- Commits folgen [Conventional Commits](https://www.conventionalcommits.org/) und enthalten keine KI-Kennzeichnungen oder entsprechenden Trailer.
- Für die Website benötigte Fremdbibliotheken, Stylesheets, Schriften und sonstige Assets werden unter Beachtung ihrer Lizenzen lokal im Projekt bereitgestellt; keine Einbindung über fremde CDNs oder Tracking-Dienste. Der eigene Formulardienst darf auf einer eigenen Subdomain liegen.
