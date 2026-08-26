# ReduCycle

ReduCycle is a free public portfolio project for responsible electronic-device decisions and beginner-friendly technology education. Its core idea is **understand it, reuse it, repair it, recycle it**.

## Current build

This repository is a deliberately lightweight, dependency-free static web application, suitable for GitHub Pages or any static host. It includes:

- A responsive public homepage and clear product navigation.
- A safety-first recycle decision guide with reuse, pass-on, recycling and special-handling pathways.
- A transparent location-search handoff: no facility is represented as verified until a sourced directory record exists.
- Five learning-path starters with interactive quick checks and browser-local guest progress.
- An accessible, conceptual 3D Technology Lab fallback that lets learners select laptop components and read the same content without visual interaction.
- Privacy-conscious, browser-local event instrumentation with no identifiers or third-party analytics service.

## Run locally

Any static web server works. For example:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.

## Architecture and deliberate limitations

The existing project is a static site, so this increment keeps the deployment surface small instead of introducing an unhosted API/database. `index.html` contains semantic page structure, `app.css` contains responsive styling, and `app.js` owns progressive client-side interactions.

The location directory intentionally contains **no invented locations**. A production directory needs a source-backed data store with fields for facility type, accepted items, source URL, verification date, active state, and contact details. Likewise, the data-explorer section intentionally does not publish numerical claims until a documented dataset is included.

The Technology Lab uses an accessible 2D conceptual fallback rather than a copied third-party 3D asset. Future GLB/glTF assets must include attribution, licence, modification permission, model version, component metadata, and a text alternative.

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
