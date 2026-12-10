# Design

## Context

Das Repository enthält ein Engobe-Grundgerüst; die bestehende Produktionsseite wird damit noch nicht ersetzt. Motivation und Umfang stehen im Proposal.

## Goals / Non-Goals

**Goals:** Inhalte und Präsentation getrennt halten und einen reproduzierbaren statischen Build ermöglichen.

**Non-Goals:** DNS ändern, ungeprüfte Inhalte veröffentlichen oder ohne gesonderte Entscheidung einen Formular-Backenddienst betreiben.

## Decisions

- Engobe wird als lokales .NET-Tool versioniert. So verwenden Entwicklung und CI dieselbe Version; eine globale Installation wäre weniger reproduzierbar.
- GitHub Actions baut und veröffentlicht das Pages-Artefakt ausschließlich für Entwicklung und Vorschau. Auf GitHub Pages wird keine eigene Domain hinterlegt. Gegenüber eingecheckten Build-Dateien bleibt das Repository auf Quelldateien beschränkt.
- Das Theme wird vom HairCut-Template abgeleitet und für Engobe modernisiert. Der Footer behält die Namensnennung von HTML Codex bei und ergänzt einen Link auf CC BY 4.0 sowie einen Hinweis auf die vorgenommenen Änderungen.
- Benötigte Fremdbibliotheken, CSS, Schriften und weitere Assets werden einschließlich nötiger Lizenzhinweise lokal im Projekt bereitgestellt. Die Website bindet keine fremden CDNs, Tracking-Dienste oder sonstigen Drittanbieter-Ressourcen zur Laufzeit ein. Ein eigener Formulardienst auf eigener Subdomain ist zulässig; explizite Navigation über externe Links bleibt davon unberührt.
- Die Basis-URL ist für Builds konfigurierbar. Das produktive Hosting und sein Deployment-Pfad sind noch offen und werden vor dem Go-live eingerichtet und geprüft; die produktive Umstellung erfolgt separat nach Freigabe.
- Solange Inhalte und Rechtsseiten nicht vollständig freigegeben sind, entsteht das neue Theme als eigenständige Engobe-Vorschau unter `preview/`. Auf Wunsch des Auftraggebers veröffentlicht der Pages-Workflow diese Vorschau zur Abstimmung öffentlich. Sie kennzeichnet offene Inhalte und enthält weder ein nicht funktionsfähiges Formular noch ungeprüfte Kontaktdaten oder Rechtstexte. Impressum und Datenschutz erhalten klar gekennzeichnete Platzhalterseiten; ihre Vorschau-URLs sind keine Festlegung für die produktive URL-Migration. `noindex, nofollow` ist kein Zugriffsschutz; vertrauliche Informationen gehören nicht in die Vorschau.
- Laut Rückmeldung in #1 ist `hallo@nanopix.de` der direkte E-Mail-Kontakt und der vorgesehene Empfänger für Formulareingaben. Eine Karte wird nicht benötigt. Der direkte Kontakt wird in der Vorschau verlinkt; das spätere Formular ist serverseitig auf diesen Empfänger zu konfigurieren und vor Go-live zu testen.
- Für den E-Mail-Kontakt wird `Engobe.Plugin.EmailProtect` 2.0.0 samt Lockdatei und lokalem Skript versioniert. Der Kontaktseiten-Shortcode und das kompatible Footer-Markup nutzen dasselbe Plugin-Skript; Engobe verarbeitet Shortcodes nur in Markdown. Die Seiten-Collection bindet den Plugin-Slot ein; die Startseite lädt das Skript über `plugin_asset_url`, da ihr keine aktivierbare Collection zugeordnet ist. Ohne JavaScript wird die Adresse in lesbarer `[at]`-Schreibweise angezeigt und der nicht funktionierende Plugin-Link ausgeblendet. Base64 verschleiert die Adresse lediglich vor einfachen Scraper-Bots und ist weder Verschlüsselung noch ein Schutz vor JavaScript-fähigen Bots.
- Die Vorschau wird mit vergrößerter Schrift und Tastatur sowie in Release-Builds mit Root- und Unterpfad-Basis-URL geprüft. Automatisierte Prüfungen bauen eine temporäre Kopie und kontrollieren die tatsächlichen internen Seiten- und Asset-Ziele.
- Der gemeinsame Footer bietet unter „Für Kunden“ Links zu Supportportal, Webmailer und Systemstatus. Die Hauptnavigation verweist auf diesen Bereich der jeweiligen Seite; die Ziele werden nur bei bewusster Navigation aufgerufen.
- Der Footer gliedert sich in Kontakt, Quicklinks und Kundenzugänge; auf schmalen Bildschirmen stehen die Gruppen untereinander. Die separate Abschlussleiste enthält die Marke und den weiterhin sichtbaren Lizenz- und Änderungshinweis.
- Der Kontaktbereich übernimmt die Anschrift der bisherigen Website, Blumenstr. 8, 75228 Ispringen. Einfache lokal eingebettete Standort- und E-Mail-Symbole ergänzen den Text rein dekorativ; die E-Mail-Verschleierung und ihr Fallback bleiben erhalten.
- Für die visuelle Überarbeitung bleibt die dunkle, blau akzentuierte HairCut-Anmutung erkennbar. Ein großzügiger Titelbereich, klarere Typografie, eine ruhige Navigationsleiste und einheitlich gestaltete Leistungs- und Vereinsbereiche bilden ein zusammenhängendes Layout. Die Gestaltung benötigt keine externen Schrift- oder Bildquellen. Die Freigabe des Designs bleibt offen.
- Der Auftraggeber bevorzugt offene, einheitliche Inhaltsbereiche statt einer einzelnen Vereins-Box. Bilder und Texte wechseln sich ab; Bereichslabels sollen auch bei schmalen Breiten nicht unnötig innerhalb kurzer Wörter umbrechen.
- In der einspaltigen Ansicht folgt das Bild jeweils auf den zugehörigen Text. Auf breiten Bildschirmen bleiben die Motive abwechselnd links und rechts; die Textreihenfolge bleibt für Tastatur und assistive Technologien nachvollziehbar.
- Der Auftraggeber bestätigt die Preisliste der bisherigen Website als aktuell. Sie wird mit ihren vorhandenen Positionen und Abrechnungszeiträumen in der Vorschau gezeigt; Steuerangaben und zusätzliche Vereinspreise werden nicht erfunden. Die Abstimmung weiterer Bedingungen und die Gesamtfreigabe in #2 bleiben offen.
- Als erster Motivvorschlag entsteht eine eigens für die Vorschau gezeichnete, skalierbare SVG-Illustration einer stilisierten Serverlandschaft in dunklem Blau. Der große Server steht deutlich im Vordergrund und trägt das bestehende nanopix-Pixellogo. Die bestätigte Illustration ersetzt die dekorative Titelgrafik, zeigt keine reale Infrastruktur und wird lokal ausgeliefert. Da sie die begleitenden Texte nicht um zusätzliche Informationen ergänzt, erhält sie einen leeren Alternativtext.
- Als zweiter Motivvorschlag entsteht eine eigene SVG-Illustration zu Administration und Vernetzung im gleichen dunklen, isometrischen Stil. Ein abstraktes Steuerungselement und verbundene Knoten symbolisieren die Themen ohne Aussagen zu konkreten Produkten, Systemen oder Infrastruktur. Sie wird in einem eigenen Administrationsbereich der Vorschau verwendet.
- Als dritter Motivvorschlag entsteht eine quadratische SVG-Illustration zu Beratung und Zusammenarbeit im Stil der bisherigen Motive. Abstrakte Sprechblasen und gemeinsame Bausteine stellen den Austausch dar, ohne echte Personen oder Kunden abzubilden. Der mittlere Baustein erhält das eigene Pixel-Logo perspektivisch auf seiner Seitenfläche. Die Vorschau zeigt sie im Unternehmensbereich.
- Als vierter Motivvorschlag entsteht eine quadratische SVG-Illustration zu modularen Hosting-Paketen: unterschiedlich aufgebaute, isometrische Bausteinstapel im Stil der bisherigen Motive. Auf einzelnen Bausteinen stehen das nanopix-Logo und Symbole für WordPress, statische HTML-Websites, E-Mail und Seafile als Portfoliohinweise; ein Ordner symbolisiert Seafile. Die Vorschau nennt diese Themen auch im Text; konkrete Paketleistungen bleiben abzustimmen.
- Die drei zusätzlichen Bereiche verwenden die Motive dekorativ mit leerem Alternativtext, responsivem Layout und gekennzeichneten Platzhaltern für die noch abzustimmenden Inhalte. Die Motive sind vom Auftraggeber freigegeben; die endgültige Gestaltung bleibt offen.
- Als fünfter Motivvorschlag entsteht eine quadratische SVG-Illustration für das Vereinsangebot. Verbundene abstrakte Gruppen um einen gemeinsamen Mittelpunkt stehen für Gemeinschaft und digitale Zusammenarbeit; reale Personen oder Vereinslogos werden nicht dargestellt. Die freigegebene Illustration wird im bestehenden Vereinsbereich neben den Texten eingebunden und ergänzt diese rein dekorativ; deshalb erhält sie einen leeren Alternativtext. Der Bereich bleibt responsiv und die Kennzeichnung der offenen Inhalte erhalten.

