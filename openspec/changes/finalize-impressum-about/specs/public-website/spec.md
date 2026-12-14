# Spec Delta

## ADDED Requirements

### Requirement: Impressum-Entwurf und Freigabe
Die Entwicklungsvorschau SHALL die bestätigten Anbieterangaben gut erreichbar anzeigen und einen noch ungeprüften Impressum-Entwurf deutlich als solchen kennzeichnen. Die produktive Veröffentlichung SHALL erst nach fachkundiger Prüfung und Freigabe des Impressums erfolgen.

#### Scenario: Impressum in der Entwicklungsvorschau öffnen
- **WHEN** ein Besucher das Impressum in der öffentlichen Entwicklungsvorschau öffnet
- **THEN** findet er den bestätigten GbR-Namen, die freigegebene Geschäftsanschrift und die bestätigte E-Mail-Adresse sowie einen deutlichen Hinweis, dass der Entwurf noch nicht rechtlich geprüft ist.

#### Scenario: Nicht bestätigte Angaben
- **WHEN** Angaben wie eine Steuernummer oder Register-/Identifikationsnummer nicht zur Veröffentlichung bestätigt oder nicht vorhanden sind
- **THEN** werden sie nicht erfunden oder in den Entwurf aufgenommen.

#### Scenario: Produktive Veröffentlichung
- **WHEN** das Impressum für die produktive Website freigegeben wird
- **THEN** wurde der Text fachkundig geprüft und vom Auftraggeber freigegeben; der Entwurfshinweis wird erst dann entfernt.

### Requirement: Unternehmensprofil
Die Website SHALL eine erreichbare „Über uns“-Seite mit den vom Auftraggeber bestätigten Aussagen zu nanopix bereitstellen und unbelegte Leistungs-, Qualifikations- oder Erfahrungsaussagen vermeiden. Die Seite SHALL den freigegebenen Satz „IT mit Herzblut. Ohne Allüren.“ enthalten.

#### Scenario: Über uns öffnen
- **WHEN** ein Besucher „Über uns“ auswählt
- **THEN** erfährt er, dass nanopix seit 2014 besteht, persönlich und nahbar arbeitet und NGOs sowie Vereine besonders am Herzen liegen.

### Requirement: Porträtkarussell
Die Website SHALL die freigegebenen Porträts von Marcel Kummerow und Pascal André Soell lokal stilisiert in einem manuell bedienbaren Karussell mit zwei Folien zeigen. Das Karussell SHALL ohne automatischen Folienwechsel auskommen und ohne JavaScript weiterhin horizontal scrollbar sein.

#### Scenario: Porträts ansehen
- **WHEN** ein Besucher die „Über uns“-Seite öffnet
- **THEN** kann er die stilisierten Porträts beider Gesellschafter als beschriftete Folien ansehen und manuell zwischen ihnen wechseln.

#### Scenario: Karussell ohne JavaScript bedienen
- **WHEN** JavaScript deaktiviert oder nicht verfügbar ist
- **THEN** bleiben beide Folien über native horizontale Scroll- und Wischbedienung erreichbar.

#### Scenario: Karussell mit assistiver Technik bedienen
- **WHEN** ein Besucher das Karussell mit Tastatur oder Screenreader bedient
- **THEN** sind Karussellbereich, Folien und Bedienelemente verständlich benannt, der aktuelle Folienstand wird angesagt und der Fokus bleibt sichtbar.
