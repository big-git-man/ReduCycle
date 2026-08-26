# API

The FastAPI service is implemented in `backend/app/main.py`; interactive OpenAPI documentation is served at `/docs` when the API is running.

| Method | Route | Purpose |
| --- | --- | --- |
| `GET` | `/health` | Service health check. |
| `GET` | `/api/devices` | List device guidance records. |
| `GET` | `/api/devices/{slug}` | Retrieve one device record. |
| `GET` | `/api/locations?city=&item=&category=&latitude=&longitude=&distance=` | Search source-backed active records, optionally sorted and filtered by great-circle distance. |
| `GET` | `/api/courses` | List learning paths. |
| `GET` | `/api/models/3d` | List model and component metadata, including source and licence. |
| `POST` | `/api/recommend` | Validate a device decision input and return a transparent rule-based pathway. |
| `POST` | `/api/analytics/events` | Receive minimized, consent-aware product events. |
| `POST` | `/api/admin/locations` | Create a location; requires server-side `X-Admin-Token`. |
| `PATCH` | `/api/admin/locations/{id}` | Update location fields or active state; requires admin authorization. |
| `POST` | `/api/admin/locations/{id}/verifications` | Record a source-backed verification; requires admin authorization. |

All future write endpoints require input validation, rate limiting, structured errors, and appropriate authorization. Admin maintenance endpoints must never be exposed by a client-side secret.
