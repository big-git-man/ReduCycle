# API plan

No backend API is deployed with the current static build. These are proposed stable routes, not live endpoints:

| Method | Route | Purpose |
| --- | --- | --- |
| `GET` | `/api/devices` | List device guidance records. |
| `GET` | `/api/devices/{id}` | Retrieve one device record. |
| `GET` | `/api/locations/search` | Search source-backed, active location records. |
| `GET` | `/api/locations/{id}` | Retrieve one verified-location record. |
| `GET` | `/api/courses` | List learning paths. |
| `POST` | `/api/recommend` | Validate a device decision input and return a guidance pathway. |
| `POST` | `/api/analytics/events` | Receive minimized, consent-aware product events. |

All future write endpoints require input validation, rate limiting, structured errors, and appropriate authorization. Admin maintenance endpoints must never be exposed by a client-side secret.
