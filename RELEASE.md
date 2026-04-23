# RELEASE DAY TL;DR

One-page operator runbook for production release.

Detailed docs:
- `docs/release-check-pack.md`
- `docs/release-smoke-commands.md`
- `docs/console-release-runbook.md`
- `docs/release-command-center.md`

## 1) Pre-release (must be green)

Run:

```bash
npm run ops:release-drill
npm run release:check
npm --prefix functions run build
```

Must be true:
- no P0/P1 open defects,
- mobile smoke completed on real Android + iPhone,
- production env values are finalized.

## 2) Deploy order (strict)

1. Firestore rules/indexes (if changed)
2. Functions
3. Hosting/web
4. Android internal track
5. iOS TestFlight/internal

## 3) First 15-60 min smoke

Use production-like test account:
1. Open app and pass onboarding/settings save.
2. Contact verify send + verify.
3. Test email flow.
4. Open paywall.
5. Click purchase CTA (sandbox).
6. Click restore (sandbox).
7. Check audit filters (All/Server/Health fixes/Failures).

Required audit actions present:
- `subscription.paywall_viewed`
- `subscription.cta_clicked`
- `subscription.restore_clicked`
- `subscription.purchase_started`

## 4) 24h monitoring focus

Track:
- `callableErrors`
- `deadLetters.callable`
- `deadLetters.scheduler`
- `appCheck.present`
- `appCheck.missing`
- `appCheck.rejected`
- `cleanup.auditLogs.errors`
- `cleanup.checkins.errors`
- `cleanup.idempotencyLocks.errors`

## 5) Rollback trigger

Rollback if severe degradation is sustained.

Order:
1. Relax App Check: `REQUIRE_APPCHECK=0`, lower `APPCHECK_ENFORCE_PERCENT`
2. Redeploy Functions
3. Revert latest deploy artifact if needed
4. Monitor until baseline

## 6) Close release

Release is complete when:
- smoke is green,
- metrics are stable,
- no unresolved critical incidents,
- evidence attached to release ticket.
