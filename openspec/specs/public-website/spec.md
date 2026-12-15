# public-website Specification

## Purpose

TBD - created by archiving change integrate-contact-form. Update Purpose after archive.

## Requirements

### Requirement: Kontaktformular auf der Kontaktseite
Die Kontaktseite SHALL das Formular aus `Engobe.Plugin.ContactForm` mit der öffentlichen Formular-ID `form-npx-site` und dem eigenen Formulardienst `https://formmail.nanopix.de` bereitstellen. Plugin-Skript, ALTCHA-Widget und dessen Lizenz SHALL lokal mit der Website ausgeliefert werden; das Formular SHALL keine Anfragen an fremde Dienste auslösen. Das Formular SHALL nur dort geladen werden, wo es eingebunden ist.

#### Scenario: Nachricht erfolgreich senden
- **WHEN** ein Besucher auf einer freigegebenen Origin E-Mail-Adresse und Nachricht ausfüllt, die Challenge löst und absendet
- **THEN** übermittelt die Website die Anfrage an `https://formmail.nanopix.de`, die Nachricht erreicht `hallo@nanopix.de` und die Bestätigung beschreibt nur die Annahme, nicht die endgültige Zustellung.

#### Scenario: Fehlerhafte Eingabe oder Dienstfehler
- **WHEN** die Eingabe abgelehnt wird, ein Limit greift oder der Dienst nicht erreichbar ist
- **THEN** zeigt das Formular einen verständlichen Fehler ohne Erfolgsmeldung, behält die Eingaben und wiederholt nicht automatisch.

#### Scenario: Keine fremden Ressourcen
- **WHEN** die Kontaktseite geladen und das Formular bedient wird
- **THEN** werden Skripte, Widget und Styles ausschließlich von der Website geladen und Anfragen nur an die Website selbst und den eigenen Formulardienst gestellt.

### Requirement: Alternativer Kontaktweg
Die Kontaktseite SHALL den direkten E-Mail-Kontakt neben dem Formular beibehalten.

#### Scenario: Formular nicht nutzbar
- **WHEN** JavaScript deaktiviert ist oder das Formular nicht initialisiert werden kann
- **THEN** bleibt das Formular deaktiviert und der Besucher findet den direkten E-Mail-Kontakt.

### Requirement: Datenschutzhinweis zum Kontaktformular
Die Website SHALL am Formular kurz auf die Verarbeitung der eingegebenen Daten hinweisen und auf die Datenschutzerklärung verlinken. Die Datenschutzerklärung SHALL die tatsächliche Verarbeitung über den eigenen Formulardienst beschreiben und bis zur Freigabe über #4 als ungeprüfter Entwurf gekennzeichnet bleiben.

#### Scenario: Hinweis vor dem Absenden
- **WHEN** ein Besucher das Kontaktformular ausfüllt
- **THEN** findet er vor dem Absenden einen Hinweis zur Datenverarbeitung mit Link zur Datenschutzerklärung.
