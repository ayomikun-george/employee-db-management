# Employee DB (scaffold)

Prerequisites

- Python 3.10+
- PostgreSQL running locally

Create virtual environment

```powershell
python -m venv venv
# On Windows PowerShell
venv\Scripts\Activate.ps1
```

Install dependencies

```powershell
pip install -r requirements.txt
```

Configure environment

```powershell
copy .env.example .env
# Edit .env and fill DATABASE_URL and SECRET_KEY
```

Run locally

```powershell
python run.py
# Visit http://127.0.0.1:5000
```

## Deployment (Render)

To deploy this application to Render:

1. **Push to GitHub** — Commit and push the repo to GitHub (ensure `migrations/` is committed).

2. **Create a Render Web Service** — Go to [render.com](https://render.com) → **New Web Service** → Connect your GitHub repo and select this project.

3. **Set Build Command:**

    ```
    pip install -r requirements.txt && flask db upgrade
    ```

4. **Set Start Command:**

    ```
    gunicorn run:app
    ```

5. **Provision a PostgreSQL Database** — In the Render dashboard, create a new **PostgreSQL** database instance (free tier available). Copy the **Internal Database URL**.

6. **Configure environment variables** — In the Web Service settings, add:
    - `DATABASE_URL` — paste the Internal Database URL from your PostgreSQL instance
    - `SECRET_KEY` — set to any secure random string

7. **Deploy** — Click **Deploy**. The `flask db upgrade` in the build command will automatically run migrations before the server starts.

> **Note:** The `flask db upgrade` in the build command ensures the database schema is always up to date before the server starts.

## Deployment (Railway)

To deploy this application to Railway:

1. **Push to GitHub** — Commit and push the repo to GitHub (ensure `migrations/` is committed).

2. **Create a Railway project** — Go to railway.com → **New Project** → **Deploy from GitHub repo** → select this repo.

3. **Provision a PostgreSQL database** — In the Railway project dashboard, click **+ New** → **Database** → **Add PostgreSQL**. Railway will automatically inject a `DATABASE_URL` environment variable into your service.

4. **Set environment variables** — In the service settings → **Variables**, add:
    - `DATABASE_URL` — if not auto-injected, copy the connection string from the PostgreSQL service
    - `SECRET_KEY` — set to any secure random string

5. **Deploy** — Railway will auto-detect the `railway.toml`. The build command installs dependencies, and the start command automatically runs `flask db upgrade` before starting Gunicorn.

6. **Get your URL** — Railway assigns a public URL under `*.up.railway.app`. Find it in the service **Settings → Domains**.

> **Note:** The `railway.toml` automatically runs migrations before the server starts on every deploy. No manual intervention needed.
