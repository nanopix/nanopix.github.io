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
Die Website SHALL eine erreichbare „Über uns“-Seite mit den vom Auftraggeber bestätigten Aussagen zu nanopix bereitstellen und unbelegte Leistungs-, Qualifikations- oder Erfahrungsaussagen vermeiden.

#### Scenario: Über uns öffnen
- **WHEN** ein Besucher „Über uns“ auswählt
- **THEN** erfährt er, dass nanopix seit 2014 besteht, persönlich und nahbar arbeitet und NGOs sowie Vereine besonders am Herzen liegen.

#### Scenario: Bildmaterial ergänzen
- **WHEN** die Auftraggeber später Fotos bereitstellen und deren Veröffentlichung freigeben
- **THEN** kann daraus eine stilisierte Bilddarstellung für die Seite erstellt werden; bis dahin bleibt die Seite ohne unfertige Bildplatzhalter nutzbar.
