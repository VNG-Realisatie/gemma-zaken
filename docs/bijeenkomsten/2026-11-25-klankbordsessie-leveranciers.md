---
title: 'Klankbordsessie leveranciers – 25 november 2026'
layout: page-with-side-nav
permalink: /bijeenkomsten/2026-11-25-klankbordsessie-leveranciers/
---

[← Alle bijeenkomsten]({{ '/bijeenkomsten/' | relative_url }})

# Samen werken aan de toekomst van de ZGW-standaard

**Datum:** 25 november 2026  
**Bijeenkomst:** Klankbordsessie leveranciers

Op 25 november organiseerde VNG Realisatie een klankbordsessie met leveranciers over de doorontwikkeling van de standaard voor Zaakgericht Werken (ZGW). Het doel was luisteren, richting schetsen en samen verkennen of grotere wijzigingen nodig zijn. Besluiten zijn er nog niet genomen.

De opbrengst is input voor de ZGW-roadmap 2027. Uitgangspunt van die roadmap is dat de huidige ZGW-standaard en ZGW Next vanuit één horizon worden doorontwikkeld.

## Waar willen we heen?

VNG Realisatie presenteerde een eerste schets van de richting voor de ZGW-standaard als geheel: de huidige standaard en ZGW Next samen. Dit is een richting, geen uitgewerkt plan:

- **Uitwisseling standaardiseren, niet registratie.** De standaard richt zich op de uitwisseling via handelingsgedreven API's (proces-API's), niet op hoe systemen intern registreren.
- **Eenvoudiger.** Een eenvoudiger standaard die aansluit op DIDO en Common Ground.
- **Passend in de omgeving.** Weer aansluiten op de gewijzigde omgeving: FDS, FTV, FSC en ADR.
- **Voorspelbaar releasen.** Releases op vaste momenten in het jaar, met eigen versienummering per API.

Leveranciers vroegen om deze richting verder te concretiseren, bijvoorbeeld welke handelingsgedreven API's er komen.

## Wat leveranciers vooraf aandroegen

### Typen bij instanties

VNG verkent of typen, zoals het zaaktype, bij de instantie kunnen worden ondergebracht in plaats van in een aparte Catalogi API. Centraal beheer blijft daarbij behouden.

Het beeld is gemengd. Sommige leveranciers zien winst doordat er minder API-aanroepen nodig zijn. Anderen zien de versielogica van zaaktypen als het echte probleem. Een generieke Typen API is als alternatief genoemd. De migratie-impact kan groot zijn.

### Documentbeheer los van zaakgericht werken

De behoefte wordt breed herkend, onder meer voor contracten, dossiers en akten, en met het oog op de Woo en de Archiefwet. Nu worden soms zaken aangemaakt alleen om documenten te kunnen beheren.

Een zelfstandige documentenstandaard is een mogelijke richting. Aandachtspunten zijn metadata, bewaartermijnen, archivering en de vraag wie zo'n standaard beheert.

## Vier ideeën om op te reageren

### 1. Autorisaties via FTV

Het idee is de Autorisaties API uit de standaard te halen en aan te sluiten op het Federatief Toegangsverleningsstelsel (FTV).

Leveranciers staan open voor centraal beheer met gateways en policies. Uitfaseren kan pas als er een bewezen alternatief is. Scopes moeten gespecificeerd blijven. Naast autorisatie van applicaties is autorisatie op gebruikers- en contextniveau nodig.

### 2. Notificaties via CloudEvents

Leveranciers zijn positief, maar een ander berichtformaat alleen is niet genoeg. Er zijn afspraken nodig over payloads, abonnementen en vooral over functionele business events, zoals ‘zaak gestart’, in plaats van technische CRUD-meldingen.

Een geleidelijke overgang met ondersteuning van beide vormen ligt voor de hand. Het Nederlandse CloudEvents-profiel is de aansluitrichting.

### 3. Minder logica in de API's

Logica die functioneel waarde heeft, zoals bij archivering en gegevensintegriteit, moet kunnen blijven. Per casus moet worden bepaald wat weg kan.

Knelpunten zijn onder meer gespiegelde zaak-documentrelaties en synchrone afhankelijkheden. VNG vraagt leveranciers concrete use cases aan te leveren.

### 4. Handelingsgedreven API's

Deze API's standaardiseren generieke handelingen, zoals een zaak starten, inzien, wijzigen en afsluiten. Ze standaardiseren geen volledige bedrijfsprocessen. Ze vullen de bestaande ZGW-API's aan, en leveranciers houden implementatievrijheid.

Leveranciers vroegen om een brugcomponent naar de bestaande API's. VNG standaardiseert de interfaces; wat daartussen zit, is een implementatiekeuze.

De Inzage API is de eerste waarmee de werkwijze wordt beproefd. In 2027 deelt VNG een shortlist van handelingen.

## Roadmap en major releases

Leveranciers herkennen dat grotere wijzigingen nodig kunnen zijn, mits ze aantoonbare meerwaarde hebben. Randvoorwaarden zijn:

- Vroege aankondiging van wijzigingen.
- Duidelijke overgangstermijnen, waarbij zes maanden is genoemd.
- Ondersteuning van oudere versies.
- Testvoorzieningen voor providers, consumers en ketens.

Het kwartaalritme voor releases blijft. Over het maximale aantal major releases per jaar is nog niets afgesproken.

## Vervolgstappen

- **December:** VNG Realisatie verwerkt de input.
- **Januari 2027:** presentatie van de conceptroadmap aan leveranciers, met daarna ruimte voor reactie.
- **Gemeenten:** er komt een aparte klankbordsessie met gemeenten.
- **Klankbordsessie leveranciers:** frequentie en vorm worden nog bepaald; een kwartaalritme is voorgesteld.

## Aanspreekpunten

- **Huidige ZGW-standaard:** Hugo ter Doest.
- **ZGW Next:** Matthias Oliveiro.

VNG Realisatie bedankt de aanwezige leveranciers voor hun betrokkenheid en constructieve bijdrage. Door gemeenten, leveranciers en de community actief te betrekken bij de doorontwikkeling werken we gezamenlijk aan een toekomstbestendige, beheersbare en breed toepasbare ZGW-standaard die aansluit bij de behoeften uit de gemeentelijke praktijk.
