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

Der Workflow `.github/workflows/deploy.yml` baut und veröffentlicht bei Push auf `main` oder manuellem Start. In den Repository-Einstellungen unter **Pages → Build and deployment** muss **GitHub Actions** gewählt sein. Standardmäßig wird für `https://nanopix.github.io/` gebaut; für eine andere veröffentlichte URL kann die Repository-Variable `SITE_URL` gesetzt werden. Eine eigene Domain muss zusätzlich in GitHub Pages und im DNS eingerichtet werden; dieses Grundgerüst ändert weder DNS noch die bestehende Website.

**Achtung:** Sobald Pages aktiviert ist, veröffentlicht der Workflow zunächst nur die Platzhalterseite. Die Umstellung der produktiven Domain sollte erst nach inhaltlicher und rechtlicher Freigabe erfolgen.
