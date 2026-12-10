# Spec Delta

## Purpose

Der Webauftritt wird reproduzierbar als statische Website gebaut und auf GitHub Pages veröffentlicht.

## ADDED Requirements

### Requirement: Reproduzierbarer Build
Der Build SHALL mit der im Repository festgelegten Toolversion statische Dateien erzeugen.

#### Scenario: Build aus einem frischen Checkout
- **WHEN** das lokale Tool wiederhergestellt und der Produktionsbuild ausgeführt wird
- **THEN** enthält das Ausgabeverzeichnis eine auslieferbare Startseite und die benötigten Assets.

### Requirement: GitHub-Pages-Veröffentlichung
Der Veröffentlichungsworkflow SHALL den Produktionsbuild als GitHub-Pages-Artefakt bereitstellen und veröffentlichen.

#### Scenario: Veröffentlichung ausführen
- **WHEN** der Workflow auf dem vorgesehenen Branch oder manuell gestartet wird und erfolgreich durchläuft
- **THEN** wird das erzeugte Artefakt auf GitHub Pages bereitgestellt.

### Requirement: Konfigurierbare Basis-URL
Der Produktionsbuild SHALL die konfigurierte öffentliche Basis-URL einschließlich eines möglichen Unterpfads berücksichtigen.

#### Scenario: Betrieb unter einem Unterpfad
- **WHEN** die öffentliche Basis-URL einen Unterpfad enthält
- **THEN** verweisen lokale Asset-URLs der generierten Seite auf diesen Unterpfad.
