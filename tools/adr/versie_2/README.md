# ADR-validatie en samenvatting

Voer vanuit de repository-root beide stappen achter elkaar uit met:

```bash
bash tools/adr/versie_2/run-adr-validation.sh
```

Je kunt hetzelfde script vanuit een andere map aanroepen met het absolute pad.
Het voert eerst `validate-don-adr.sh` uit en maakt daarna een Markdown-overzicht
van `adr-output.txt`. De samenvatting wordt opgeslagen als
`adr-output-summary.md` en verschijnt ook in de terminal. De samenvatting
wordt ook geprobeerd als de validatie met een foutcode eindigt; het
gecombineerde script geeft dan eveneens een foutcode terug.

Voor alleen het samenvatten kun je het Python-script rechtstreeks aanroepen:

```bash
python3 tools/adr/versie_2/summarize_adr_output.py tools/adr/versie_2/adr-output.txt \
  -o tools/adr/versie_2/adr-output-summary.md
```

Dit vereist Python 3.9 of nieuwer en geen aanvullende packages. Het script
controleert of de aantallen meldingen overeenkomen met de diagnostiektotalen
in de invoer en rapporteert een fout als een API-sectie onvolledig is.
Bestaande uitvoerbestanden worden overschreven na succesvolle verwerking van
de invoer.

De resultaten zijn gegroepeerd op foutniveau en regel, met een voorbeeld en
het aantal verschillende meldingsteksten per regel. Info-meldingen en hints
worden indien aanwezig apart vermeld, maar niet verder uitgesplitst. Voor elke
unieke errorregel toont een extra tabel het aantal voorkomens per API, inclusief
API's waarvoor dat aantal nul is. API-namen zijn links naar de betreffende
`openapi.yaml`; deze links zijn relatief ten opzichte van het rapportbestand.
Klik op een aantal groter dan nul om alleen de volledige errors voor die API en
errorregel te zien. Per combinatie wordt een Markdown-detailbestand gemaakt in
een map naast het rapport, met de rapportnaam gevolgd door `-details`.
De volledige oorspronkelijke uitvoer blijft beschikbaar in `adr-output.txt`.
Zonder `-o` worden de detailbestanden gemaakt in
`adr-output-details` in de huidige map en zijn de links relatief ten opzichte
van die map. Bestaande detailbestanden met dezelfde naam worden overschreven;
oudere bestanden die niet meer worden gebruikt blijven staan.
