# Project Log: Restaurant Booking Platform (CS 360)

Stack: Django, PostgreSQL (Neon), Render, VS Code, GitHub
Scope: Phase 1 MVP
Last updated: Dec 1, 2026
Live URL: https://onrender.com
Admin URL: https://onrender.comadmin/

---

## COMPLETED

### Oct 22

- Django project and app setup
- PostgreSQL configured
- ER diagram and schema design
- Sample CSV data created
- Initial migration and Git repo

### Oct 27

- Permissions (header-based)
- API views and URL routing

### Oct 29

- Repo cleanup and .gitignore
- Models updated
  - consent, hours, staff notes
  - real ForeignKeys
- Migration 0002 applied
- Admin site rewritten
- Seed script rewritten, data reloaded
- Settings: time zone, email, login URLs
- Admin login created and verified

### Oct 30

- Project log created and committed
- Guest site built and committed
  - home page with location cards
  - booking form with location pre-selection
  - confirmation page
  - commit f5fd38e
- Customer authentication built
  - Sign In and Create Account views
- Confirmation email added (console backend)
- Dev server runs, system check clean

### Nov 30 (Deployment, Cloud Sync & Automated Testing)

- Pushed full project repo to GitHub (`Xwilliams1/Project`)
- Configured production settings
  - environment-driven SECRET_KEY, DEBUG,
    ALLOWED_HOSTS, CSRF_TRUSTED_ORIGINS
  - WhiteNoise static file storage
  - requirements.txt and .env.example added
- Deployed live web service on Render
  - https://onrender.com
- Migrated database to Neon (Serverless Postgres)
  - enabled SSL mode (`DB_SSLMODE=require`)
    in core_platform/settings.py (commit 11be0d2)
  - connected local VS Code (.env) and Render
    to shared Neon database
  - applied migrations and seeded all 5 restaurants,
    staff, customers, allergies, and bookings
- Enabled `rest_framework` in `INSTALLED_APPS`
  and updated `requirements.txt` (commit 9836fb4)
- Updated `test_constraints.py` Test 4 to use a
  dynamic future date (`date.today() + timedelta(days=9)`)
- Verified automated test suite & constraints
  - `manage.py check` passed (0 issues)
  - `manage.py test restaurant_app` passed (4/4)
  - `test_constraints.py` passed (4/4)

### Dec 1 (Operating Hours, Live Testing & SuperAdmin Setup)

- Updated restaurant operating hours in Neon PostgreSQL
  and synced `data/restaurants.csv` across all 5 locations:
  - Bistro Central (123 Albert St): 11:00 AM – 10:00 PM
  - Bistro Central (45 Boundary St): 11:00 AM – 10:00 PM
  - Rossi Osteria (Breakfast & Brunch): 7:00 AM – 3:00 PM
  - Verdant Kitchen (Breakfast & Brunch): 7:00 AM – 3:00 PM
  - Aura Dining (Lunch to Dinner): 12:00 PM – 11:00 PM
- Verified constraint tests still pass 4/4 with new hours
- Completed 2 separate end-to-end live reservation tests
  on Render (`https://onrender.combook/`)
  - confirmed bookings created without errors and persisted
    to Neon PostgreSQL
- Created production SuperAdmin account (`adminXavier`)
  in Neon PostgreSQL for `/admin/` booking management

---

## PHASE 2 / OUT OF PHASE 1 SCOPE

### Future Features (Phase 2)

- Staff booking dashboard (`/dashboard/`)
- Cancellation, modification, and reminder emails
- Guest "manage my booking" page
- Reporting page
- API pagination, CORS, and rate-limiting

---

## PROPOSAL DELIVERABLES (PHASE 1 STATUS)

1. Guest booking & confirmation
   Complete (live on Render; verified with live tests)

2. Customer authentication (Sign In / Sign Up)
   Complete (live on Render)

3. Customer/CRM & Admin management
   Complete (models, `/admin/` superuser & Neon persistence)

4. Email notifications
   Complete (console backend confirmation)

5. Multi-location support
   Complete (5 locations live; tailored brunch, all-day & dinner hours)

6. Booking & staffing validation
   Complete (4/4 constraint tests verified)

7. API framework & cloud deployment
   Complete (DRF enabled; GitHub + Render + Neon)

---

## ISSUES AND FIXES

### Oct 29

- .DS_Store still untracked
  Fix: .gitignore had stray spaces; rewrote it
- cat -A failed on macOS
  Fix: used cat -et
- Time zone typo "Austrailia"
  Fix: corrected to Australia/Brisbane
- New models.py not applied
  Fix: cleared file, repasted, verified
- admin.E108 on AllergyAdmin
  Fix: Allergy uses allergy_id; rewrote admin.py
- Seed script broke on new models
  Fix: rewrote to use ForeignKeys
- git log stuck on (END)
  Fix: pressed q (pager)

### Oct 30

- Log said guest site was done, but files did not exist
  Fix: created all files, verified with `git status`
  and `manage.py check`
- Log was too wide for VS Code
  Fix: rewrote as short bullet lines

### Nov 30

- Local VS Code pointed to 127.0.0.1 instead of Neon
  Fix: configured `.env` with Neon credentials and
  added `sslmode` option in `settings.py`
- `seed.py` failed with `ImproperlyConfigured` when
  run directly (imports above `django.setup()`)
  Fix: ran `run_ingestion()` via `manage.py shell`
  to populate Neon tables
- `test_constraints.py` Test 4 hardcoded `2026-12-01`
  triggered past-date error due to Brisbane timezone
  Fix: changed to `date.today() + timedelta(days=9)`
- `test_neondb` teardown held open by Neon pooler
  Fix: tests passed (4/4); use `--keepdb` when running
  against Neon

### Dec 1

- `data/restaurants.csv` lacked `opening_time`/`closing_time`
  columns and only listed 3 of the 5 venues
  Fix: updated `data/restaurants.csv` with all 5 venues
  and matching brunch, all-day, and dinner hours

---

## DESIGN DECISIONS

- Cancelled/no-show bookings don't block others
- Capacity checked per 2-hour window
- Added consent, hours, staff notes
- Allergies and staff use real ForeignKeys
- Menu/order/visit models skipped (out of scope)
- Email uses console backend (no real emails)
- Customer + Booking saved in one transaction
- Returning guests keep stored name; consent can only
  be opted in
- Confirmation page opens only in the browser that
  made the booking
- 5 restaurants loaded with concept-specific hours
  (matching hours for both Bistro Central branches,
  breakfast/brunch hours for Rossi Osteria & Verdant
  Kitchen, and lunch-to-dinner hours for Aura Dining)
- Shared Neon PostgreSQL instance used across local
  VS Code and live Render

---

## URLS

- Live Production (Render):
  - Public Site: https://onrender.com
  - Admin Back Office: https://onrender.comadmin/
- Local Development (`python3 manage.py runserver`):
  - Home: `http://127.0.0`
  - Booking form: `http://127.0.0book/`
  - Sign In / Sign Up: `http://127.0.0login/`
  - Admin: `http://127.0.0admin/`

---

## NEXT STEPS (PHASE 2)

1. Build staff booking dashboard (`/dashboard/`)
2. Add cancellation, modification, and reminder emails
3. Build guest "manage my booking" page
4. Build reporting page
