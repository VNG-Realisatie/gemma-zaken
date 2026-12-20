# ADR-validatiedetails

API: [Catalogi API 1.4.0](../../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml)

## Error 1

```
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
```


## Error 2

```
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluittypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  3. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluittypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  6. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/catalogussen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  7. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/catalogussen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  8. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/eigenschappen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  9. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/eigenschappen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  10. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/informatieobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  11. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/informatieobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  14. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/resultaattypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  15. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/resultaattypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  16. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/roltypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  17. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/roltypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  18. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/statustypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  19. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/statustypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  20. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaakobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  21. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaakobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  22. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktype-informatieobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  23. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktype-informatieobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  24. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  25. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


## Error 3

```
  4. nlgov:query-keys-camel-case
     message: domein__in is not lower camelCase.
     path: ["paths","/catalogussen","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  5. nlgov:query-keys-camel-case
     message: rsin__in is not lower camelCase.
     path: ["paths","/catalogussen","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  12. nlgov:query-keys-camel-case
     message: zaaktype_identificatie is not lower camelCase.
     path: ["paths","/resultaattypen","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


```
  13. nlgov:query-keys-camel-case
     message: datum_geldigheid is not lower camelCase.
     path: ["paths","/resultaattypen","get","parameters","4","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```


## Volledige API-uitvoer

```
===== docs/standaard/catalogi/ztc/1.4.x/1.4.0 =====

Ruleset: adr@2.2.0
Applied rulesets: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
Diagnostics: 25 (errors 25, warnings 0, info 0, hints 0)

Errors (25)
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluittypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  3. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/besluittypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  4. nlgov:query-keys-camel-case
     message: domein__in is not lower camelCase.
     path: ["paths","/catalogussen","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  5. nlgov:query-keys-camel-case
     message: rsin__in is not lower camelCase.
     path: ["paths","/catalogussen","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  6. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/catalogussen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  7. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/catalogussen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  8. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/eigenschappen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  9. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/eigenschappen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  10. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/informatieobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  11. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/informatieobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  12. nlgov:query-keys-camel-case
     message: zaaktype_identificatie is not lower camelCase.
     path: ["paths","/resultaattypen","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  13. nlgov:query-keys-camel-case
     message: datum_geldigheid is not lower camelCase.
     path: ["paths","/resultaattypen","get","parameters","4","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  14. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/resultaattypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  15. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/resultaattypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  16. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/roltypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  17. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/roltypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  18. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/statustypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  19. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/statustypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  20. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaakobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  21. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaakobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  22. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktype-informatieobjecttypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  23. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktype-informatieobjecttypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  24. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktypen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
  25. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/zaaktypen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml
```

