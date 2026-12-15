# Design

## Context

- Website: Engobe 2.0.0 (lokales Tool), Vorschau unter `preview/`, Veröffentlichung über GitHub Pages (`https://nanopix.github.io/`). Das Seitenlayout `page.html` rendert bereits `{{ slot 'body_end' }}`; dort lädt das Plugin sein Skript.
- Dienst: `https://formmail.nanopix.de`, Vertrag `GET /v1/altcha/challenge` und `POST /v1/forms/{formId}/submissions` mit `email`, `message` (Pflicht), `name`, `subject` (optional), Grenzen 100/254/150/5000 Zeichen, 16 KiB Body, `challengeToken`. `202` bedeutet Annahme durch mailcow, nicht Zustellung. Empfänger, Absender und Origins stehen ausschließlich in der geschützten Dienstkonfiguration.
- Plugin: `Engobe.Plugin.ContactForm` 1.0.0, Shortcode `{% contact_form "<formId>" ["<endpoint>"] %}`, lokal gebündeltes ALTCHA-Widget (MIT), keine automatische Wiederholung, Dublettenwarnung bei unklarem Ausgang, beachtet `Retry-After`.

## Goals / Non-Goals

**Goals:** Formular auf der Kontaktseite einbinden, lokal ausliefern, barrierearm gestalten, Datenschutzhinweis entwerfen, echten Versand und Fehlerfälle prüfen.

**Non-Goals:** Änderungen an Plugin oder Dienst, eigene Formular-HTML-Variante, CSP-Einführung, produktive Domain-Umstellung.

## Decisions

- **Standard-Shortcode statt eigenem HTML:** Felder, Grenzen und Pflichtelemente entsprechen bereits dem Dienstvertrag und dem bisherigen Formular (Name, E-Mail, Betreff, Nachricht). Gestaltung erfolgt ausschließlich per CSS.
- **Standardendpunkt:** Der Shortcode erhält nur die Formular-ID `form-npx-site`; der Plugin-Standard `https://formmail.nanopix.de` ist der eigene Dienst auf eigener Subdomain und mit der Regel zu Fremddiensten vereinbar.
- **Plugin nur auf der Kontaktseite laden:** Die Kontaktseite erhält eine eigene Engobe-Collection mit derselben Permalink-Regel und demselben Layout wie die übrigen Seiten. So wird das 268-KB-Plugin-Bundle nicht auf Impressum, Datenschutz oder „Über uns“ geladen. email-protect wird auch für diese Collection aktiviert.
- **E-Mail-Fallback bleibt:** Ohne JavaScript, bei nicht ladbaren Assets oder Dienststörung bleibt `hallo@nanopix.de` über email-protect erreichbar.
- **Prüfung gegen die öffentliche Vorschau:** Da `localhost` keine freigegebene Origin ist, erfolgt der echte Versand von `https://nanopix.github.io/kontakt/`. Lokal werden Darstellung, Tastaturbedienung und Fehlerpfade (CORS-Ablehnung, Dienst nicht erreichbar) geprüft. Eine zusätzliche Entwicklungs-Origin im Dienst wird nicht verlangt.
- **Datenschutz als Entwurf:** Der Abschnitt zur Formularverarbeitung beschreibt den tatsächlichen Datenfluss (Browser → `formmail.nanopix.de` → mailcow → `hallo@nanopix.de`; Proof-of-Work ohne Drittanbieter; keine dauerhafte Speicherung von Nachrichteninhalten im Dienst; technische Logs ohne Inhalte und ohne rohe IP-Adressen). Konkrete Aufbewahrungsfristen für Diagnosedaten und mailcow sowie die Rechtsgrundlage bleiben bis zur Freigabe über #4 offen; die im Service-Change geplante 30-Tage-Retention ist noch nicht nachgewiesen.

## Risks / Trade-offs

- Öffentliche Vorschau mit echtem Formular → Spam an `hallo@nanopix.de` möglich. Mitigation: Proof-of-Work, Quoten und Notabschaltung (`Enabled: false`) des Dienstes; Uptime-Kuma-Alarm ist eingerichtet.
- Die 30-Tage-Retention ist im Dienst noch nicht abschließend nachgewiesen (`harden-form-service-post-pilot` 3.2) → Datenschutztext vor Freigabe mit dem tatsächlichen Stand abgleichen.
- Apex-Domain `nanopix.de` nicht als Origin freigegeben → im Go-live-Plan (`rebuild-nanopix-website` 4.4) als Voraussetzung festhalten.
- Wiederholte Tests können IP-Limits (`429`) auslösen → Testfälle bündeln und `Retry-After` abwarten.
