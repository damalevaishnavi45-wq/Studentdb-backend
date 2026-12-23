#!/usr/bin/env bash
set -e
pip install -r requirements.txt
export DJANGO_SETTINGS_MODULE=studentdb.settings_render
python manage.py collectstatic --noinput
