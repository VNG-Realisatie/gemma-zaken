# ADR-validatiedetails

API: [Autorisaties API 1.1.0](../../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml)

## Error 1

```
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
```


## Error 2

```
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/applicaties/consumer","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
```


## Volledige API-uitvoer

```
===== docs/standaard/autorisaties/ac/1.1.x/1.1.0 =====

Ruleset: adr@2.2.0
Applied rulesets: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
Diagnostics: 15 (errors 2, warnings 13, info 0, hints 0)

Errors (2)
  1. nlgov:info-contact-fields-exist
     message: Missing fields in `info.contact` field. Must specify email, name and url.
     path: ["info","contact"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
     docs: https://developer.overheid.nl/kennisbank/apis/api-design-rules/hoe-te-voldoen/doc-openapi-contact
  2. nlgov:problem-invalid-input
     message: GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response
     path: ["paths","/applicaties/consumer","get","responses"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml

Warnings (13)
  3. nlgov:servers-use-https
     message: Server URL /api/v1 "/api/v1" must match the pattern "^https://.*".
     path: ["servers","0","url"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  4. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/zrcAutorisatie
     path: ["components","schemas","zrcAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  5. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/zrc
     path: ["components","schemas","zrc"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  6. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/drcAutorisatie
     path: ["components","schemas","drcAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  7. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/drc
     path: ["components","schemas","drc"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  8. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/brcAutorisatie
     path: ["components","schemas","brcAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  9. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/brc
     path: ["components","schemas","brc"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  10. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/nrcAutorisatie
     path: ["components","schemas","nrcAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  11. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/nrc
     path: ["components","schemas","nrc"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  12. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/ztcAutorisatie
     path: ["components","schemas","ztcAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  13. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/ztc
     path: ["components","schemas","ztc"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  14. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/acAutorisatie
     path: ["components","schemas","acAutorisatie"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
  15. nlgov:schema-camel-case
     message: Schema name should be UpperCamelCase in #/components/schemas/ac
     path: ["components","schemas","ac"]
     ruleset: https://gitdocumentatie.logius.nl/publicatie/api/adr/2.2.0
     source: /workspaces/gemma-zaken/docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml
```

