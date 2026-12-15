# Tasks

## 1. Plugin einbinden

- [x] 1.1 `Engobe.Plugin.ContactForm` 1.0.0 in `preview/` installieren; die lokalen Plugin-Dateien bleiben versioniert, da Engobe den Plugin-Inhalt nicht allein aus der Lockdatei wiederherstellt. Die Lockdatei enthält Paket-ID, Version und Content-Hash.
- [x] 1.2 Eine eigene Kontakt-Collection in `preview/site.yaml` aktivieren und `body_end` im Seitenlayout verwenden, damit das Plugin-Bundle nicht auf anderen Seiten geladen wird; email-protect auch für die Kontakt-Collection aktivieren.
- [x] 1.3 Den Kontaktseiten-Platzhalter ersetzen, `{% contact_form "form-npx-site" %}` einbinden und den E-Mail-Kontakt über email-protect als Alternative beibehalten.

## 2. Gestaltung und Datenschutz

- [x] 2.1 Formular, Fieldset/Legende, Statusmeldung, Dublettenwarnung, deaktivierten Zustand und ALTCHA-Widget im dunklen Theme gestalten; Fokus, Kontrast, vergrößerte Schrift und Mobilansicht prüfen; keine Pflichtelemente verbergen.
- [x] 2.2 Kurzen Datenschutzhinweis mit Link zur Datenschutzerklärung am Formular ergänzen.
- [x] 2.3 Abschnitt zur Formularverarbeitung als gekennzeichneten Entwurf in `datenschutz.md` ergänzen (Datenfelder, Zweck, Weg über `formmail.nanopix.de` und mailcow, Proof-of-Work ohne Drittanbieter, Logs ohne Inhalte/rohe IP, Aufbewahrung) und mit dem tatsächlichen Dienststand abgleichen; rechtliche Freigabe über #4 bleibt offen.

## 3. Automatisierte Prüfung

- [x] 3.1 `tests/test_preview_build.py` erweitert: Formular mit `form-npx-site`, Endpunkt und initial deaktiviertem Fieldset nur auf der Kontaktseite; Plugin-Skript nur dort und ALTCHA-Lizenz im Build vorhanden; alle Ressourcen lokal und E-Mail-Fallback weiterhin vorhanden. Unter Root- und Unterpfad-Basis-URL geprüft.

## 4. Ende-zu-Ende-Prüfung

- [x] 4.1 Lokal im Browser Darstellung, Tastaturfokus und Mobilbreite geprüft; der Challenge-Aufruf von localhost wird erwartungsgemäß per CORS abgelehnt, Eingaben bleiben erhalten und der E-Mail-Fallback bleibt erreichbar. Initial deaktiviertes Formular und noscript-Hinweis sind im Build-Test abgesichert.
- [ ] 4.2 Nach Deployment auf GitHub Pages von `https://nanopix.github.io/kontakt/` eine echte Nachricht senden; `202` und den Empfang bei `hallo@nanopix.de` (Reply-To = Besucheradresse) bestätigen.
- [ ] 4.3 Auf der Pages-Vorschau ungültige E-Mail-Adresse (`422`) und, soweit ohne Belastung möglich, Limit-Verhalten (`429`) prüfen; in den Browser-Netzwerkdaten sicherstellen, dass keine Anfragen an fremde Dienste erfolgen.
- [ ] 4.4 Ergebnis an `nanopix/SMTP-Smarthosting` (`add-multitenant-form-endpoint` P.5) zurückmelden; Befunde dort bzw. in `harden-form-service-post-pilot` eintragen.

## 5. Abschluss

- [ ] 5.1 In `rebuild-nanopix-website` die Aufgaben 2.4, 3.5 (Formularteil) und 4.2 aktualisieren und unter 4.4 festhalten, dass `https://nanopix.de` vor dem Umzug auf `www` weiterleiten oder als Origin freigegeben werden muss.
- [ ] 5.2 `openspec validate integrate-contact-form` ausführen, Change archivieren und erst danach den Pull Request gegen `main` erstellen.