## Risks / Trade-offs

- Unvollständige Geschäfts- oder Rechtstexte → vor Veröffentlichung fachlich beziehungsweise rechtlich freigeben lassen.
- Drittanbieter-Assets und Template-Rechte → Herkunft und Lizenz jedes übernommenen Bestandteils prüfen und erforderliche Attribution erhalten.
- Statisches Hosting bietet keinen Formular-Backenddienst → nur einen tatsächlich funktionierenden, freigegebenen Kontaktweg anbieten.

## Migration Plan

Zuerst die neue Website unter der Pages-Adresse prüfen, anschließend Inhalte und Rechte freigeben und einen separaten produktiven Deployment-Pfad einrichten und prüfen. Erst danach erfolgt die produktive Umstellung nach gesonderter Freigabe. Bei Problemen die letzte funktionierende Version erneut bereitstellen; eine DNS-Änderung kann separat zurückgenommen werden.

## Bestandsaufnahme

Stand: 10. Dezember 2026. Untersucht wurden die von der Startseite und der verlinkten About-Seite erreichbaren HTML-Seiten; weitere, nicht verlinkte URLs sind damit nicht ausgeschlossen. Der Auftraggeber hat anschließend entschieden, dass alte Deeplinks nicht erhalten werden müssen und hierfür keine Weiterleitungen erforderlich sind. Die nachfolgenden Migrationsvorschläge sind damit historisch, keine Anforderungen.

