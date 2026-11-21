# Restaurant Reservation Platform (Phase 1)

A Django and PostgreSQL restaurant reservation web application for location browsing, guest booking, customer auth, and model validation.

## Setup
1. Install dependencies: python3 -m pip install -r requirements.txt
2. Copy .env.example to .env and configure DJANGO_SECRET_KEY, DB_NAME, DB_USER, DB_PASSWORD, DB_HOST, DB_PORT
3. Run: python3 manage.py migrate && python3 manage.py check && python3 manage.py runserver

## Tests
- HTTP & form tests: python3 manage.py test restaurant_app
- Constraint tests: PYTHONPATH=. python3 restaurant_app/test_constraints.py

## Phase 1 Scope
- In scope: Guest booking, confirmation, auth, PostgreSQL persistence, and booking/staffing validation.
- Out of scope (N/A): Horizontal scaling, API pagination/CORS/rate-limiting, payments/SMS/subscriptions, and expansion testing.
