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

### Dec 1 (Hours, Static Images, Branch Naming, UI & Admin Polish)

- Updated restaurant operating hours & phone numbers in
  Neon PostgreSQL and synced `data/restaurants.csv` across
  all 5 locations:
  - Bistro Central - Brisbane (`+61731111111`): 11:00 AM – 10:00 PM
  - Bistro Central - West End (`+61732222222`): 11:00 AM – 10:00 PM
  - Rossi Osteria (`+61733333333`, Breakfast & Brunch): 7:00 AM – 3:00 PM
  - Verdant Kitchen (`+61734444444`, Breakfast & Brunch): 7:00 AM – 3:00 PM
  - Aura Dining (`+61735555555`, Lunch to Dinner): 12:00 PM – 11:00 PM
- Differentiated the two Bistro Central branch names in Neon
  PostgreSQL and `data/restaurants.csv` so guests can tell
  them apart easily (`Bistro Central - Brisbane` and
  `Bistro Central - West End`)
- Migrated location card images from external Unsplash URLs
  to local static assets in `restaurant_app/static/restaurant_app/images/`
  (`aura.jpg`, `bistro-albert.jpg`, `bistro-westend.jpg`,
  `rossi.jpg`, `verdant.jpg`) served via WhiteNoise
- Upgraded public UI layout, navigation, booking UX & palette in
  `style.css` (`?v=9`), `base.html`, `home.html`, `book.html`,
  and `site_views.py`:
  - equalized all location card heights (`align-items: stretch`),
    centered images (`object-position: center`) and card details,
    and aligned full-width bottom CTA buttons (`margin-top: auto`)
  - separated **Max Capacity** and **Hours** onto distinct lines
    on every location card
  - applied vibrant emerald (`#0f766e`) and warm amber (`#f59e0b`)
    hospitality color scheme, increased `.brand` font size (`1.85rem`),
    and kept `.hero .button` compact (`width: auto`)
  - simplified header navigation (`Homepage`, `Sign In`, `Create Account`)
    and updated hero heading/CTA to `Book a Reservation`
  - added dynamic **Open Hours** badge and time-picker `min`/`max`
    bounds on `/book/` plus large, highlighted validation error alerts (`.alert`)
- Customized Django Admin back office (`admin.py` & `templates/admin/base_site.html`):
  - added `Notes` (`short_notes`) column between `Guest Count` and `Status`
    in `BookingAdmin` plus `customer_notes` search support
  - narrowed left navigation sidebar and right filter sidebar for better
    table readability
- Verified constraint tests still pass 4/4 with new hours
- Completed end-to-end live guest reservation tests on Render
  (`https://onrender.combook/`)
  and verified persistence in Neon PostgreSQL & `/admin/`
- Created production SuperAdmin account (`adminXavier`)
  in Neon PostgreSQL for `/admin/` booking management
- Added `staticfiles/` to `.gitignore`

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
   Complete (models, `/admin/` superuser, Notes column & Neon persistence)

4. Email notifications
   Complete (console backend confirmation)

5. Multi-location support
   Complete (5 locations live; distinct branch names, photos, phones & hours)

6. Booking & staffing validation
   Complete (4/4 constraint tests verified; live Open Hours & highlighted alerts)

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
- Unclosed `{% block %}` tag in `home.html` caused 500 error
  Fix: restored complete `home.html` with closing `{% endblock %}`
- External Unsplash image URLs failed to load in browser
  Fix: replaced external URLs with 5 real local JPEG files
  in `restaurant_app/static/restaurant_app/images/`
- 4 of 5 local images failed to display after upload because
  they had `.jpeg` extensions instead of `.jpg`
  Fix: renamed `.jpeg` files to `.jpg` to match `home.html`
  `{% static %}` paths
- Both Bistro Central branches shared the exact same display
  name on the homepage and booking dropdown
  Fix: renamed to `Bistro Central - Brisbane` and
  `Bistro Central - West End` in Neon and `data/restaurants.csv`
- `Aura Dining` and `Verdant Kitchen` lacked phone numbers in Neon
  Fix: populated `+61734444444` and `+61735555555` in Neon
- Restaurant cards had uneven heights and left-aligned text
  Fix: updated `.cards` to `align-items: stretch`, centered
  images and card details, split Max Capacity and Hours onto
  separate lines, and set `.hero .button` to `width: auto` (`style.css?v=9`)
- Top nav bar had duplicate booking link and unclear "Locations" label
  Fix: renamed `Locations` to `Homepage`, removed duplicate nav
  link, and updated hero CTA to `Book a Reservation`
- Admin Bookings list lacked a visible guest notes column and had wide sidebars
  Fix: added `short_notes` (`Notes`) to `BookingAdmin` in `admin.py` and
  narrowed `#nav-sidebar` and `#changelist-filter` in `templates/admin/base_site.html`

---

## DESIGN DECISIONS

- Cancelled/no-show bookings don't block others
- Capacity checked per 2-hour window by party headcount (`guest_count`)
- Added consent, hours, staff notes
- Allergies and staff use real ForeignKeys
- Menu/order/visit models skipped (out of scope)
- Email uses console backend (no real emails)
- Customer + Booking saved in one transaction
- Guests can reserve directly without creating an account;
  returning registered guests get pre-filled profiles & history
- Confirmation page opens only in the browser that
  made the booking
- 5 restaurants loaded with concept-specific hours and
  distinct branch names (`Bistro Central - Brisbane` &
  `Bistro Central - West End` 11:00 AM–10:00 PM;
  `Rossi Osteria` & `Verdant Kitchen` 7:00 AM–3:00 PM;
  `Aura Dining` 12:00 PM–11:00 PM)
- Location card images bundled locally in static files
  (served via WhiteNoise) instead of external image URLs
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