| Bisherige URL | Beobachtung | Migrationsvorschlag, noch nicht beschlossen |
| --- | --- | --- |
| `/`, `/index.html` | Startseite mit Hosting und Administration, Unternehmensbereich, sechs Leistungen und Preistabelle. Unternehmens- und Leistungstexte sind teilweise Blindtexte; Preise und Aussagen sind ungeprüft. | Beide URLs erreichbar halten; Inhalte erst nach Freigabe übernehmen. |
| `/contact.html` | Kontaktseite mit inaktivem Formular, Demo-Hinweis und einer New-York-Karte. | Auf einen funktionierenden, freigegebenen Kontaktweg führen; Karte und Formular nicht ungeprüft übernehmen. |
| `/about.html` | Von der Startseite als „Impressum“ verlinkt, zeigt aber die englische HairCut-Demoseite statt eines Impressums. | URL nicht unverändert als Impressum interpretieren; nach Festlegung der neuen Struktur eine passende Übergangslösung prüfen. |
| `/service.html`, `/price.html`, `/team.html`, `/open.html`, `/testimonial.html` | Erreichbare englische Friseur-Demoseiten; verlinkt über die Demo-Navigation auf `/about.html`. | Nicht inhaltlich übernehmen; mögliche Weiterleitungen oder Entfernung anhand tatsächlicher Nutzung und neuer Seitenstruktur entscheiden. |
| `/404.html` | Erreichbare Demo-Fehlerseite mit leerem Home-Link. | Durch eine eigene funktionierende Fehlerseite ersetzen. |
| `/impressum.html`, `/datenschutz.html` | Bei der Prüfung nicht vorhanden (HTTP 404). | Neue, leicht erreichbare Rechtsseiten mit freigegebenen Texten vorsehen. |

`robots.txt` und `sitemap.xml` waren bei der Prüfung nicht vorhanden (HTTP 404). Die Startseite und Kontaktseite enthalten leere Navigations- und Aktionslinks; die Startseite nennt Beratung, Hosting, Office 365, Dynamics, App-Entwicklung und Support. Die Bestandsaufnahme allein stellte keine Freigabe für den neuen Auftritt dar; die spätere Bestätigung der bisherigen Preise ist oben dokumentiert.

Die aktuelle Seitenvorlage lädt Google Fonts, Font Awesome, Bootstrap Icons, jQuery und Bootstrap über externe Dienste; die Kontaktseite bindet zusätzlich Google Maps ein. Verwendung und Datenschutzfolgen neuer externer Dienste müssen vor Veröffentlichung geprüft werden.

