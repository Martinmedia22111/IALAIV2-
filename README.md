# Demumu

Demumu is a safety check-in app (PWA + Capacitor mobile shell) with Firebase backend.

## Production Features

- Check-in timer with grace period and snooze.
- Emergency-contact alerts via Firebase Functions + Resend.
- Push notifications (FCM) and local reminders.
- Account export/delete.
- Contact-email verification flow.
- Optional PIN lock.
- RU/EN localization.
- Audit log with filters, search, and JSON export.
- System health panel in settings.

## Tech Stack

- React + TypeScript + Vite
- Firebase Auth / Firestore / Functions / Messaging
- Capacitor (Android + iOS projects)
- Vitest + Playwright

## Quick Start

1. Install dependencies:
   - `npm ci --legacy-peer-deps`
2. Configure environment:
   - copy `.env.example` to `.env`
   - fill all `VITE_FIREBASE_*` values
3. Run app:
   - `npm run dev`

## Quality Gates

- Lint: `npm run lint`
- Unit tests: `npm run test:run`
- E2E: `npm run test:e2e`
- Release dry-run (no E2E): `npm run ops:release-drill`
- Full release check: `npm run release:check`
- Functions build: `npm --prefix functions run build`

## Mobile Build (Capacitor)

- Add platforms (already initialized in this repo):
  - `npm run cap:add:android`
  - `npm run cap:add:ios`
- Sync web assets:
  - `npm run cap:sync`
  - `npm run cap:sync:android`
  - `npm run cap:sync:ios`
- Open native projects:
  - `npm run cap:open:android`
  - `npm run cap:open:ios`
- Build native:
  - `npm run cap:build:android`
  - `npm run cap:build:ios`

## Deploy

- CI verify workflow: `.github/workflows/ci.yml`
- Deploy workflow: `.github/workflows/deploy.yml`

Required GitHub Secrets:

- `FIREBASE_TOKEN`
- `FIREBASE_PROJECT_ID`
- `RESEND_API_KEY`
- `RESEND_FROM`

## Store Release Docs

- `RELEASE.md`
- `docs/release-check-pack.md`
- `docs/release-smoke-commands.md`
- `docs/console-release-runbook.md`
- `docs/app-check-rollout.md`
- `docs/audit-operations.md`
- `docs/operator-troubleshooting-quick-map.md`
- `docs/subscription-conversion-report.md`
- `docs/mobile-smoke-matrix.md`
- `docs/release-command-center.md`
- `docs/store-release-checklist.md`
- `docs/store-listing-template.md`
- `docs/privacy-data-safety.md`

### App Check rollout envs (Functions)

- `REQUIRE_APPCHECK=1` - full strict mode.
- `APPCHECK_ENFORCE_PERCENT=0..100` - gradual strict enforcement by uid bucket.
- `APPCHECK_BYPASS_UIDS=uid1,uid2` - temporary break-glass bypass list.

### Subscription envs (Client)

- `VITE_SUBSCRIPTION_REQUIRED=1` - require active subscription to use app flows.
- `VITE_SUBSCRIPTION_TRIAL_DAYS=5` - free trial window before paywall enforcement.
- `VITE_SUBSCRIPTION_PAYWALL_VARIANT=a|b` - paywall copy variant for A/B messaging.
- `VITE_REVENUECAT_ANDROID_API_KEY` / `VITE_REVENUECAT_IOS_API_KEY` - RevenueCat public SDK keys.
- `VITE_REVENUECAT_ENTITLEMENT_ID=pro` - entitlement id to treat as active.
- `VITE_SUBSCRIPTION_WEB_CHECKOUT_URL` - optional web fallback checkout link.
