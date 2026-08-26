# Deployment

The project currently deploys as a static site. Publish the repository root, preserve `CNAME` for the intended custom domain, and enable HTTPS at the host. `robots.txt` and `sitemap.xml` are included for public indexing.

Before a backend is added, configure all credentials as host-side environment variables and maintain separate preview/production configurations. Do not commit environment files or deployment credentials.

The `reducycle.net` DNS configuration and hosting-account access are external operational concerns and cannot be changed by this repository alone.