## Template- und Medienprüfung

- Die bestehende `/about.html` nennt „HairCut – Hair Salon HTML Template“. Die [Produktseite von HTML Codex](https://htmlcodex.com/hair-salon-html-template/) bezeichnet HairCut als Bootstrap-5-Template; ihre Metadaten nennen den 5. Oktober 2023 als Änderungsdatum **der Produktseite**. Eine Template-Versionsnummer oder ein Nachweis, dass das Downloadpaket neuer als die bestehende Kopie ist, wurde nicht gefunden.
- Die bestehende Website verwendet laut CSS-Kopf Bootstrap 5.0.0 unter MIT; die JavaScript-Einbindung nennt ebenfalls Bootstrap 5.0.0. Daraus lässt sich keine HairCut-Version ableiten.
- Das am 10. Dezember 2026 unter [Download 2320](https://htmlcodex.com/download/2320) angebotene Gratispaket `hair-salon-html-template.zip` wurde temporär geprüft; SHA-256: `3c4d2908b94d6f85c4d6f6923f4eb12373d15dc195b0ed823ec4c684bd48ee7d`. Die enthaltene README nennt den Template-Namen, aber keine Version; die ZIP-Dateizeitstempel liegen überwiegend im Februar 2022 und belegen keine aktuelle Release-Version. `css/style.css` und `js/main.js` unterscheiden sich byteweise von der Live-Seite, das Friseur-Bild `img/price.jpg` ist dagegen identisch. Daraus lässt sich nicht ableiten, welche Fassung neuer ist.
- Das Paket enthält `LICENSE.txt` und nennt wie die [Lizenzseite](https://htmlcodex.com/license/) CC BY 4.0 sowie eine verpflichtende Anbieter-Nennung; das enthaltene HTML verlinkt auf HTML Codex. Zusätzlich untersagt der Anbieter unter anderem bestimmte Weiterverkäufe sowie Uploads auf Template-Sammlungen oder „any other third party websites“ ohne Erlaubnis. Der Auftraggeber versteht dies als Einschränkung für das erneute Anbieten des Templates auf fremden Template-Seiten und gibt die Verwendung für den eigenen Webauftritt frei; eine Bestätigung dieser Auslegung durch den Anbieter liegt nicht vor. Der bestehende Footer nennt zusätzlich ThemeWagon. Bei einer Übernahme müssen die konkret geltenden Attributionen, Lizenztexte und Änderungshinweise geprüft und erhalten werden.
- Der Auftraggeber hat die Ableitung von HairCut mit sichtbarer HTML-Codex-Nennung im Footer gewählt. Der Footer soll außerdem auf die Lizenz verweisen und die Bearbeitung kenntlich machen. Die Pflichten für tatsächlich übernommene Drittkomponenten sind gesondert zu prüfen.
- Das Paket enthält auch Fremdkomponenten mit eigenen Bedingungen: Bootstrap 5.0.0, Owl Carousel, WOW.js und Animate.css nennen MIT; jQuery Easing nennt BSD. Weitere Komponenten und extern geladene Schriften, Icons und Skripte sind vor einer tatsächlichen Übernahme einzeln zu prüfen. Alte Bibliotheksversionen sollen nicht ungeprüft weiterverwendet werden.
- Das Logo `img/n.svg` gehört laut Auftraggeber nanopix. Für die verwendeten Fotos liegen bisher keine Rechte- oder Herkunftsnachweise vor. HTML Codex weist darauf hin, dass einzelne Stockbilder gesonderte Rechte erfordern können. Die Fotos sollen durch eigene oder nachweislich freigegebene Alternativen ersetzt werden; sonstige Fremdkomponenten sind einzeln zu prüfen.
- Das [Downloadangebot](https://htmlcodex.com/downloading/?item=2315) unterscheidet freie und kostenpflichtige Ausführungen. Das geprüfte Archiv wurde nicht ins Repository übernommen; eine Einbindung ist bisher nicht erfolgt.

### GitHub Pages und Fremdkomponenten

Stand: 10. Dezember 2026. Das derzeitige Engobe-Grundgerüst verwendet das HairCut-Paket und die folgenden Template-Bibliotheken noch nicht. Die Liste ist ein Prüfstand des Gratispakets und der bestehenden Website, **keine Auswahl für die neue Website**. Vor der Übernahme sind die tatsächlich gewählten Dateien, Versionen und Lizenztexte erneut zu prüfen.

| Komponente im Paket bzw. auf der Bestandsseite | Festgestellte Lizenz und Nachweis | Bei Verwendung beachten |
| --- | --- | --- |
| HairCut, freie Ausgabe | [HTML Codex](https://htmlcodex.com/license/) nennt CC BY 4.0 und zusätzliche Bedingungen. | Urheber, Quelle, Lizenzlink und Änderungen nennen; die Auslegung der zusätzlichen Bedingungen und die Freigabe des Auftraggebers sind oben dokumentiert. |
| Bootstrap 5.0.0 | [MIT](https://github.com/twbs/bootstrap/blob/v5.0.0/LICENSE); CSS und JS im Template. | Copyright- und Lizenztext bei Weitergabe mitführen. |
| jQuery 3.4.1 | [MIT](https://github.com/jquery/jquery/blob/3.4.1/LICENSE.txt); im Template extern geladen. | Bei Übernahme Lizenz- und Copyright-Hinweise erhalten. |
| Owl Carousel 2.2.1, WOW.js 1.3.0, Animate.css 3.5.2, Waypoints 4.0.1 | MIT laut Paketdateien; [Owl-Lizenz](https://github.com/OwlCarousel2/OwlCarousel2/blob/2.2.1/LICENSE), [Animate-Lizenz](https://github.com/animate-css/animate.css/blob/3.5.2/LICENSE), [Waypoints-Lizenz](https://github.com/imakewebthings/waypoints/blob/master/licenses.txt). | Nur benötigte Bestandteile übernehmen und deren Lizenz- und Copyright-Hinweise erhalten. WOW.js nennt MIT im mitgelieferten Dateikopf. |
| jQuery Easing 1.4.1 | Dateikopf nennt BSD; die [Projektmetadaten](https://github.com/gdsmith/jquery.easing/blob/master/package.json) nennen BSD-3-Clause. | Die vollständige Lizenz für die konkret verwendete Fassung vor einer Übernahme sichern und erforderliche Hinweise erhalten. |
| Font Awesome Free 5.10.0 im Paket, 6.1.1 auf der Bestandsseite | Je nach Datei gelten [CC BY 4.0 für SVG/JS-Icons, OFL 1.1 für Fonts und MIT für Code](https://github.com/FortAwesome/Font-Awesome/blob/5.10.0/LICENSE.txt); für [6.1.1](https://github.com/FortAwesome/Font-Awesome/blob/6.1.1/LICENSE.txt) gilt ebenfalls eine aufgeteilte Lizenz. | Für die tatsächlich gewählten Dateien die passenden Hinweise und Lizenztexte erhalten; Markenrechte bei Marken-Icons beachten. |
| Bootstrap Icons 1.4.1 | [MIT](https://github.com/twbs/icons/blob/v1.4.1/LICENSE.md); im Template extern geladen. | Copyright- und Lizenztext für übernommene Dateien erhalten. |
| Roboto und Oswald | Das Template lädt beide über Google Fonts. Die aktuellen Quellen nennen OFL 1.1: [Roboto](https://github.com/google/fonts/blob/main/ofl/roboto/OFL.txt), [Oswald](https://github.com/google/fonts/blob/main/ofl/oswald/OFL.txt). | Bei Verwendung lokal bereitstellen sowie konkrete Schriftversion und zugehörige Lizenz prüfen und mitführen; kein Laden über Google Fonts. |

Für den geplanten Footer sind HTML Codex, ein Link auf die Vorlage und [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) sowie ein Hinweis auf die Bearbeitung vorgesehen. Weitere für die konkrete Verteilung erforderliche Hinweise und Lizenzen müssen anhand der tatsächlich verwendeten Dateien ergänzt werden; Bilder werden gemäß Bildinventar ersetzt oder gesondert freigegeben.

[GitHub Pages](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) untersagt bestimmte Nutzungen als kostenloser Hostingdienst für Online-Geschäfte, E-Commerce oder Websites, die primär Transaktionen oder kommerzielles SaaS ermöglichen. GitHub Pages ist nur für Entwicklung und Vorschau vorgesehen; das produktive Hosting wird vor dem Go-live gesondert gewählt. Die Bedingungen gelten auch für die Entwicklungsvorschau und sind für deren konkrete Nutzung zu prüfen; ein erfolgreicher Pages-Build ist keine Nutzungsfreigabe. Die [GitHub-Dokumentation](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages) nennt außerdem die Protokollierung von Besucher-IP-Adressen, die bei #4 zu berücksichtigen ist.

### Bildinventar und Ersatzbedarf

Stand: 10. Dezember 2026. Untersucht wurden Startseite, Kontaktseite, die unter „Bestandsaufnahme“ genannten Demo-Seiten und die direkt eingebundene Template-CSS-Datei. Das Inventar beschreibt sichtbare bzw. referenzierte Bildplätze, keine abschließende Festlegung des neuen Designs.

| Bestehende Datei | Einsatz und Motiv | Maße | Vorgesehene Behandlung |
| --- | --- | --- | --- |
| `img/carousel-1.jpg` | Erstes Titelbild „Hosting“: Nahaufnahme einer beleuchteten Tastatur; auch CSS-Hintergrund der Unterseiten. | 1920 × 1280 | Ersatzmotiv für Hosting und gegebenenfalls Unterseiten erstellen oder freigeben. |
| `img/carousel-2.jpg` | Zweites Titelbild „Administration“: dunkler Kontrollraum. | 1920 × 1280 | Ersatzmotiv für Administration erstellen oder freigeben. |
| `img/about.jpg` | Unternehmensbereich: Besprechungstisch mit Laptop und Notizen; auch auf der About-Demoseite. | 1280 × 1280 | Eigenes oder freigegebenes Motiv für Beratung und Zusammenarbeit vorsehen. |
| `img/price.jpg` | Preisbereich: Friseurwerkzeug aus der Vorlage; auch auf der Preis-Demoseite. | 700 × 700 | Durch ein passendes IT-/Hosting-Motiv ersetzen oder den Bildplatz bei der Gestaltung entfallen lassen. |
| `img/n.svg` | Logo in der Navigation der Start- und Kontaktseite. | SVG, ViewBox 470 × 390 | Eigenes Logo laut Auftraggeber; erhalten, nicht neu generieren. |
| `img/favicon.ico` | Im HTML referenziertes Favicon; Datei lieferte bei der Prüfung HTTP 404. | Nicht verfügbar | Ein Favicon aus dem eigenen Logo erstellen; kein Stockfoto erforderlich. |

Damit gibt es **vier bestehende Foto-Bildplätze** für eigene oder gegebenenfalls generierte Ersatzmotive; ob alle vier im finalen Layout benötigt werden, bleibt offen. Fotos dürfen nicht als echte Mitarbeiter, Kunden, Referenzen oder eigene Infrastruktur ausgegeben werden, wenn sie das nicht sind. Quellen, Nutzungsrechte, Freigaben und gegebenenfalls Generierungsangaben der tatsächlich verwendeten Motive dokumentieren; Bildausschnitte und Alternativtexte passend zum Einsatz prüfen.

#### Offene Motiventscheidungen

Die Vorschau enthält keine der bisherigen Fotografien. Die eigenen SVG-Motive sind in der Vorschau eingebunden und vom Auftraggeber bestätigt; die endgültige Gestaltung bleibt offen.

| Bildplatz der Bestandsseite | Möglicher Ersatz zur Entscheidung | Status |
| --- | --- | --- |
| Hosting-Titelbild (`carousel-1.jpg`) | Stilisierte Serverlandschaft in dunklem Blau; Bild und Überschrift stehen getrennt. Nicht als eigene Infrastruktur ausgeben. | Vom Auftraggeber bestätigt und in der Vorschau eingebunden |
| Administration-Titelbild (`carousel-2.jpg`) | Abstrakte Illustration zu Verwaltung und Vernetzung im breiten Format. | Vom Auftraggeber bestätigt und im Administrationsbereich der Vorschau eingebunden |
| Unternehmensbereich (`about.jpg`) | Abstrakte Illustration von Beratung und Zusammenarbeit; annähernd quadratisch. | Vom Auftraggeber bestätigt und in der Vorschau eingebunden |
| Preisbereich (`price.jpg`) | Abstrakte modulare Bausteine für Hosting-Pakete; annähernd quadratisch. | Vom Auftraggeber bestätigt und in der Vorschau eingebunden |
| Vereinsangebot | Abstrakte Illustration zu Gemeinschaft und digitaler Zusammenarbeit ohne erkennbare Personen oder Vereinslogos. | Vom Auftraggeber bestätigt und in der Vorschau eingebunden |

Logo und SVG-Favicon werden bereits in der Vorschau verwendet; dafür ist kein neues Motiv zu generieren.

Weitere ausschließlich in auskommentierten Startseitenbereichen oder auf Friseur-Demoseiten referenzierte Medien sind `img/team-1.jpg` bis `img/team-4.jpg`, `img/open.jpg`, `img/testimonial-1.jpg` bis `img/testimonial-3.jpg` sowie die sechs Friseur-Icons `haircut.png`, `beard-trim.png`, `mans-shave.png`, `hair-dyeing.png`, `mustache.png` und `stacking.png`. Diese Demo-Inhalte sollen nicht übernommen werden und erzeugen daher derzeit keinen Ersatzbedarf. Ein zusätzlicher Bildbedarf für das Vereinsangebot ist erst nach Festlegung des Layouts zu bewerten. Die New-York-Karte auf der Kontaktseite ist ein externes Embed, kein lokales Bild, und soll nicht ungeprüft übernommen werden.

## Vorläufige fachliche Vorgaben

Stand: 10. Dezember 2026; Angaben des Auftraggebers, noch keine abschließende Veröffentlichungsfreigabe:

- Beratung, Hosting, Microsoft 365, Dynamics, App-Entwicklung und Support bleiben Teil des Angebots.
- Ein Schwerpunkt ist WordPress-Fullservice-Hosting für Vereine mit voneinander abgeschotteten Docker-Instanzen. Für gemeinnützige Vereine sind besondere Preisstufen sowie Seafile-basiertes Dateihosting und SMTP-Smarthosting für WordPress vorgesehen.
- Die bisher auf der Startseite veröffentlichten Preise wurden vom Auftraggeber als aktuell bestätigt und für die Vorschau freigegeben. Zusätzlich genannt wurden 8 € für WordPress-Hosting gemeinnütziger Vereine, 0,50 € für SMTP-Smarthosting pro Domain und 1 € pro GB für Dateihosting; diese zusätzlichen Vereinspreise sind nicht freigegeben. Steuerangaben und weitere Bedingungen müssen geklärt werden. Die gesamte Preisstrategie soll noch mit Pascal besprochen werden.
- Das aktuelle Logo gehört laut Auftraggeber nanopix. Template-Stockfotos sollen durch eigene oder gegebenenfalls generierte Bilder ersetzt werden; Rechte und Eignung der konkret gewählten Bilder bleiben vor Verwendung zu prüfen.
- Bisherige Angaben sollen als Ausgangspunkt für die Rechtstexte dienen und intern offen bleiben, bis Pascal sie prüft. Die untersuchten Seiten enthalten jedoch kein funktionsfähiges Impressum und keine Datenschutzerklärung; vollständige Texte und eine rechtliche Prüfung stehen daher noch aus.
- Die bestehenden Inhalte und Angaben dienen gemäß Auftraggeber als Ausgangspunkt. Die seitenbezogene Prüfung und Freigabe ist `relexx` zugewiesen: Kontakt (#1), Startseite einschließlich Leistungen und Preisen (#2), Impressum (#3) und Datenschutz (#4). Die Rückmeldung zum Kontakt liegt in #1 vor; die übrigen fachlichen und rechtlichen Freigaben bleiben offen.

## Kontaktformular: geplante Abhängigkeit

GitHub Pages liefert nur statische Dateien aus und verarbeitet selbst keine Formulareingaben. Ein Engobe-Plugin kann das barrierearme Formular und die Client-Validierung generieren, aber weder einen geheimen Schlüssel sicher im Browser hinterlegen noch Nachrichten selbst zustellen. Es ersetzt deshalb keinen getrennten Empfangsdienst.

Der Auftraggeber möchte ein separates Engobe-Premium-Plugin und einen eigenen, mandantenfähigen Endpunkt als Bestandteil des SMTP-Smarthostings. Der Dienst soll gemeinsam für alle Kunden in Docker Compose betrieben werden und den internen SMTP-Endpunkt verwenden. Die getrennten OpenSpec-Änderungen `add-premium-contact-form` und `add-multitenant-form-endpoint` halten die jeweiligen Anforderungen fest; deren genauer Vertrag und Betrieb werden dort geplant.

Der öffentlich sichtbare Formular-Identifikator ist kein Geheimnis. Die serverseitige Kunden- und SMTP-Zuordnung, erlaubte Empfänger, Missbrauchsschutz, Rate-Limits, Datenschutz und Fehlermeldungen müssen vor der Implementierung gemeinsam spezifiziert werden. Ein Schlüssel im ausgelieferten Plugin darf nicht als geheimes SMTP-Passwort oder alleiniger Schutz dienen.

Das Kontaktformular mit Plugin und Dienst ist eine ausdrückliche Go-live-Voraussetzung. Bis beide Komponenten implementiert, integriert und freigegeben sind, darf die neue Website nicht produktiv umgestellt werden.

### Integrationsanforderungen und offene Punkte

Die folgenden Punkte sind Anforderungen der Website und Diskussionsgrundlage für die beiden Projekte, noch kein vereinbarter API-Vertrag:

| Bereich | Anforderung aus Sicht der Website | Noch zwischen Plugin und Dienst abzustimmen |
| --- | --- | --- |
| Formular | Das bisherige Formular enthält Name, E-Mail, Betreff und Nachricht. Diese Felder dienen als Ausgangspunkt; Beschriftungen, Pflichtfelder und Datenschutzinformationen werden über #1 und #4 freigegeben. | Felder, Pflichtangaben, Formate, Größenbeschränkungen, Übersetzungen und Umgang mit Anhängen. |
| Einbindung | Das Plugin stellt ein auf der Kontaktseite eingebundenes, beschriftetes und mit Tastatur bedienbares Formular bereit. Konfiguriert werden ein HTTPS-Empfangsendpunkt auf eigener Domain bzw. Subdomain und gegebenenfalls eine öffentliche Formular- oder Mandantenkennung; benötigte Assets liegen lokal. | Konfigurationsformat, unterstützte Engobe-Version, Plugin-Paket und Bereitstellung. |
| Übermittlung | Die Website übermittelt eine Anfrage an den eigenen Dienst. Der Dienst ordnet sie serverseitig einer Konfiguration zu und verwendet nur freigegebene Empfänger und SMTP-Zugänge; für nanopix ist `hallo@nanopix.de` vorgesehen. | Endpunkt, Datenformat, Versionsstrategie, Antwortformat, Zuordnung und Bereitstellung der Konfiguration. |
| Rückmeldung | Eine Bestätigung darf nur die vom Dienst tatsächlich zugesicherte Annahme beschreiben, nicht die endgültige E-Mail-Zustellung versprechen. Bei Validierungs-, Netzwerk- oder Dienstfehlern wird ein verständlicher Fehler angezeigt; eingegebene Daten bleiben für eine Korrektur erhalten. | Bedeutung von Annahme, Fehlerkategorien, Wiederholungsverhalten und Vermeidung unbeabsichtigter Mehrfachsendungen. |
| Sicherheit | Browserdaten einschließlich sichtbarer Schlüssel und `Origin` sind nicht als Geheimnis oder ausreichender Authentifizierungsnachweis vertrauenswürdig. SMTP-Geheimnisse und die Empfängerauswahl bleiben serverseitig; offene Weiterleitung und missbräuchliche Nutzung sind zu verhindern. | Bedrohungsmodell, Mandantentrennung, serverseitige Validierung, Limits, Spam-Abwehr, CORS und Betrieb der Geheimnisse. CORS allein ist kein Missbrauchsschutz. |
| Datenschutz | Nur für den vereinbarten Zweck erforderliche Daten verarbeiten; Inhalte und Geheimnisse nicht unnötig protokollieren. Die Datenschutzerklärung beschreibt die tatsächlich gewählte Verarbeitung. | Verantwortlichkeiten, Datenfluss, Aufbewahrung, Löschung und ggf. eingesetzte Dienstleister; Freigabe über #4. |

### Integrationsprüfung vor Go-live

1. Mit einer freigegebenen Testkonfiguration von der bereitgestellten Website eine Anfrage senden und deren Annahme sowie Zustellung an den konfigurierten Testempfänger überprüfen.
2. Ungültige Eingaben, abgelehnte Anfragen, Rate-Limits sowie nicht erreichbaren Dienst oder SMTP-Endpunkt prüfen: keine Erfolgsmeldung bei Fehlern, Eingaben für Korrektur erhalten.
3. Mit mindestens zwei Testmandanten prüfen, dass manipulierte Empfänger oder Kennungen keine Zustellung an fremde oder nicht freigegebene Ziele ermöglichen.
4. Generierte Website, Konfiguration und Logs auf versehentlich enthaltene SMTP-Geheimnisse und unnötige Nachrichteninhalte prüfen; Tastaturbedienung und die freigegebenen Datenschutzhinweise kontrollieren.

Der konkrete Vertrag und die technische Umsetzung werden in den beiden separaten Projekten abgestimmt. Bis dahin bleibt Aufgabe 2.4 offen; die End-to-End-Abnahme ist unter 4.2 eingeplant.
