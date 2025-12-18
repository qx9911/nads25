#!/bin/sh
set -e

echo "Starting NADS25 backend..."

exec gunicorn -b 0.0.0.0:5000 wsgi:app
