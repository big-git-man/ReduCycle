# ReduCycle

ReduCycle is a free public portfolio project for responsible electronic-device decisions and beginner-friendly technology education. Its core idea is **understand it, reuse it, repair it, recycle it**.

## Architecture

ReduCycle is now structured as a deployable service foundation:

- `frontend/` is a Vite, React and TypeScript application. It calls the API for device knowledge and transparent recommendations, and uses React Three Fiber for the generic interactive Technology Lab.
- `backend/` is a FastAPI application with SQLAlchemy models for devices, courses, lessons, quizzes, 3D model metadata, locations and privacy-minimised analytics events.
- PostgreSQL is the production database configured through `docker-compose.yml`; SQLite is the zero-configuration local default.
- `data/` contains a reproducible validation step that rejects unsourced or invalid e-waste observations.

## Current build

The legacy root static site remains available for GitHub Pages. The production application is the `frontend/` + `backend/` service and includes:

- A responsive public homepage and clear product navigation.
- A safety-first recycle decision guide with reuse, pass-on, recycling and special-handling pathways.
- A live, source-linked location search using OpenStreetMap Nominatim and Overpass records. Results are explicitly not treated as proof that a facility accepts a selected item.
- Five learning-path starters with interactive quick checks and browser-local guest progress.
- An accessible, interactive conceptual Technology Lab with component selection, exploded and isolate modes, text alternatives, and a component quiz. The generic model is original rather than a redistributed branded asset.
- A sourced Global E-waste Monitor 2024 trend visualisation which labels the published 2030 estimate as a projection.
- Privacy-conscious, browser-local event instrumentation with no identifiers or third-party analytics service.

## Run locally

### Docker

```bash
docker compose up --build
```

The API is then available at `http://localhost:8000/docs`; configure the frontend with `npm run dev` from `frontend/`.

### Development

```bash
python3 -m venv .venv
.venv/bin/pip install -r backend/requirements.txt pytest
PYTHONPATH=backend .venv/bin/pytest backend/tests -q
cd frontend && npm install && npm run dev
```

## Architecture and deliberate limitations

The legacy root static site is retained for compatibility. The service implementation is documented in `docs/architecture.md` and exposes versioned API resources from FastAPI. API keys and admin authorization remain server-side environment configuration.

The location search intentionally does **not** manufacture a ReduCycle directory or infer accepted items. It searches live OpenStreetMap categories and links every displayed result to its OpenStreetMap source record; users must confirm acceptance, hours and safety requirements directly with the service.

The Technology Lab uses an accessible conceptual component model rather than a copied third-party GLB/glTF asset. Future external assets must include attribution, licence, modification permission, model version, component metadata, performance review and a text alternative.

## Deployment

Deploy the repository root as a static site. The included `CNAME`, `robots.txt`, and `sitemap.xml` retain the intended public hostname. Configure the `reducycle.net` DNS and hosting provider outside this repository; no deployment credentials are stored here.

## Future work

1. Add a reviewed, source-backed recycling-location database and API.
2. Add documented, licensed e-waste datasets and visualization pipelines.
3. Add real course content, inclusive lesson testing, and an opt-in server-side progress model.
4. Add licensed, compressed GLB models behind capability detection, with accessible 2D fallbacks.
5. Document API, data, ML, deployment, and contribution policies under `docs/` as those systems are introduced.

## Licence

MIT.
