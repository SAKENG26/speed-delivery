#!/usr/bin/env bash
set -e
python scripts/seed_demo.py
uvicorn app.main:app --host 0.0.0.0 --port 8000
