# ADR-validatiedetails

API: [Besluiten API 1.1.0](../../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml)

## Error 1

```
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
```


## Error 2

```
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluiten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
```


```
  3. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluiten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
```


```
  4. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluitinformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
```


```
  5. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluitinformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
```


## Volledige API-uitvoer

```
===== docs/standaard/besluiten/brc/1.1.0 =====

Ruleset: adr@2.2.0
Applied rulesets: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
Diagnostics: 6 (errors 5, warnings 1, info 0, hints 0)

Errors (5)
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluiten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
  3. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluiten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
  4. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluitinformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
  5. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluitinformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml

Warnings (1)
  6. nlgov:servers-use-https
     message: Server URL /api/v1 "/api/v1" must match the pattern "^https://.*".
     path: ["servers","0","url"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/besluiten/brc/1.1.0/openapi.yaml
```

