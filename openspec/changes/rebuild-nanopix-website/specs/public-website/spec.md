# Spec Delta

## Purpose

Der öffentliche Webauftritt informiert über nanopix und ermöglicht eine verlässliche Kontaktaufnahme.

## ADDED Requirements

### Requirement: Inhalte und Erscheinungsbild
Die Website SHALL das bestehende dunkle Erscheinungsbild mit blauen Akzenten als gestalterischen Ausgangspunkt nutzen und geprüfte Informationen zu Unternehmen und Leistungen präsentieren.

#### Scenario: Startseite aufrufen
- **WHEN** eine Besucherin die Startseite öffnet
- **THEN** sieht sie eine responsive gestaltete Übersicht der freigegebenen Inhalte und Leistungen.

### Requirement: Namensnennung der Vorlage
Der Webauftritt SHALL HTML Codex im Footer als Urheber der abgeleiteten Vorlage nennen, auf CC BY 4.0 verlinken und auf die Bearbeitung hinweisen.

#### Scenario: Footer ansehen
- **WHEN** ein Besucher den Footer aufruft
- **THEN** sind Urhebernennung, Lizenzlink und Änderungshinweis erkennbar.

### Requirement: Lokale Assets und keine Drittanbieteranfragen
Die Website SHALL benötigte Fremdbibliotheken, CSS, Schriften und andere Assets lokal bereitstellen und beim Laden oder bei der Bedienung keine Anfragen an fremde Dienste auslösen. Der eigene Formulardienst auf einer eigenen Subdomain und die bewusste Navigation über externe Links sind zulässig.

#### Scenario: Seite laden
- **WHEN** eine Besucherin eine Seite aufruft
- **THEN** werden benötigte Assets ohne Anfragen an fremde CDNs, Schriftanbieter oder Tracking-Dienste geladen.

#### Scenario: Kontaktformular absenden
- **WHEN** ein Besucher das Kontaktformular absendet
- **THEN** erfolgt die Anfrage an den eigenen Formulardienst und nicht an einen fremden Dienst.

### Requirement: Angebote für Vereine
Die Website SHALL das WordPress-Fullservice-Hosting für Vereine einschließlich der freigegebenen Zusatzangebote darstellen.

#### Scenario: Vereinsangebote ansehen
- **WHEN** ein Besucher die Leistungen für Vereine aufruft
- **THEN** findet er Informationen zum WordPress-Hosting und den freigegebenen Optionen für Datei- und SMTP-Hosting.

### Requirement: Funktionierende Navigation
Die Website SHALL nur Navigation und Aktionen mit gültigen Zielen anzeigen und eine nutzbare Kontaktmöglichkeit anbieten.

#### Scenario: Kontakt aufnehmen
- **WHEN** ein Besucher die Kontaktmöglichkeit auswählt
- **THEN** gelangt er zu einem tatsächlich nutzbaren Kontaktweg.

### Requirement: Kontaktformular für den Go-live
Der produktive Webauftritt SHALL ein funktionsfähiges Kontaktformular mit dem dafür vorgesehenen Engobe-Plugin und dem eigenen Empfangsdienst bereitstellen.

#### Scenario: Freigabe zur produktiven Umstellung
- **WHEN** die Website für die produktive Umstellung geprüft wird
- **THEN** sind Formular, Dienst und deren gemeinsame Nachrichtenübermittlung erfolgreich getestet und freigegeben.

### Requirement: Rechtliche Informationen
Die Website SHALL ein Impressum und eine Datenschutzerklärung mit freigegebenen Angaben leicht erreichbar bereitstellen.

#### Scenario: Rechtliche Informationen öffnen
- **WHEN** eine Besucherin den jeweiligen Link auswählt
- **THEN** wird die entsprechende rechtliche Information angezeigt.

### Requirement: Barrierearme Bedienung
Die Website SHALL auf kleinen und großen Bildschirmen lesbar und mit Tastatur bedienbar sein.

#### Scenario: Navigation per Tastatur
- **WHEN** ein Besucher die Website nur mit der Tastatur bedient
- **THEN** sind interaktive Elemente erreichbar und der Fokus ist sichtbar.
