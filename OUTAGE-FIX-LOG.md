# Backlinks Gen — Outage Fix Log

Outage: `backlinks-emails-flowing` DOWN since 2026-07-19 ~02:00 UTC. Diagnosed + fixed 2026-07-23.

## Root cause
Unhandled pg Pool `'error'` event (idle-conn ECONNRESET) → uncaught exception → process crash → Railway exhausted 3 restart retries → service dead for days.

## Fixes shipped (both merged to main + deployed to Railway `api`)
- **PR #9** `src/db/index.ts` — pool `.on('error')` handlers on all 3 pools. Process survives idle drops.
- **PR #10** `src/services/resend.service.ts` + `src/workers/email-sender.worker.ts` — `normalizeRecipient()` strips `mailto:`, hard-validates. Junk (`http://`, `smp://…onion`) → `permanent:true` → marked `rejected`, no retry loop, no failure-spam.
- Deploy `58638624` SUCCESS, /health 200.

## Verified true 2026-07-23 (checkable now)
- 3 stuck `approved` rows resolved on redeploy:
  - `7e4a8ff5` `mailto:info@eyesafe.com` → **sent** 12:24:33 UTC
  - `fc9b042c` `http://info@mdrt.org` → **rejected**
  - `27803786` `smp://…onion` → **rejected**
- emails table: 574 sent, 2 rejected, 0 stuck.
- Dead-man switch pinged on eyesafe send → monitor **green** today.

## HOLD ME TO THIS (not yet happened — verify after)
**2026-07-24 ~11:05 UTC:** autopilot cron fires (hour==11), queues up to cap=20 generation→send jobs from ready prospects.
- Check: `emails` sent count rises by ~20 vs today's 574.
- Check: `backlinks-emails-flowing` monitor stays green (fresh ping 2026-07-24).
- Check: Railway `api` logs show no crash, no "Invalid `to` field" spam.

If any of the 2026-07-24 checks fail → fix is incomplete, reopen.

### How to verify (from `app/`)
- DB: `node -e` with `pg` on `DATABASE_URL` (no SSL) — `SELECT status,count(*) FROM emails GROUP BY status`.
- Deploy/logs: `RAILWAY_API_TOKEN=<.env RAILWAY_TOKEN> railway logs --service api`.
- Monitor: Healthchecks.io `backlinks-emails-flowing`.
