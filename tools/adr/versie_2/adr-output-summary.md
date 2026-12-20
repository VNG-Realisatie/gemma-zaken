# Samenvatting ADR-validatieresultaten

Bron: tools/adr/versie_2/adr-output.txt. Meldingen zijn gegroepeerd op foutniveau en regel;
concrete namen kunnen verschillende meldingsteksten binnen dezelfde regel opleveren.

## Totaal

| Foutniveau | Aantal |
|---|---:|
| Errors | 138 |
| Warnings | 153 |
| **Totaal** | **291** |

Er zijn **7 unieke errorregels** en **2 unieke warningregels**, met samen **214 verschillende concrete meldingen**.

## Resultaten per API

| API-sectie | Errors | Warnings | Totaal |
|---|---:|---:|---:|
| [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 2 | 13 | 15 |
| [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 5 | 1 | 6 |
| [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | 25 | 0 | 25 |
| [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | 27 | 1 | 28 |
| [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 2 | 1 | 3 |
| [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | 77 | 137 | 214 |
| **Totaal** | **138** | **153** | **291** |

## Unieke errors

| Regel | Aantal | Verschillende meldingsteksten | Voorbeeld |
|---|---:|---:|---|
| nlgov:problem-invalid-input | 63 | 1 | GET and DELETE endpoints that have parameters, and all other endpoints must be able to return a 400 response |
| nlgov:query-keys-camel-case | 63 | 57 | domein__in is not lower camelCase. |
| nlgov:info-contact-fields-exist | 5 | 1 | Missing fields in `info.contact` field. Must specify email, name and url. |
| nlgov:missing-header | 4 | 1 | Return the full version number in a response header. |
| nlgov:include-major-version-in-uri | 1 | 1 | Include the major version number in the URI. |
| nlgov:paths-kebab-case | 1 | 1 | /zaaknummer_reserveren is not kebab-case. |
| oas3-valid-media-example | 1 | 1 | "value" property type must be array |
| **Totaal** | **138** | **63** | |

### Unieke errorregels per API

| Regel | API-sectie | Aantal |
|---|---|---:|
| nlgov:problem-invalid-input | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | [1](adr-output-summary-details/api-01-error-02.md) |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | [4](adr-output-summary-details/api-02-error-02.md) |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | [20](adr-output-summary-details/api-03-error-02.md) |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | [11](adr-output-summary-details/api-04-error-04.md) |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | [1](adr-output-summary-details/api-05-error-02.md) |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | [26](adr-output-summary-details/api-06-error-02.md) |
| nlgov:query-keys-camel-case | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 0 |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 0 |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | [4](adr-output-summary-details/api-03-error-03.md) |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | [10](adr-output-summary-details/api-04-error-05.md) |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 0 |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | [49](adr-output-summary-details/api-06-error-03.md) |
| nlgov:info-contact-fields-exist | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | [1](adr-output-summary-details/api-01-error-01.md) |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | [1](adr-output-summary-details/api-02-error-01.md) |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | [1](adr-output-summary-details/api-03-error-01.md) |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | [1](adr-output-summary-details/api-04-error-02.md) |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | [1](adr-output-summary-details/api-05-error-01.md) |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | 0 |
| nlgov:missing-header | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 0 |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 0 |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | 0 |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | [4](adr-output-summary-details/api-04-error-03.md) |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 0 |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | 0 |
| nlgov:include-major-version-in-uri | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 0 |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 0 |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | 0 |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | [1](adr-output-summary-details/api-04-error-01.md) |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 0 |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | 0 |
| nlgov:paths-kebab-case | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 0 |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 0 |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | 0 |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | 0 |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 0 |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | [1](adr-output-summary-details/api-06-error-01.md) |
| oas3-valid-media-example | [Autorisaties API 1.1.0](../../../docs/standaard/autorisaties/ac/1.1.x/1.1.0/openapi.yaml) | 0 |
|  | [Besluiten API 1.1.0](../../../docs/standaard/besluiten/brc/1.1.0/openapi.yaml) | 0 |
|  | [Catalogi API 1.4.0](../../../docs/standaard/catalogi/ztc/1.4.x/1.4.0/openapi.yaml) | 0 |
|  | [Documenten API 1.8.0](../../../docs/standaard/documenten/drc/1.8.x/1.8.0/openapi.yaml) | 0 |
|  | [Notificaties API 1.1.0](../../../docs/standaard/notificaties/nrc/1.1.0/openapi.yaml) | 0 |
|  | [Zaken API 1.8.0](../../../docs/standaard/zaken/zrc/1.8.x/1.8.0/openapi.yaml) | [1](adr-output-summary-details/api-06-error-04.md) |

## Unieke warnings

| Regel | Aantal | Verschillende meldingsteksten | Voorbeeld |
|---|---:|---:|---|
| nlgov:schema-camel-case | 150 | 150 | Schema name should be UpperCamelCase in #/components/schemas/zrcAutorisatie |
| nlgov:servers-use-https | 3 | 1 | Server URL /api/v1 "/api/v1" must match the pattern "^https://.*". |
| **Totaal** | **153** | **151** | |

De volledige meldingsteksten en paden staan in het bronbestand.
