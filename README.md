# nanopix Website

Dieses Repository enthält ein technisches Grundgerüst für den neuen Webauftritt. Es ersetzt die bestehende Website noch nicht; Umfang und offene Fragen stehen im [OpenSpec-Vorschlag](openspec/changes/rebuild-nanopix-website/proposal.md).

## Lokal entwickeln

Voraussetzung ist das .NET 10 SDK.

```sh
dotnet tool restore
dotnet tool run engobe build
dotnet tool run engobe serve
```

Die generierten Dateien liegen in `_site/`. Inhalte stehen unter `content/`, das Theme unter `themes/default/`.

Hinweis: Engobe 2.0.0 liefert beim lokalen `serve` derzeit ein fehlerhaftes Live-Reload-Skript aus. Die Seite ist erreichbar, muss nach Änderungen aber gegebenenfalls manuell neu geladen werden. Der Produktionsbuild enthält dieses Skript nicht.

## GitHub Pages

Der Workflow `.github/workflows/deploy.yml` baut und veröffentlicht bei Push auf `main` oder manuellem Start eine Entwicklungsvorschau. In den Repository-Einstellungen unter **Pages → Build and deployment** muss **GitHub Actions** gewählt sein. Standardmäßig wird für `https://nanopix.github.io/` gebaut; für eine andere veröffentlichte URL kann die Repository-Variable `SITE_URL` gesetzt werden. Auf GitHub Pages wird keine eigene Domain hinterlegt; dieses Grundgerüst ändert weder DNS noch die bestehende Website.

**Achtung:** GitHub Pages dient nur der Entwicklung. Das produktive Hosting und der separate Deployment-Pfad werden vor dem Go-live festgelegt, eingerichtet und geprüft. Die produktive Umstellung erfolgt erst nach erfolgreicher Formularintegration sowie inhaltlicher und rechtlicher Freigabe.
