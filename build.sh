#!/usr/bin/env bash
set -o errexit

pip install -r requirements.txt
python manage.py collectstatic --no-input
migration_database_url="${DATABASE_URL_MIGRATIONS:-$DATABASE_URL}"
DATABASE_URL="$migration_database_url" python manage.py migrate --no-input
