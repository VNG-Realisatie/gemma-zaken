# ADR-validatiedetails

API: [Documenten API 1.8.0](../../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml)

## Error 1

```
  27. nlgov:include-major-version-in-uri
     message: Include the major version number in the URI.
     path: ["servers","0","url"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/uri-version
```


## Error 2

```
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
```


## Error 3

```
  8. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
```


```
  20. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/gebruiksrechten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
```


```
  23. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/objectinformatieobjecten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
```


```
  26. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/verzendingen/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
```


## Error 4

```
  4. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{enkelvoudiginformatieobject_uuid}/audittrail","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  5. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{enkelvoudiginformatieobject_uuid}/audittrail/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  6. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  7. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  9. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}/download","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  18. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/gebruiksrechten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  19. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/gebruiksrechten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  21. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/objectinformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  22. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/objectinformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  24. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/verzendingen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  25. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/verzendingen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


## Error 5

```
  2. nlgov:query-keys-camel-case
     message: objectinformatieobjecten_object is not lower camelCase.
     path: ["paths","/enkelvoudiginformatieobjecten","get","parameters","2","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  3. nlgov:query-keys-camel-case
     message: objectinformatieobjecten_objectType is not lower camelCase.
     path: ["paths","/enkelvoudiginformatieobjecten","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  10. nlgov:query-keys-camel-case
     message: startdatum__lt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  11. nlgov:query-keys-camel-case
     message: startdatum__lte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","2","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  12. nlgov:query-keys-camel-case
     message: startdatum__gt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  13. nlgov:query-keys-camel-case
     message: startdatum__gte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","4","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  14. nlgov:query-keys-camel-case
     message: einddatum__lt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","5","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  15. nlgov:query-keys-camel-case
     message: einddatum__lte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","6","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  16. nlgov:query-keys-camel-case
     message: einddatum__gt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","7","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


```
  17. nlgov:query-keys-camel-case
     message: einddatum__gte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","8","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```


## Volledige API-uitvoer

```
===== docs/standaard/documenten/drc/1.8.x/1.8.0 =====

Ruleset: adr@2.2.0
Applied rulesets: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
Diagnostics: 28 (errors 27, warnings 1, info 0, hints 0)

Errors (27)
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
  2. nlgov:query-keys-camel-case
     message: objectinformatieobjecten_object is not lower camelCase.
     path: ["paths","/enkelvoudiginformatieobjecten","get","parameters","2","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  3. nlgov:query-keys-camel-case
     message: objectinformatieobjecten_objectType is not lower camelCase.
     path: ["paths","/enkelvoudiginformatieobjecten","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  4. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{enkelvoudiginformatieobject_uuid}/audittrail","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  5. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{enkelvoudiginformatieobject_uuid}/audittrail/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  6. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  7. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  8. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
  9. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/enkelvoudiginformatieobjecten/{uuid}/download","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  10. nlgov:query-keys-camel-case
     message: startdatum__lt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","1","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  11. nlgov:query-keys-camel-case
     message: startdatum__lte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","2","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  12. nlgov:query-keys-camel-case
     message: startdatum__gt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","3","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  13. nlgov:query-keys-camel-case
     message: startdatum__gte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","4","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  14. nlgov:query-keys-camel-case
     message: einddatum__lt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","5","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  15. nlgov:query-keys-camel-case
     message: einddatum__lte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","6","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  16. nlgov:query-keys-camel-case
     message: einddatum__gt is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","7","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  17. nlgov:query-keys-camel-case
     message: einddatum__gte is not lower camelCase.
     path: ["paths","/gebruiksrechten","get","parameters","8","name"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  18. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/gebruiksrechten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  19. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/gebruiksrechten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  20. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/gebruiksrechten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
  21. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/objectinformatieobjecten/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  22. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/objectinformatieobjecten/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  23. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/objectinformatieobjecten/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
  24. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/verzendingen/{uuid}","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  25. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/verzendingen/{uuid}","delete","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
  26. nlgov:missing-header
     message: Return the full version number in a response header.
     path: ["paths","/verzendingen/{uuid}","delete","responses","204"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/version-header
  27. nlgov:include-major-version-in-uri
     message: Include the major version number in the URI.
     path: ["servers","0","url"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/uri-version

Warnings (1)
  28. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/EIOZoekRequest
     path: ["components","schemas","EIOZoekRequest"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml
```

