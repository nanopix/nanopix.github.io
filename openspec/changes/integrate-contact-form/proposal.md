# Proposal

## Why

Das Kontaktformular ist eine ausdrückliche Go-live-Voraussetzung der neuen Website. Beide Abhängigkeiten sind inzwischen verfügbar: Der mandantenfähige Formulardienst läuft produktiv unter `https://formmail.nanopix.de` (Pilot-Scope, Formular `form-npx-site`), und das Plugin `Engobe.Plugin.ContactForm` 1.0.0 ist auf NuGet veröffentlicht. Offen ist nur noch die Einbindung in diese Website samt echtem Ende-zu-Ende-Versand, der zugleich die Go-live-Freigabe P.5 im Service-Projekt (`nanopix/SMTP-Smarthosting`, `add-multitenant-form-endpoint`) auslöst.

## What Changes

- `Engobe.Plugin.ContactForm` 1.0.0 per `engobe plugin add` lokal mit Lockdatei installieren und für die Seiten-Collection der Vorschau aktivieren; das ALTCHA-Widget wird mit Lizenz lokal ausgeliefert.
- Auf der Kontaktseite das Standardformular mit der öffentlichen Formular-ID `form-npx-site` und dem Standardendpunkt `https://formmail.nanopix.de` einbinden; den direkten E-Mail-Kontakt als Alternative (ohne JavaScript oder bei Dienststörung) beibehalten und den Platzhaltertext entfernen.
- Formular, Statusmeldungen, Dublettenwarnung und ALTCHA-Widget im dunklen Vorschau-Theme gestalten, ohne Pflichtelemente des Plugins zu verbergen.
- Einen kurzen Datenschutzhinweis am Formular und einen Abschnitt zur Formularverarbeitung als Entwurf für die Datenschutzerklärung bereitstellen; die rechtliche Freigabe bleibt bei #4.
- Den Build-Test um Formular-Markup, lokale Plugin-Assets und Lizenz sowie das Verbot fremder Hosts (außer dem eigenen Formulardienst) erweitern.
- Den echten Versand von `https://nanopix.github.io/kontakt/` an `hallo@nanopix.de` sowie die Fehlerfälle im Browser prüfen und das Ergebnis an das Service-Projekt zurückmelden.

## Capabilities

### Modified Capabilities

- `public-website`: Kontaktformular auf der Kontaktseite, Datenschutzhinweis und Fallback auf direkten E-Mail-Kontakt.

## Impact

- Betroffen: `preview/site.yaml`, `preview/.engobe/plugins.lock.json`, `preview/content/contact/kontakt.md`, `preview/content/pages/datenschutz.md`, Theme-CSS und `tests/test_preview_build.py`.
- Erlaubte Origins für `form-npx-site` sind laut Live-Prüfung vom 15.12.2026 `https://nanopix.github.io` und `https://www.nanopix.de`. Lokale Vorschauen (`localhost`) können daher nur Darstellung und Fehlerpfade, aber keinen echten Versand prüfen; die Apex-Domain `https://nanopix.de` ist nicht freigegeben und muss vor dem produktiven Umzug per Weiterleitung auf `www` oder als weitere Origin im Dienst gelöst werden.
- Die öffentliche Vorschau erhält ein funktionsfähiges Formular; eingehende Nachrichten landen bei `hallo@nanopix.de`. Abuse-Schutz, Limits und Notabschaltung liegen beim Dienst.
- Nicht im Umfang: Änderungen an Dienst oder Plugin, zweiter Mandant, breitere Abuse-/Lasttests (`harden-form-service-post-pilot`), produktives Hosting und DNS-Umstellung (`rebuild-nanopix-website` 4.4) sowie die rechtliche Freigabe der Datenschutzerklärung.
