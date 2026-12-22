# Tomato Restaurant

A Django website for a restaurant, with pages for the menu, reservations, gallery, contact information, online shop, customer accounts, and a blog. The project uses PostgreSQL for its database and includes a Docker Compose setup for local development.

## Features

- Restaurant home, menu, about, reservation, gallery, and contact pages
- Shop menu with meal details and customer ratings
- User registration, login, and account pages
- Blog posts and comments
- Django admin for managing site content

## Requirements

- Python 3.12 or newer
- PostgreSQL 16 (or Docker with the Compose plugin)

## Run with Docker Compose

1. Copy the environment template:

   ```sh
   cp .env.dist .env
   ```

2. Update the values in `.env`. Use a long, private `SECRET_KEY`; ensure the PostgreSQL values match those in `docker-compose.yml`.

3. Start the application:

   ```sh
   docker compose up --build
   ```

Compose starts PostgreSQL, waits for it to become healthy, applies Django migrations, and runs the development server. Open [http://localhost:8000](http://localhost:8000). Stop the services with `Ctrl+C`; use `docker compose down` to stop and remove the containers. The database is kept in the `postgres_data` volume.

## Run locally

1. Create and activate a virtual environment:

   ```sh
   python -m venv .venv
   source .venv/bin/activate
   ```

   On Windows PowerShell, activate it with `\.venv\Scripts\Activate.ps1`.

2. Install dependencies and configure the environment:

   ```sh
   pip install -r requirements.txt
   cp .env.dist .env
   ```

3. Edit `.env` with your PostgreSQL database name, username, password, and host. For a local PostgreSQL server, set `DB_HOST=localhost`.

4. Create the database in PostgreSQL, then migrate and start Django:

   ```sh
   python manage.py migrate
   python manage.py runserver
   ```

Visit [http://127.0.0.1:8000](http://127.0.0.1:8000). To access the admin at `/admin/`, create an administrator account with `python manage.py createsuperuser`.

Without a `.env` file, Django uses a local SQLite database so the site and tests can run without PostgreSQL. With `.env` configured, set `DB_HOST` to your PostgreSQL host as described above.

## Run tests

After installing requirements, run the Django checks and test suite:

```sh
python manage.py check
python manage.py test
```

The tests use Django's isolated test database and cover reservations, contact form validation, account registration and login, shop ratings, and blog comments.

## Main routes

| Path | Page |
| --- | --- |
| `/` | Home |
| `/menu` | Restaurant menu |
| `/reservation` | Reservations |
| `/about` | About |
| `/gallery` | Gallery |
| `/contact` | Contact |
| `/shop/` | Shop |
| `/blog/` | Blog |
| `/user/` | Account |
| `/admin/` | Django administration |

## Project layout

- `TomatoRestaurant/` — Django project settings and top-level URLs
- `base/` — restaurant pages and shared content
- `shop/` — meals, meal details, and ratings
- `user/` — account and authentication views
- `blog/` — blog and comments
- `templates/` and `static/` — HTML templates and frontend assets

## Configuration

The application reads its configuration from `.env`:

| Variable | Purpose |
| --- | --- |
| `SECRET_KEY` | Django secret key |
| `DEBUG` | Enables or disables Django debug mode |
| `POSTGRES_DB` | PostgreSQL database name |
| `POSTGRES_USER` | PostgreSQL username |
| `POSTGRES_PASSWORD` | PostgreSQL password |
| `DB_HOST` | PostgreSQL host (`db` in Docker Compose) |

Do not commit `.env` or production secrets. Set `DEBUG=False` and configure an appropriate production deployment before exposing the site publicly.
