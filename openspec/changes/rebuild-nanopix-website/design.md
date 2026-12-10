# Design

## Context

Das Repository enthält ein Engobe-Grundgerüst; die bestehende Produktionsseite wird damit noch nicht ersetzt. Motivation und Umfang stehen im Proposal.

## Goals / Non-Goals

**Goals:** Inhalte und Präsentation getrennt halten und einen reproduzierbaren statischen Build ermöglichen.

**Non-Goals:** DNS ändern, ungeprüfte Inhalte veröffentlichen oder einen Server für ein Kontaktformular betreiben.

## Decisions

- Engobe wird als lokales .NET-Tool versioniert. So verwenden Entwicklung und CI dieselbe Version; eine globale Installation wäre weniger reproduzierbar.
- GitHub Actions baut und veröffentlicht das Pages-Artefakt. Gegenüber eingecheckten Build-Dateien bleibt das Repository auf Quelldateien beschränkt.
- Das Theme wird anhand der bestehenden Gestaltung umgesetzt. Die Wiederverwendung des identifizierten HairCut-Templates bleibt von der Prüfung seiner konkreten Version, Lizenz und Medienrechte abhängig.
- Die Basis-URL ist für Builds konfigurierbar; die Domainumstellung erfolgt separat nach Freigabe.

## Risks / Trade-offs

- Unvollständige Geschäfts- oder Rechtstexte → vor Veröffentlichung fachlich beziehungsweise rechtlich freigeben lassen.
- Drittanbieter-Assets und Template-Rechte → Herkunft und Lizenz jedes übernommenen Bestandteils prüfen und erforderliche Attribution erhalten.
- Statisches Hosting bietet keinen Formular-Backenddienst → nur einen tatsächlich funktionierenden, freigegebenen Kontaktweg anbieten.

## Migration Plan

Zuerst die neue Website unter der Pages-Adresse prüfen, anschließend Inhalte und Rechte freigeben und erst dann eine eventuell gewünschte Domainumstellung separat durchführen. Bei Problemen die letzte funktionierende Version erneut bereitstellen; eine DNS-Änderung kann separat zurückgenommen werden.
