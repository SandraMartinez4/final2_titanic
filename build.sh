#!/usr/bin/env bash
set -o errexit
pip install -r requirements.txt
python manage.py migrate --noinput || true
python manage.py collectstatic --noinput || true
