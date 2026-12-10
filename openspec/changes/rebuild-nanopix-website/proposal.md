# Proposal

## Why

Die bestehende Website unter https://www.nanopix.de/ enthält Platzhaltertexte, unvollständige Verweise und ein inaktives Kontaktformular. Sie soll als wartbare statische Website auf GitHub Pages erneuert werden, ohne ihren grundsätzlichen visuellen Charakter zu verlieren.

## What Changes

- Die bestehende Struktur, die dunkle Gestaltung und die blauen Akzente als Ausgangspunkt für eine responsive, barrierearme Modernisierung übernehmen.
- Inhalte, Leistungen, Preise und Kontaktmöglichkeiten prüfen und nach Freigabe vervollständigen; keine ungeprüften Geschäftsangaben veröffentlichen.
- Impressum und Datenschutz mit geprüften Angaben bereitstellen und alle Navigationselemente funktionsfähig machen.
- Die Website mit Engobe aus versionierten Inhalten und Templates generieren und über GitHub Actions auf GitHub Pages bereitstellen.
- Das Originaltemplate und alle verwendeten Medien einschließlich Quellen, Lizenzen und erforderlicher Namensnennung vor einer Übernahme prüfen.

## Capabilities

### New Capabilities

- `public-website`: Inhalte, Gestaltung, Navigation und Kontaktmöglichkeiten des öffentlichen Webauftritts.
- `static-publishing`: Reproduzierbarer Build und Veröffentlichung auf GitHub Pages.

### Modified Capabilities

Keine.

## Impact

- Engobe als lokal versioniertes .NET-Tool; Inhalte und Theme im Repository.
- GitHub Actions und GitHub Pages als Build- und Hostingplattform. Eine Umstellung von DNS oder Domain erfolgt gesondert nach Freigabe.
- Die bestehende Unterseite `/about.html` nennt „HairCut – Hair Salon HTML Template“; Anbieter ist [HTML Codex](https://htmlcodex.com/hair-salon-html-template/). Die [Lizenzangaben](https://htmlcodex.com/license/) nennen CC BY 4.0 mit Namensnennung; Rechte einzelner Bilder und etwaige weitere Lizenzbedingungen sind gesondert zu prüfen. Eine neuere Version ist nicht belegt.
- Preise, Kontaktdaten, Rechtstexte und der Umgang mit dem bisher inaktiven Formular benötigen fachliche bzw. rechtliche Klärung vor der Veröffentlichung.
