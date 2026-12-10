# Spec Delta

## Purpose

Der Webauftritt wird reproduzierbar als statische Website gebaut, zur Entwicklung auf GitHub Pages veröffentlicht und für den Go-live über einen separaten Deployment-Pfad bereitgestellt.

## ADDED Requirements

### Requirement: Reproduzierbarer Build
Der Build SHALL mit der im Repository festgelegten Toolversion statische Dateien erzeugen.

#### Scenario: Build aus einem frischen Checkout
- **WHEN** das lokale Tool wiederhergestellt und der Produktionsbuild ausgeführt wird
- **THEN** enthält das Ausgabeverzeichnis eine auslieferbare Startseite und die benötigten Assets.

### Requirement: GitHub-Pages-Veröffentlichung
Der Veröffentlichungsworkflow SHALL den Produktionsbuild zur Entwicklung als GitHub-Pages-Artefakt bereitstellen und veröffentlichen. Auf GitHub Pages SHALL keine eigene Domain hinterlegt werden.

#### Scenario: Veröffentlichung ausführen
- **WHEN** der Workflow auf dem vorgesehenen Branch oder manuell gestartet wird und erfolgreich durchläuft
- **THEN** wird das erzeugte Artefakt auf GitHub Pages bereitgestellt.

#### Scenario: Öffentliche Entwicklungsvorschau
- **WHEN** der Workflow die Vorschau für die Abstimmung veröffentlicht
- **THEN** baut er das Projekt unter `preview/` mit der konfigurierten Basis-URL und veröffentlicht dessen Ausgabeverzeichnis; die Seiten kennzeichnen unfertige Inhalte und sind nicht als produktiver Webauftritt auszugeben.

#### Scenario: Unterstützte Action-Laufzeit
- **WHEN** der Pages-Workflow ausgeführt wird
- **THEN** verwenden seine JavaScript-Actions einschließlich indirekt eingebundener Actions Node.js 24; das bisherige Artefaktverhalten bleibt erhalten.

### Requirement: Separates produktives Deployment
Für den Go-live SHALL ein von GitHub Pages getrennter produktiver Deployment-Pfad eingerichtet und überprüft werden.

#### Scenario: Produktive Umstellung vorbereiten
- **WHEN** die Website für den Go-live vorbereitet wird
- **THEN** sind das produktive Hosting und der Deployment-Pfad festgelegt und die Bereitstellung dort erfolgreich geprüft.

### Requirement: Konfigurierbare Basis-URL
Der Produktionsbuild SHALL die konfigurierte öffentliche Basis-URL einschließlich eines möglichen Unterpfads berücksichtigen.

#### Scenario: Betrieb unter einem Unterpfad
- **WHEN** die öffentliche Basis-URL einen Unterpfad enthält
- **THEN** verweisen lokale Asset-URLs der generierten Seite auf diesen Unterpfad.
