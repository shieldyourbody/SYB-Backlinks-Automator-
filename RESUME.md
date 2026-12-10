# RESUME — Redesign Backlinks App for researched, relationship-first outreach (SO-13699)

**Prepared**: 2026-12-04T18:25:00
**Working dir**: C:\Users\VICKY\Desktop\SYB-Posts\Marketing\Backlinks-Gen
**Branch**: main
**Last commit**: c849b64 Merge pull request #10 from vkhati83-bit/fix/recipient-validation
**Session mode**: monkey (plain-English explanations) was active at prep time

## Task
Jira SO-13699, "[SEO] Upgrade Backlinks App to be more intelligent, rather than bulk emailing".
Vicky wants roughly 30 heavily researched emails a month aimed at real relationships with people
whose views align with SYB, instead of the current bulk pipeline. A second, now-urgent thread
opened mid-session: 8 unanswered AWS spam-complaint reports against the outreach that was running.

## Done
- Killed all outbound email on production. `safety_mode` live -> `test`, `autopilot_enabled` true ->
  `false`, `daily_send_limit` 9999 -> `0`. Settings table, no deploy needed.
- Linked the repo to Railway project `syb-backlinks-gen` (service `api`, env `production`).
- Established real numbers: 2,989 sent, 8 AWS complaints (~0.27%), 1 free link ever out of 668
  inbox messages. The 574 figure in OUTAGE-FIX-LOG.md is stale.
- Found `RESEND_API_KEY` is send-only, so account health is invisible. Verified by 401 from
  `GET /domains`.
- Consulted Fable twice. It endorsed approach C and added three requirements.
- Vicky chose approach C and settled the target universe. Vicky asked R for full Resend access.
- Drafted the 91-word message to R about AWS plus the creds ask. Not yet posted anywhere.

**See also:** [[resume-2026-12-04-mental-model]], [[resume-2026-12-04-deliverability]]

## In-flight
- Waiting on peer session `backlinks-viewer` for the full text of the 8 AWS reports (case IDs,
  deadlines, whether a reply is demanded, escalation language). Request sent, may be held for that
  session's approval.
- Waiting on R for full Resend access or a dashboard login.
- Design doc not started. Approach is chosen but the doc itself is unwritten.

## Next action
Write the design doc to `docs/superpowers/specs/2026-12-04-intelligent-outreach-design.md`,
then run the superpowers builder check on it before showing Vicky, then get his approval.
Blocked only on the success-criteria question below, which shapes goals and anti-goals.

## Blockers / open questions
1. **Unanswered, asked twice:** what counts as success? If 30 researched emails a month produce
   4 or 5 real conversations and zero links in a quarter, is that a win or a waste? Fable argues
   the plan needs a much lower link expectation baked in.
2. The 8 AWS reports are open and unanswered. Nobody has read them.
3. Resend account health is unknowable until R provides access.
4. 2 emails sit in `approved` status. Under test mode they would deliver to Vicky and burn those
   prospects. Vicky has not said whether to flip them back to `pending_review`.
5. Where the drafted message to R should go. Posting it as a comment on SO-13699 was offered,
   not confirmed.

## Mental model
- The unit of work changes from a **domain** to a **person**. You cannot have a relationship with
  `info@`, which is most of what the current scrapers produce.
- The gate test is binary: one specific true sentence that would be false for every other prospect.
  No sentence, no email.
- Lower volume does NOT fix the complaint rate. At 30/month a single complaint is 3.3%, about
  thirty times worse per incident than at the old volume.
- Complaints clustered on the blue light glasses and children's EMF templates. The research
  database pitch drew far fewer, so the honest pitch is also the safe one.
- Fable's framing: C is staging toward B. Do not over-invest in classifier precision, spend that
  effort on roster curation instead.

**See also:** [[resume-2026-12-04-mental-model]]

## Files touched
Read only this session, nothing in the repo was edited:
- `app/src/workers/autopilot.worker.ts` — daily cron, 30+30+30 prospecting, up to 50 drafts
- `app/src/workers/email-sender.worker.ts` — send path, approval check
- `app/src/workers/followup.worker.ts` — `checkDueFollowups()` is never scheduled
- `app/src/services/resend.service.ts:68` — single send chokepoint
- `app/src/config/env.ts:64` — `getEmailRecipient()`, reads `safety_mode` from the DB
- `app/src/db/repositories/settings.repository.ts` — settings defaults
- `docs/APP_ARCHITECTURE.md`, `docs/HOW_IT_WORKS.md` — pipeline design
- Deleted `app/NOW()`, a zero-byte file created by a shell redirect accident

## Background state
- Running processes: no project-specific servers. Several unrelated `node.exe` processes belong to
  the Claude Code harness, do not kill them.
- Dev servers: none started this session.
- Uncommitted changes: none of mine. Four untracked files predate this session:
  `IMPLEMENTATION_LOG_2026-02-16.md`, `OUTAGE-FIX-LOG.md`, `docs/plans/2026-02-23-features.md`,
  `scripts/find_ready.py`.
- Production state is CHANGED and deliberately so. Outbound email is off. Revert SQL is in the
  deliverability spoke. Do not revert until the AWS exposure is resolved.

## Available spokes
- [[resume-2026-12-04-mental-model]] — approach comparison, target universe, both Fable reads, the six design-doc requirements
- [[resume-2026-12-04-deliverability]] — the 8 AWS reports with uids, the kill switch and its revert SQL, why Resend is blind

## How to resume
Type "resume". The resume phase reads this hub and lists the spokes. Ask for a spoke by name to
load its detail.
