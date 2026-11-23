# TODO

## 2026-11-23 Zoom original-form correction

- [x] Compare the October and November renders, regenerate November in Excel, and verify geometry and values.
- [x] Prevent approximate substitutes, run84 regressions, deploy through CodePulse and replace both stored #307 PDF copies with backups.
- [ ] Restore Office 2021 activation on243 using the organization's recognized license and reachable activation service. Then rerun original-form rendering in the Agent desktop session.

## 2026-11-23 Zoom export failure fix

- [x] Reproduce the refused Excel stage and cleanup calls, isolate workbook/PDF, target only the owned process, and validate the Zoom web PDF path.
- [x] Run 23 focused regressions, the interactive243 rehearsal and Graphify. Deploy two files through CodePulse.
- [x] Verify #307 live PDF upload at08:41:51 and both documents in the Pyeongtaek print queue at08:42:48.

## 2026-11-13 upcoming invoice lookup

- [x] Verify current operating schedules and actual receipts for the user's upcoming-invoice question: nearest Nov20 (2 vendors), then Nov30 (4 vendors including quarterly DLP).
- No new implementation or reminder dispatch requested; no new action is pending from this lookup.

## 2026-11-13 approved EML dedupe release

- [x] Back up current operating collector/SQLite and preserve the newer operating collection baseline.
- [x] Add durable scoped content receipts and a process-safe collection lock; skip before attachment writes/crawling only after complete collection success.
- [x] Verify changed invoice content, purchase/regular paths, Zoom, partial failure retry, restart, simultaneous collectors and encoded sender names; 53 tests passed locally and against operating source.
- [x] Replay 12 actual EMLs with mocked side effects: 7 distinct contents/5 duplicate deliveries; verify all12 are skipped after restart.
- [x] Deploy at idle, seed7 content groups from12 independently verified prior-success originals, and verify184 business rows unchanged plus healthy105/243.
- [x] Update Graphify (3747 nodes/11129 edges/116 communities); generated graph/output artifacts remain outside the release commit.
- [ ] Observe the next naturally duplicated delivery's early-skip log; no deliberate financial replay or test mail required.
- Earlier early-mail proposals are fulfilled by this whole-message success design. Per-target optimization and the broader shared ERP reservation proposal are outside this approved release.

## 2026-11-13 EML fingerprint scope

- [x] Confirm decoded bodies match for all three sampled duplicate pairs despite changed raw EML/Message-ID.
- [ ] Add early canonical EML fingerprints excluding delivery headers and MIME serialization differences; retain semantic body content, document URLs/identifiers and every attachment.
- [ ] Skip only successfully collected matching messages; keep partial-failure retries, simultaneous-collection protection and the independent final ERP guard. Proposed, not deployed.

## 2026-11-13 early duplicate-mail proposal

- [x] Measure local hash/index lookup and durable insert overhead using synthetic data; keep results distinct from production measurements.
- [ ] Implement/test early identity checks for exact same attachments and provider-qualified document links, after current-source review. Preserve all targets in multi-invoice mail, failed-attempt retries and distinct invoices with similar subjects/amounts.
- [ ] Verify concurrent collection and restart semantics before claiming the duplicate-mail check is complete; retain the ERP final guard as an independent requirement.

## 2026-11-12 proposed acceptance cases

- [ ] Before a unified-guard release, test duplicate deliveries with different Message-IDs, renamed/manual-upload PDFs, different row IDs sharing one approval, simultaneous users, automatic/manual overlap, process restart and stale Agent callbacks.
- [ ] Confirm a completed invoice only reprints saved documents; an uncertain save never retries automatically; an explicitly confirmed unsaved attempt can retry; same-price/different-approval transactions remain distinct.
- [ ] Keep execution identity/history after a web-list deletion. Define explicit reversal/correction handling and separate non-tax billing identity before migration; do not invent backfilled ERP outcomes.
- Proposal only in this turn; no implementation or live test was started.

## 2026-11-12 shared duplicate-protection audit

- [x] Confirm real duplicate deliveries via read-only IMAP headers/attachment hashes; compare47purchase approvals and23recent Agent results.
- [x] Distinguish KT/Daou duplicate mail from292/293's two different Compuzone tax invoices.
- [ ] Check211.233.214.90 ->spam.f0.co.kr forwarding/relay transactions; common upstream Received IDs become two downstream deliveries. No forwarding rule was inspected or changed.
- [ ] Extend approval identity protection to manual upload and shared purchase/regular ERP dispatch, covering different rows/same approval, concurrent requests, repeat clicks and completed documents.
- [ ] Preserve output-only reprints, confirmed-unsaved retries, distinct same-price approvals and non-tax billing. Keep post-save-unknown requests blocked pending save confirmation.
- [ ] Retain durable source-message/target evidence with invoice records; current Message-ID history expires after72hours.
- Diagnosis only this turn. Existing financial cleanup remains human-owned; no forwarding configuration change is authorized by this audit.

## 2026-11-12 KT duplicate prevention

- [x] Verify original PDF identity and actual separate voucher PDFs for296–303; isolate the KT table-layout extraction gap.
- [x] Back up183-row current DB/source, implement KT electronic approval extraction and hold unknown/conflicting identities, run31 local/staged regressions and real8-document rehearsal.
- [x] Deploy only two backend files at idle; verify live duplicate matching, healthy server, exact243 bundle and unchanged183 business rows.
- [x] Respect user direction: existing duplicate cleanup belongs to humans. Do not restore the manually deleted297/299/301/302/303 or initiate financial cleanup/replay.
- [ ] On a future naturally repeated KT invoice, confirm duplicate collection exclusion or unknown-identity hold in logs; no test mail/ERP job is needed.

## 2026-11-12 SMTP certificate finding

- [x] Compare actual accounting STARTTLS behavior and strict certificate checks from105 without sending mail.
- [ ] Mail service certificate renewal/matching hostname verification remains required before enabling strict validation in accounting. Do not copy the accounting client's current non-validating behavior into the SSL VPN system to hide its error.
- [ ] No message acceptance/inbox delivery test was requested or performed in this comparison.

## 2026-11-12 purchase292 follow-up

- [x] Compare all three failure screenshots with original292 tax PDF/XML and reproduce compact-date truncation.
- [x] Back up105 source/SQLite, fix calendar-validated purchase date parsing and ERP save-rejection reporting, run65 local and65 staged operating regressions, deploy only two files.
- [x] After user's explicit no-existing-voucher confirmation, correct292 metadata to2026-11-10 and reset to waiting with audit log; other179 invoices unchanged. Verify243 natural update and ready server.
- [ ] Verify the next real #292 attempt yields a voucher and required outputs. No live ERP/print action was dispatched during this repair.
- [ ] Historical262: stored invoice_date2026-01-01 conflicts with original crawler XML2026-10-12; status is completed and no voucher PDF is attached in metadata. Inspect actual ERP voucher date before any data/action change. No conclusion about its actual ERP date yet.
- [ ] Retain separate portal35 maintenance/entry investigation from the preceding session; this release does not change portal maintenance configuration.

## 2026-11-12 portal entry maintenance follow-up

- [x] Confirm105 native/public health and distinguish the new notice from the earlier Song403.
- [x] Verify81 real tuy1120 setup requests now return200; confirm unauthenticated portal entry still requires an application session.
- [ ] Obtain35 per-application maintenance state and the failing launch/entry request reason; determine operator-set maintenance versus upstream failure before changing anything.
- [ ] Verify authenticated Song purchase-screen entry after the portal issue is resolved. Do not ask for another PC installation based on this notice.

## 2026-11-12 Song native identity correction

- [x] Trace actual tuy1120 setup403 and reproduce the native resolver's rejection of the space in the current Windows user name.
- [x] Back up the current runtime/DB, apply the narrow Agent-label fix and pass24 isolated local/server tests plus live readiness/data checks.
- [ ] Confirm Song refreshes the portal and reaches the purchase screen. Observe natural requests; do not forge browser identity or replay a business action.
- Previous server/Agent readiness was insufficient to validate the native portal identity path. The exact resolver regression now covers that gap.

## 2026-11-12 Song operating recovery

- [x] Analyze the supplied v2 snapshot and distinguish tray-Agent exit from recovery-EXE completion.
- [x] Audit and repair the exact new Windows identity's existing accounting ownership.
- [x] Reproduce and patch Korean installer-route rejection in both 105 validators; verify public downloads and retained access boundaries.
- [x] Confirm automatic installation completes for all three companies and fresh Song setup is ready with no missing checks (09:28-09:30).
- [ ] Confirm Song can enter the portal purchase screen after refresh; pending user reply. Keep the tray Agent running.

## 2026-11-12 Song v2 result-file recovery

- [x] Reproduce v1's LibraryOnly scope collision and correct the main entry.
- [x] Produce bootstrap JSON/log before PowerShell; detect child early exit, parse/import errors and denied primary result location.
- [x] Test the final compiled EXE through Windows PowerShell5.1, including Unicode/apostrophe paths; preserve helper/target/TLS guards.
- [x] Deliver separately named v2 EXE and instructions to the user's Desktop.
- [x] Receive Song's v2 JSON/log; they contain only startup, not completion. Live server diagnosis and recovery above supersede further EXE retries; portal acceptance remains pending.
- The optional question about the old window behavior is superseded by the reproducible entry bug; do not wait for that answer before supplying v2.

## 2026-11-12 approval lookup and Song recovery

- [x] Cross-check both images against #292/#293 and distinguish login failure from attachment/date/filter failure.
- [x] Verify user-completed password change with successful admpdm login and both exact order searches.
- [x] Back up live sources/SQLite; fix right-edge PDF clipping in order and amount renderers; pass local/server tests and inspect complete final pages.
- [x] Attach correct PDFs using normal guarded lookup; verify only approval metadata changed in two of180 invoices.
- [x] Analyze Song's JSON and provide the tested, current-user-specific standalone recovery EXE on the user's Desktop.
- [x] Receive Song's diagnostic/repair files and verify actual current bundle, fresh heartbeat, audited account binding and setup readiness through the subsequent live recovery above. EXE completion itself was not established.
- [ ] Improve mandatory-password-change detection/message in both groupware login paths; currently the old menu wait reports a generic timeout when authentication is blocked.
- [ ] Separately verify #292 invoice_date2026-01-11 against its original20261110 tax PDF before any date correction. No financial date was changed in this task.
- Existing order renderer still intentionally exports page1 only; this release fixes width and does not change that compatibility behavior for longer documents.

## 2026-11-11 Song portal connection

- [x] Confirm105/243 health and retained Song ownership; reproduce empty native identity from stale2026-11-02 heartbeat.
- [x] Verify existing-session binding resumes after a fresh heartbeat with operating-source isolated tests.
- [x] Inspect returned installer-start screenshot and confirm two successful Song-PC payload downloads; connection still absent16:25.
- [ ] Read the requested Song-PC diagnostic JSON, then verify restored heartbeat, exact current bundle and setup readiness.
- [ ] Diagnose local installation/launch failure from Song's JSON or usable remote control. Delivered read-only diagnostic is C:/Users/user/Desktop/송명학PC_회계연결진단.exe for forwarding; output belongs on Song's Desktop. Management ports time out; do not rebind an unrelated PC or replay financial work.

## 2026-11-11 duplicate tax document guard

- [x] Confirm294/295 same approval, same original CSBill target and separate_1/_2files.
- [x] Back up operating version/180-row DB; preserve all existing working behavior.
- [x] Add stable approval identity to serialized crawler registration and automatic ERP selection; hold unverifiable CSBill identity and preserve distinct same-price invoices.
- [x]37 local/server tests; copied real-data replay proves one insertion/one selected invoice with other178 rows preserved.
- [x] Deploy three source files, verify180 live rows unchanged,8492/3010healthy and243ready on8fd49413... bundle.
- [x] Refresh Graphify and record the existing operating invoice_db compatibility additions in source.
- [x] User screenshot confirms post-recovery regular list renders.
- [ ] Confirm whether294/295's extra ERP voucher was actually removed; a web-row deletion alone is insufficient. User question pending.
- [ ] Review historical same-approval pairs155/157 and194/195 against ERP correction history. Database status alone does not establish whether a duplicate voucher remains.
- Do not replay these invoices or erase their logs/PDFs to test the guard. Future records without an identifiable approval number still use existing path behavior, except CSBill automatic posting is held for review.

## 2026-11-11 runtime recovery

- [x] Identify missing8081 listener, WinError64 accept failure, Uvicorn loop-factory override and stale supervisor record.
- [x] Back up operating runtime files/task/consistent180-row DB; verify orphan provenance before reconciling its record.
- [x] Explicitly select Windows Selector; pin launched child immediately, allow180-second startup and recover a lost pinned listener without weakening identity checks.
- [x] Run six supervisor behavior cases and twelve certificate-validated HTTPS requests after interrupted TLS handshakes against the operating patched files.
- [x] Verify registered taskRunning, native/public200, installation-check readiness, unchanged other listeners and fresh ready243.
- [x] Confirm initial business-row preservation and distinguish naturally resumed294/295 ERP/output from maintenance actions; existing178 other rows unchanged.
- [x] Refresh Graphify and save a focused runtime release without generated caches/backups.
- [ ] User confirms authenticated portal rendering after refresh; browser API inspection is blocked by timeoutMs failure. Keep November10 visual-acceptance item open until observed.
- Follow-up for later runtime upgrades: rerun the Windows TLS fixture with installed Python/Uvicorn; preserve native guard and loopback-only listener.

## 2026-11-10 portal compatibility follow-up

- [x] Restore verified original app.js bytes and cache URL.
- [x] Move viewer navigation/hooks to separate viewer-navigation.js; retain restricted DB APIs and both tabs.
- [x] Run9 browser tests and20 Node tests; add a regression guard for the external portal source contract.
- [x] Deploy index/extension only with backup; verify unchanged native PID, Agent bundle and175 invoice rows.
- [ ] Observe successful authenticated portal entry after refresh, then both log/DB views. User confirmation is pending; computer-use native pipe is unavailable.
- If entry still fails, retain original app.js and inspect the actual portal adaptation failure with the35 owner; do not change authentication or suppress its protection.

## 2026-11-10 viewer integration

- [x] Back up operating frontend/backend and consistent175-invoice DB.
- [x] Add integrated log and DB tabs; retain old URL compatibility.
- [x] Allow authenticated accounts to read logs; restrict raw DB APIs and menu to rlckd9646.
- [x] Verify native portal identity hand-off, ordinary browser sessions, forged identity rejection, search/paging, safe gateway errors, expiry clearing, and narrow layout.
- [x] Deploy only seven source files; verify pinned backend restart, unchanged other listeners, unchanged invoice fingerprint and stored log count.
- [x] At09:45:40,243 Agent reports current bundle4fbe1ad342ab4578aeda07541b9c8c68c6fdfe632bafff8d1c266847e09a655e,ok=true,no failed checks.
- Release branch: codex/log-tab-20261110; focused source/tests/four session documents, generated graph artifacts excluded.
- Follow-up only if requested: authenticated portal visual confirmation; no browser connector was available for the operating session. Recent-job events retain the existing in-memory lifetime; persisted invoice logs remain available across restart.
- Separate prior SMTP/APT work remains pending and was not changed by this task.

## 2026-11-05 approved maintenance narration rollout

- [x] Back up operating program/config and174-row DB; retain original vendor suffix per user clarification.
- [x] Modify only the targeted maintenance wording before " - ";90 local/server fixture cases and129 operating regular payload comparisons pass.
- [x] Deploy only erp_runner.py, activate pinned runtime34356 and verify invoice data/other listeners unchanged.
- [x] Confirm243 Agent self-update to exact bundle5aaeae4d... and ready at09:03:37; deployment evidence saved. Future vouchers use new text, completed historical vouchers were not changed.

## 2026-11-04 noon scheduler repair (authorized and deployed)

- [x] Back up45 operating program files, SQLite, SMTP settings and send history.
- [x] Reproduce November/December misparse and before_start_date skip; correct all12months and supported timestamp/file date forms.
- [x] Replace repeated schema-repair reads with one read-only snapshot; retain report selection and improve repeated vendor matching.
- [x] Retry failed sends with daily/internal and per-vendor deduplication, serialized dispatch, persisted checkpoints and accurate primary-recipient/QUIT outcomes.
- [x]37 local/server tests; operating-data no-send rehearsal; Graphify updated.
- [x] Deploy only monitor, preserve174business records/other services, verify actual scheduler report13:23:40 and unchanged vendor ledger.
- [x] Observe later scheduler cycles: one daily send, no due errors, checkpoint13:25:53 and live sleeping scheduler13:26:31.

## 2026-11-02 Dongyang mail recovery

- [x] Confirm four Oct31 plus one Nov2 failures; back up running source, SQLite and mail state.
- [x] Install official signed WehagoPrint and WehagoAgent on105; confirm local8233 and native preview.
- [x] Diagnose connected-session Save-button deadlock with Python stack dump; bound wait and prevent duplicate save requests.
- [x] Identify genuine native PDFs saved under Documents/TX2A default names; add exact management-number/freshness/native-content recovery, preserving originals and existing destinations.
- [x]17local/server tests and staged real-PDF recovery/visual validation; deploy only handler, restart pinned backend13628, preserve168invoice rows and other listeners. Graphify refreshed.
- [x] Final collection restored284..288; native IDs/buyer numbers/Oct31/275000 verified, zero duplicates, failures cleared. Portal list verified.243claimed284.
- [x] #284ERP completed and both documents spooler-verified on평택 at11:34:24.
- [ ] Observe existing243batch35a6f7b0 for285..288 ERP/output completion; do not replay to test.
- [x] Record recovery outcome and remaining ERP/output observation; user Downloads preserved.

## 2026-10-30 convenience items 1 and 2

- [x] Back up running program/SQLite; display document PDF and print evidence, printer/time, and explicit failed-only retry with server revalidation.
- [x] Recognize won-prefixed labeled totals while preserving manual-review and matching guards;107 staged backend +16 browser tests passed.
- [x] Verify actual authenticated portal purchase list and #279 read-only status modal; preserve business records and main transport source.
- [ ] Re-run the12case historical benchmark once dedicated groupware login works. Current run stopped at login; no new percentage may be claimed.
- [ ] Observe Song Agent reconnect/update (last_seen12:00 before rollout).243/Kim/Hyeon verified ready; do not force-reset an absent user PC.
- [ ] Unapproved follow-ups only: bounded approval retries and actionable exception inbox. Do not implement until selected.

## 2026-10-29 mail-to-approval dispatch deployed

- [x] Connect successful new-purchase mail analysis to existing shared approval lookup, after persistence; isolate optional startup failures.
- [x] Verify existing PDF/in-flight guards, missing quotes, regular/duplicate exclusion, asynchronous failure/review, analysis-failure exclusion and next-record continuation;88 local/staged-server tests pass.
- [x] Back up source/SQLite, deploy worker.py only, verify pinned backend health and unchanged #279 attachment/business state.
- [ ] Observe next genuine collected purchase through approval completion/review; do not replay #279. Readiness details: output/mail_approval_20261029/verification.json.

## 2026-10-29 invoice 279 automatic lookup omission

- [x] Compare actual first attempt and retry logs against matching production source. #279 had no initial approval search; user retry found document181314/order28953656 in21seconds.
- [x] Add existing guarded approval dispatch after successful mail-driven purchase analysis. Isolate optional lookup errors from successful analysis; retain current PDF/in-flight guards and regular exclusion. Back up and test before deploying; no #279 business replay.

## 2026-10-28 thirty-day search and requester choice

- [x] User-approved30daywindow implemented inrealgroupwarequery,cheapfilter,finalvalidation and progress; preserve6drafters/entitychecks/order-firstpath.
- [x] Explicit radio selection plus 이 품의로 지정 with original links; openinglinks never submits; truncatedresults cannotbechosen; selecteddoc revalidatedserver-side.
- [x] Back upanddeploy6files;38testsand12casehistoricalretestpassed;243/Kim/Hyeon/Songupdatedandready.
- [ ] Wholeportalroot/accountingpage currentlyIIS502 despitehealthy105. Onceportalentryrecovers, verifylatestfeedback?v=20261028_3 inliveportal.35ownerboundary preserved; do not restartsharedservicesorforgeidentity.
- [ ] Currency-symbol/backslashlabeled-totalparser remainsunfixed;12/12candidate recovery doesnotmean12automaticlinks. Addnegativeparsingregressions andindependentnewcases beforeclaimingautomatic accuracy.

## 2026-10-28 follow-up from manual approval backtest

- [x] Evaluate all12current explicitly manually attached approval examples against stored PDF identity with historical first-attempt dates; record83.33%candidate recovery and0%automatic acceptance separately.
- [x] Diagnose both misses after scoring; verify database records and production matcher sources unchanged; add7backtest scoring/anchor tests.
- [ ] Correct labeled-total parsing for won-symbol/backslash amounts. Add positive fixtures from formats observed in12manual cases plus negative unit-price/account-number and conflicting-total cases; keep baseline results unchanged and label retest as tuned on the same cohort.
- [ ] Keep90manual review whenD1/D3bothappear; do not relax identity checks merely to raise automatic rate.
- [ ] Decide explicitly requested longer-period search for174(9days)and230(17days); maintain current7dayautomatic policy until a scope decision. Use fresh purchases as an independent validation cohort after parser changes.

## 2026-10-28 amount lookup implementation (supersedes proposal below)

- [x] Back up full current program/database before edits; deploy reviewed files after idle/hash checks.
- [x] Preserve order-first lookup, fallback by exact labeled body total,actual completed date within7days,company/site/vendor,verified drafter account.
- [x] User confirmed only current six 전산2파트 accounts; configure allowlist without name-only identity matching.
- [x] Ordinary-user retry and centered candidate selection; revalidation,search-id/fingerprint guards,atomic metadata writes,optional approval output preserved.
- [x]99 automated checks and full isolated-DB real groupware277 lookup/PDF association; production health/hashes/243routing/Agentupdates verified.
- [x] User login followed by live portal277detail: new retry/reason buttons,latest asset versions,centered 안내 dialog and optional-output state verified. Restored initial selection/list.
- [ ] Observe next genuine user-triggered purchase. No completed-invoice replay for testing.

## 2026-10-28 department / approval feedback rollout

- [x] Block missing required asset departments before purchase dispatch; centered modal, row/invoice hints, return focus, batch validation.
- [x] Show approval failure reasons to ordinary users; attachment `(order number)` / completion guidance, asynchronous updates, no repeated modal on each poll.
- [x] Preserve optional approval output, saved-document reuse,243 routing and requester printer/author.
- [x] Backup/deploy/restart pinned backend; verify live hashes, health and all four Agents ready with current bundle.
- [x]57 Python +7 browser +13 existing HTTP guard tests; Graphify refresh.
- [x] After user login, verified authenticated portal delivery and live ordinary-user centered failure dialog/banner on existing236; cleared selection and restored20rows. No business job submitted.
- [ ] Observe the next genuine purchase. Do not replay completed277/278 just to test validation.

## 2026-10-28 all-user243 rollout

- [x] Enable all named/login users including future accounts for shared purchase execution; preserve author/printer and no-fallback behavior.
- [x] Backup/deploy module and production wildcard config. Verify Song/Hyeon/Kim/reum routes to243 with fresh ready Agents.
- [x] Recover the exact pinned accounting runtime with missing listener; fix watchdog health endpoint without changing portal authentication/bridge.
- [x] Run59 Python and8 PowerShell regression checks; update Graphify.
- [ ] Observe a real user-triggered purchase after rollout; do not replay yesterday's completed277/278.
- [ ] Continue investigating Windows accept socket failure only if it recurs; guarded recovery handles the observed orphan state, but the underlying network event was not reproduced.

## 2026-10-27 purchase output correction (supersedes blockers below)

- [x] Make purchase approval attachment optional for output while preserving the three required accounting PDFs and missing-document visibility.
- [x] Verify automatic selected-printer queuing and one-click reuse without duplicate ERP; deploy backed-up105 module.
- [x] Confirm #2773/3 and #2784/4 print-queue acknowledgements; #278 department blocker is no longer current after its later successful user processing.
- [x] Confirm243/Hyeon updated and ready after deployment. Do not resubmit completed jobs.
- [ ] Physical paper receipt is not remotely verified. If still missing, inspect the Samsung device/queue first.
- [ ] Observe the next user-initiated missing-approval purchase under the deployed policy; fixture and production read-only selection checks passed, but no new print was generated for testing.

## 2026-10-27 v2 execution after actual TLS failure

- [x] Find/analyze16:32 repair report on Desktop; all23 Python imports pass, first repair stopped at verified HTTPS missingSKI error before Agent launch.
- [x] Reproduce strict TLS failure and verify Python3.11 HTTPS200; prepare/test/copy v2 ZIP without changing shared servers.
- [ ] Hyeon executes Desktop-delivered 현시훈_PC복구_v2.zip and returns the new repair_version2 JSON.
- [ ] Verify fresh105 Agent record and correct ownership/readiness. Original Agent-start failure and common portal502 are not fully explained or resolved by the repair-gate finding.

## 2026-10-27 execute targeted Hyeon repair

- [x] Prepare/test standalone repair and copy 현시훈_PC복구.zip to the current user's Desktop for forwarding.
- [ ] Hyeon executes AccountingWebRepair.exe on his PC and returns his Desktop AccountingWeb_Repair_*.json.
- [ ] Verify real import/HTTPS result and fresh105 Agent ownership/version/readiness; diagnose any remaining stage from recorded errors.
- [ ] Confirm portal recheck and printer/ERP prerequisites after enrollment. Do not mark recovered merely because the EXE was delivered or the process starts.

## 2026-10-27 actual Hyeon diagnostic follow-up

- [x] Receive/analyze Hyeon's16:18:41 report:254 files/registrations present, direct105 HTTPS reachable, Agent not running.
- [x] Check105: no fresh Hyeon registration; lastOct26 10:49:58/v250.
- [ ] Capture the actual selected Python, real imports/user-site and pip/startup failure metadata. Adjacent package-file absence alone is insufficient to establish the root cause.
- [ ] Repair the demonstrated local startup failure; require fresh254 heartbeat and readiness before declaring recovery.
- [ ] Keep common authenticated-portal502 investigation open separately.

## 2026-10-27 Hyeon recheck502 follow-up

- [x] Confirm common portal502 also occurs on Kim's connected PC and preserve current blank-screen fix.
- [x] Add and deploy bounded retries only for read-only setup status502/503/504;18 tests and normal live recheck pass.
- [ ] Obtain the diagnostic JSON generated on HYEON's Desktop, not this PC. User has been told the location and execution steps.
- [ ] Restore Hyeon's actual new Agent connection from that evidence; current .18 record is stillOct26/v250.
- [ ] Resolve the common gateway502 root cause. The frontend retry is resilience only;105 setup200 logs cannot locate the35 failure by themselves.


## 2026-10-27 14:56 portal blank-screen recovery

- [x] Identify actual script-load503, isolate the incompatible11:28 app.js change, and restore the purchase view.
- [x] Deploy response validation separately while retaining the portal-adapted app.js source;14 tests and live purchase/setup/printer/status checks pass.
- [x] Supersede the13:17 Storage Proxy handoff. That candidate is not the fix for this incident; no35 change is needed for the current recovery.
- [ ] Await Hyeon's actual replacement-PC diagnostic and verify its fresh Agent enrollment separately. Do not label that issue resolved from Kim's working PC.
- [ ] Investigate recurrent portal API503 separately if it continues: one setup-status warning occurred14:58:37 after the blank-screen repair. Do not reopen the fixed script-adaptation issue on this evidence alone.
- Next: monitor fresh portal status if the user reports recurrence; preserve request-helper source compatibility when planning subsequent releases.


## 2026-10-27 11:16 portal incident reopened

- [x] Reproduce/raw-HTML response parser defect; deploy static response validation with backup/hash guards and12 passingNode tests.
- [x] Provide tested read-only diagnosticEXE/ZIP for Hyeon's replacement laptop172.16.10.18. User will request execution; await its DesktopJSON result.
- [ ] Diagnose and restore Hyeon's Agent registration/connection from the actual result. Current record is old250/Oct26, and remote management ports are unavailable. Do not infer successful installation from download/execution alone.
- [ ] Obtain35 owner IIS502 substatus/Win32 error/time-taken around11:16-11:31; portal still intermittently502 while105/api/version responds200. No35 configuration change performed.
- [ ] Complete browser acceptance of the new cache-busted frontend once the portal loads, including stable status checks; then verify Hyeon setup readiness. Earlier10:52 UI recovery did not complete these checks.

## 2026-10-27 portal Agent repair and remaining portal-owner task

- [x] User authorized immediate fixes; implement verified-session Agent ownership while preserving separate accounting login.
- [x] Back up/deploy254; verify91 Python tests plus5 frontend checks, four254/exact/ready Agents, direct purchase screen, original243 routing/output ownership, unchanged financial states and healthy DB.
- [x] Prevent broken JavaScript from submitting login credentials into URL: form POST, submit disabled until handler registration, cache-busted frontend. Existing user password was not changed; user-controlled rotation is advisable after its observed URL exposure.
- [ ] Team lead managing172.16.19.35 must correct common portal runtime validation for applicationId it2-accounting-automation with registered basePath /accounting-automation. Preserve all other checks; inspect current source, back up and test. No35 management access or authority to message that person was supplied.
- [ ] After portal runtime repair, verify accounting password login actually reaches105, session header survives the portal envelope, setup resolves the user's private Agent, and the purchase screen/selected printer are correct. No actual business transaction is needed for this acceptance.
- [ ] Register/identify Hyeon's replacement laptop, verify its output readiness; only then close the remaining old121 redirect as previously authorized.

## 2026-10-27 public3010 completion and old-address cleanup

- [x] Confirm user-fixed205 accepts243 ->105:3010; redirect old121 address to3010 and recover243 automatically.
- [x] Back up/deploy253 canonical installer/default endpoint;68 tests pass locally/clean stage/server, full payload hash coverage verified, Graphify refreshed.
- [x] Verify four currently active Agents253/exact/ready on3010; shared purchase/regular executor243 and original output identity retained.163 financial states unchanged, SQLite/mail collection healthy, original UI byte-identical.
- [x] Close105:8081 externally by loopback-only backend binding and disabling its owned inbound allow rule.3010 remains healthy; its internal8081 dependency and unrelated8080 app preserved.
- [ ] Hyeon.18 Agent is offline on250/old121 endpoint. Observe its restart/update to253/3010 and output readiness. Old121 business tasks stay disabled;307 compatibility remains solely for remaining client transition.
- [ ] After that transition, stop/disable121 AccountingWeb-Migration-Bridge and verify8080 closed. User has already authorized this cleanup; preserve backups/data/SSH management.
- [ ] Observe next real user purchase/regular job through ERP/document/selected output device; no test voucher, historical replay or duplicate printing.

## 2026-10-27 confirmed243 firewall cause and public3010

- [x] Verify HTTPS3010 original-CA/healthy252, existing native-bridge frontend and underlying8081 backend; no service changes.
- [x] Query both FortiGates: Gimje243 matches enabled deny11 for3010/8081; normal .13 matches allow155;155 excludes243. HQ side accepts via117, return route exists. SSH management still22.
- [x] Inspect user-identified205: correctly enabled/accept/source243/TCP3010/before11, but destination object resolves172.16.10.105 instead of172.16.19.105. Paired lookups match205 only for10.105;19.105 still hits11.
- [ ] Correct205 destination reference to verified172.16.19.105/32 after authorization; preserve shared10.105 object and existing policies. Then test243 itself and align Agent endpoint to3010; require fresh252/exact hash/ready. No firewall change was made during diagnosis.
- [ ] Finish shared purchase/regular migration acceptance after243 reconnects; no historical invoice or print replay.

## 2026-10-26 actual105 backend acceptance

- [x] Obtain external SMTP RCPT250 on105; IMAP read-only login passes. Freeze121 at idle, seal final163-row snapshot, transfer/hash-check complete data, and activate105 public8081 with business workers alone.
- [x] Preserve original UI,121 recovery source/env/tasks/Startup links, existing account/output/printer ownership, and unrelated target8080 application. Old121 address now307 forwards directly to105; disable both old business tasks and former105 frontdoor.
- [x] Fix missing deploy Python in Agent update payload, deploy252 after backup, verify real package hash coverage and66 focused tests locally/on target; refresh Graphify.
- [x] Verify163 financial states/integrity/due-send dedup unchanged and natural new-server mail collection successful; three active personal Agents ready on exact252 bundle. Stop temporary capture/remove filter/restore firewall logging.
- [ ] Resolve243 ->105 TCP8081 timeout.19:15 NIC capture sees other three clients and no243 traffic; remote Chrome independently times out. Pending user firewall allow/deny policy match. Require fresh243252/exact bundle/ready before declaring shared purchase/regular processing accepted.
- [ ] Observe Hyeon's next normal Agent startup (pre-existing offline since10:49); preserve original output ownership and pre-existing printer mappings. Do not replay completed #267/#272/#275/#276 to test migration.
- [ ] After243 reconnects, finish read-only routing verification and observe the next genuine user purchase/regular work. Target backend retains Interactive Administrator/AtLogon startup; server login session remains an operational dependency.

## 2026-10-26 correct migration UI and retain working production

- [x] Remove unrequested custom preview and restore original application source/UI.
- [x] Serve105:8081 through a TLS forwarding-only service to existing121; preserve live data, request/client identity, source Agent URL and original printer/author ownership.
- [x] Confirm original root and all frontend assets exact; real login and20 purchase records render; current management PC setup ready.65 tests pass; Graphify refreshed after removing preview code.
- [x] Preserve121 source/config/backend/watchdog and target8080 unrelated app. Disable the copied target business backend and retain its163-row snapshot privately at future8082; no duplicate processing.
- [ ] Complete actual backend migration after external SMTP authorization and fresh private8082 acceptance. Adapt old phase scripts for current architecture/65 tests before executing any freeze/swap.
- [ ] Final-sync at idle, hand public8081 from frontdoor to the new backend, retain old source recovery files, then verify actual Agent/owner/printer/due/mail operation. Forwarding alone is not completed backend migration.

## 2026-10-22 shared purchase execution acceptance

- [x] Back up current operating source/config/DB/queue before implementation; validate backup integrity.
- [x] Enable only account tuy1120 on shared Agent 243; retain other users' routes and the original author/output destination.
- [x] Add shared-PC purchase timing, preserve task environment restoration/session cleanup, and block unreviewed post-save retries.
- [x] Pass 55 focused tests in working, focused-commit, and production staging; compile; deploy v250 with rollback copies and restored watchdog.
- [x] Confirmed updated 243/Song Agent bundle and ready state; real production routing and two unaffected users passed read-only checks.
- [ ] Observe the next genuinely new purchase through ERP save, voucher upload, report generation, and original-destination output. Do not use a previously saved/completed invoice as a test.
- [ ] Commit and push only this feature's source/docs/config delta; preserve existing unrelated dirty/deleted files.

## 2026-10-21 purchase expense report #272

- [x] Identify the current #272 report requests and correlate Agent done/upload events with later false timeout logs.
- [x] Reproduce the existing handler's 120-second HTTP 408 with a completed Agent job and nested report path, without production side effects.
- [x] Inspect the existing PDF in full and reproduce valid 2026-10-20 becoming 2026.01.00 in the expense date formatter.
- [x] After explicit user approval, fix current-request completion/path detection and calendar-valid date display while preserving unrelated output_set.py changes.
- [x] Pass 28 focused tests in the working tree and clean focused stage; pass 13 new tests on server, compile, and update Graphify.
- [x] Recover SSH using the existing management rule scoped to old/current work PCs; close the user's RDP connection; back up and deploy v1.0.249, restoring the watchdog.
- [x] Verify the target Agent's exact final bundle and regenerate #272 once through the real endpoint: HTTP 200 in 37.61 seconds, done job eddcbb1e-442e-4e03-b819-2815d0f94801.
- [x] Inspect the corrected native PDF in full and synchronize only its output-set copy: valid 2026.10.20 date, author 현시훈, 193,100 amount. No ERP replay/additional print was performed.
- [ ] Observe the next natural user-initiated expense generation; track the separate #272 ERP failure independently of this completed document fix.

## 2026-10-12 Daou date repair

- [x] Identify #259, reproduce the date parser failure from the real PDF, and correlate ERP failure with the false noon missing alert.
- [x] Confirm the original date visually and verify no grid/save phase was reached in the failed automatic job.
- [x] Check recent regular invoices and demonstrate correct received status on an in-memory repaired copy.
- [x] Obtain approval for the proposed implementation/deployment/recovery scope and the original 243 PC target.
- [x] Correct date token boundaries and require valid calendar dates; pass 12 focused tests locally/on server.
- [x] Back up production/SQLite/#259, deploy v1.0.248, restore the source-grounded date, and verify Daou due status is received.
- [x] Fix self-update installation-root handling, pass three focused tests plus PowerShell parsing, and isolate the current-PC Agent from the editable repository.
- [x] Submit one #259 retry `d91c7b9c-958f-4c17-8ff5-33e6fa4aeff1` to the chosen 243 Agent with Pyeongtaek output.
- [ ] Verify 243 reconnects on the final v1.0.248 bundle, then confirm that existing job completes ERP save, voucher PDF, and two-file output. Do not submit another retry.
- [ ] Confirm the next real vendor alert uses valid date evidence and does not repeat the false Daou request.

Updated: 2026-08-25

## P0 - Zoom expense-report generation failure

- [x] Identify Zoom `#212` as an Excel `PageSetup.PaperSize` COM failure rather than a queue dependency on Etech.
- [x] Continue export when the active printer driver rejects the A4 setter and normalize the resulting PDF to exact portrait A4.
- [x] Limit failed automatic Zoom retries to one attempt per 600 seconds while leaving manual requests immediate.
- [x] Pass 11 focused tests locally and on the operating server, then deploy to backend PID `7484` and update target Agent `DESKTOP-55LQ6BN-TEST`.
- [x] Complete live generation job `5064f4ad-67e8-48c3-82d3-9918e03c5f62` and visually verify the one-page A4 report.
- [x] Complete one Pyeongtaek output job `2477e07e-9807-4464-b091-330910d4302c` with the two required files and `2/2` spooler success.

## P0 - Gemini purchase-document analysis

- [x] Rotate the production Gemini API key without adding it to source or Git.
- [x] Migrate purchase analysis from `google-generativeai` to the maintained `google-genai` SDK.
- [x] Make the model configurable and set production to `gemini-3.7-flash`.
- [x] Use the Windows certificate store for Google API TLS validation on the operating server.
- [x] Pass 13 focused tests, SDK model lookup, live JSON generation, backend health, sole-listener, and scheduler-lock verification.
- [x] Compare three existing tax/quote pairs against the historical 2.5-era results; 3.7 matched all totals and corrected the `#159` package/order quantity ambiguity.
- [x] Copy Korean-named PDFs to ASCII temporary upload names inside `_ai_parse`, guarantee local/remote cleanup, and add success/failure regression tests.
- [x] Deploy the filename fix and run Korean-named `#208` through the exact production function without writing analysis back to the invoice DB.
- [ ] Add a deterministic non-zero discount-line case and define whether the discount is allocated across goods or retained as an explicit adjustment.
- [ ] Observe the next genuinely AI-required purchase document and confirm its persisted analysis model is `gemini-3.7-flash`.

## P0 - expense-report author identity

- [x] Correct `#206` and `#207` from `reum` to `구름`.
- [x] Regenerate and individually save both cash-disbursement PDFs.
- [x] Verify `작성자 구름`, one-page A4 rendering, and absence of `reum`.
- [x] Print both corrected reports to the mapped Pyeongtaek printer and verify `2/2` spooler submissions.
- [x] Implement backend authenticated-user ownership and regression tests so login IDs/display names resolve canonically and Agent IDs do not overwrite document authors.
- [x] Deploy the corrected source on 121 and verify server health/source hashes after restart.
- [x] Regenerate `#176`, `#179`, `#180`, and `#205`, verify canonical authors, preserve `#205`'s existing ERP error, and confirm four Pyeongtaek spooler submissions.

## P0 - cash-disbursement PDF layout

- [x] Identify the oversized `$A$1:$R$42` print area that included 22 empty rows and shrank the form.
- [x] Confirm the required output direction is portrait and deploy portrait A4 plus actual `$A$1:$R$20` print area to 121 and both generation Agents.
- [x] Regenerate `#176`, `#179`, and `#180`; verify one-page `595.20 x 841.68` portrait output and canonical authors.
- [x] Stop additional printing after the direction correction; final regeneration completed with `print_skipped=true`.

## P0 - duplicate noon regular-due email

- [x] Identify the second `[누락]` message as a stale copied backend sender; the canonical 121 message uses the correct server URL/current state.
- [x] Add an explicit-enable plus canonical-hostname guard and focused tests.
- [x] Deploy the guard to 121/Agent-distributed sources.
- [x] Trace same-host orphan workers (`3836`, `3748`), remove their inherited loopback listeners, and replace the obsolete startup link.
- [x] Deploy the cross-process sender lock and verify backend PID `9940` is the only 8080 listener and lock owner.
- [ ] Verify only one message arrives at the next 12:00 run.

## P0 — WEHAGO native PDF incident

- [x] Restore the target WEHAGO mail to retryable unread state and force live collection.
- [x] Keep the Duzon print runtime alive and wait for its delayed preview.
- [x] Detect the preview without scanning the Chrome UI tree.
- [x] Drive PDF and Save As through server-session Win32 controls.
- [x] Block Chrome/Skia web-page PDF fallback.
- [x] Deploy to operating server 1.0.228 and complete a live retry with zero failures.
- [x] Retrieve and compare the server PDF against the manual normal reference.
- [ ] Observe the next genuinely new WEHAGO mail to confirm the new-row path; the repaired duplicate/replacement path is already verified.

## P0 — repository consistency

- [x] Restore `web_v1/frontend` from verified current sources without reverting later UI behavior.
- [x] Restore `AccountingWebRequiredSetup.cs/.exe` from Git HEAD.
- [x] Include the verified current `web_v1/backend/zoom_billing.py`.
- [x] Confirm static import/serve dependencies and required installer artifacts.

## P1 — documentation and graph

- [x] Make current version and architecture authoritative in the root documentation.
- [x] Mark the ERP RFP as target-state procurement scope, not current implementation.
- [x] Record that U+ is active in current routing while older exclusion notes are historical.
- [x] Keep mojibake-heavy historical logs out of the current handoff path.
- [x] Configure supported Graphify exclusions and regenerate the active graph.

## P2 — verification and handoff

- [x] Run Python syntax checks for the affected backend/Agent/crawler entry modules.
- [x] Run frontend JavaScript syntax and DOM-reference checks.
- [x] Verify required frontend, installer, Zoom, version, and Graphify artifacts.
- [x] Review diffs and update all compact session documents.
- [x] Run live FastAPI restart/health, Agent update/queue, Excel generation/upload, output-set, printer, and spooler verification.
- [ ] Verify installer download and a controlled non-duplicating ERP GUI cycle when a safe test case is available.

## Remaining item acceptance condition

Remaining acceptance: confirm one regular-due message at the next real noon run, installer download, and one safe ERP GUI cycle. `/health`, regular-due lock ownership, Agent claims, Excel generation/upload, output-set completion, and Pyeongtaek spooler submission are live-verified.

## Repository integration

- [ ] Reconcile `codex/reconcile-state-20260812` with latest `origin/main` after confirming how the local WEB/Agent 1.0.228 line relates to the independently added `excel_voucher_web` line.
- [ ] Regenerate Graphify after that integration; do not carry either side's graph outputs across the merge without rebuilding.

## Executive PPT draft (2026-08-25)

- [x] Create a concise 14-slide PPTX covering the requested executive and operator topics.
- [x] Use actual mail, dashboard, history, quote-discount, DB, and error-log screenshots.
- [x] Calculate conservative time savings from a read-only 100-invoice operating snapshot and label assumptions clearly.
- [x] Estimate realistic external build and annual maintenance ranges using official 2026 applied-SW wage data.
- [x] Open the PPTX in PowerPoint, export all 14 slides at 1600x900, and visually inspect every slide.
- [ ] Replace the assumed per-case times with measured operator data after a short time study.
- [ ] Apply approved logo/brand colors and executive feedback in v0.2.

## Executive PPT revision v0.2 (2026-08-25)

- [x] Rebuild as a concise 12-slide executive narrative with one-line titles.
- [x] Capture clean mail, history, and quote screens without browser chrome.
- [x] Remove error-log/retry slides and emphasize ERP plus complete document-set output.
- [x] Add actual ERP voucher and cash-disbursement report evidence.
- [x] Add annual direct-labor saving and realistic external replacement-value ranges.
- [x] Reopen in PowerPoint, export all slides, and complete full-size visual QA.
- [ ] Replace planning-time assumptions after a measured operator time study.

## Executive PPT revision v0.3 (2026-08-25)

- [x] Exclude system waiting time and use one minute of operator hands-on time per case.
- [x] Apply 240 regular and 250 purchase cases per year.
- [x] Recalculate annual time saving to 217.7 hours and 96.4%.
- [x] Use the official 2026 minimum wage of KRW 10,320/hour.
- [x] Move external rebuild/maintenance estimates to a clearly separated appendix.
- [x] Render, visually inspect, and reopen all 13 slides in PowerPoint.
- [ ] Confirm the actual annual current-system operating cash cost for a final break-even judgment.

## Executive PPT revision v0.4 (2026-08-25)

- [x] Remove the duplicated slide-3 cost/time summary.
- [x] Merge the executive summary and system-flow concepts into `원클릭 회계처리`.
- [x] Shorten all slide titles to concise function or section names.
- [x] Reduce the deck to 12 slides without removing required feature, manual, time, cost, or external-build content.
- [x] Reopen and render all 12 slides in PowerPoint and verify every title remains on one line.

## Invoice #209 Compuzone diagnosis (2026-08-26)

- [x] Inspect invoice `#209` and both failed production job timelines without mutating production state.
- [x] Trace the `가지급금(업체)` vendor value from purchase payload through the management-item popup automation.
- [x] Separate the unverified vendor-selection defect from the terminal ERP PDF-output failure.
- [ ] Before retrying, check K-System for vouchers saved by either failed job to prevent duplicate posting.
- [x] On explicit fix approval, require row-scoped popup activation plus exact business-number result verification and propagate RD Viewer/print-dialog timeouts as immediate failures.
- [x] Review purchase-task verification and timing separately; preserve company/unit/date correctness checks while removing redundant scanning and synchronous progress noise.

## Invoice #209 purchase ERP safety/performance fix (2026-08-26)

- [x] Back up all directly modified source/version files with SHA-256 verification.
- [x] Add a purchase-only fast profile for ordinary operator PCs while preserving the 243-PC `regular_auto` profile.
- [x] Replace blind vendor-popup keyboard navigation with an exact business-number result match.
- [x] Make RD Viewer, print-dialog, and PDF-save failures fatal at their source.
- [x] Block direct retries after a post-save output failure until K-System is checked and the operator explicitly resets the invoice to waiting.
- [x] Add regression tests, compile changed Python files, run the full discovered `web_v1` test set, and update Graphify.
- [x] Deploy version `1.0.229`, restart the backend and local ERP Agent, then verify the production Agent bundle hash.
- [ ] Check K-System for already-saved #209 voucher(s) before any retry; do not use #209 as an unattended acceptance test.
- [ ] Observe one safe new purchase job and confirm the live vendor result grid is exposed by UI Automation as an exact business-number cell.

## Purchase fast-profile regression (2026-08-26)

- [x] Correlate the two post-deployment #209 jobs with Agent, client IP, K-System PID, and exact failure phase.
- [x] Confirm the first failure occurred immediately after the 회계일 click and the retry continued with a disconnected UIA wrapper.
- [x] Remove global fast input and critical-field verification skipping from interactive purchase tasks.
- [x] Add bounded K-System window/UIA reconnection after critical header transitions and fail before Ctrl+S if read-back cannot be restored.
- [x] Add regression tests for COM/UIA invalidation at 회계일 and management-popup entry.
- [x] Back up, verify, deploy 1.0.230, and confirm bundle hashes without replaying #209.
- [ ] Check K-System for any voucher created by the earlier pre-1.0.229 Ctrl+S attempt before resetting or retrying #209.
- [ ] Observe one safe new purchase case on an ordinary operator PC; confirm header read-back, exact vendor selection, and one-time document-set output.

## Invoice #209 vendor-popup restoration (2026-08-26)

- [x] Back up the 1.0.230 source/version files before modification.
- [x] Inspect the live K-System vendor popup and prove that result rows/cells are not available through UI Automation.
- [x] Remove the failed search-Edit click and exact-result UIA scan paths.
- [x] Restore the proven default-focus keyboard sequence while retaining stale-popup closing and header/save guards.
- [x] Disable purchase-only fast management timings while retaining fast menu navigation and leaving `regular_auto` unchanged.
- [x] Run invoice #209 directly to a hard pre-save stop; confirm rows 1/3/4 complete and row-4 `가지급금(업체)` visibly contains `컴퓨존` without sending Ctrl+S.
- [x] Deploy 1.0.231 with production backup/rollback, server tests, health, scheduler lock, listener, Agent version, and exact bundle-hash verification.
- [ ] Check K-System for vouchers from the older pre-1.0.229 Ctrl+S attempts before any #209 reset or retry.
- [ ] Observe the next safe new purchase case through one-time document-set output.

## Invoice #209 intermittent vendor hardening (2026-08-26)

- [x] Inspect the latest #209 and #211 production logs without replaying either invoice.
- [x] Apply the same bounded vendor selection retries to VAT and advance-payment rows.
- [x] Require popup closure plus actual visible management-value read-back before success.
- [x] Slow only the purchase row/popup/key transitions that were skipping focus; leave the 243-PC regular profile unchanged.
- [x] Rebuild ERP grid text from authoritative task rows and force a fresh purchase ERP session.
- [x] Extend purchase menu/new-form readiness waits for slow consecutive K-System launches.
- [x] Pass compilation, 13 tests, focused diff checks, Graphify update, and two consecutive direct #209 pre-save runs.
- [x] Deploy 1.0.232 with hash-pinned backup/rollback and verify server health, scheduler lock, listener, Agent readiness, version, and exact bundle hash.
- [ ] Check K-System for prior #209/#211 vouchers before any reset or retry.
- [ ] Observe one new safe purchase case through one-time document-set output.

## 송명학 PC 좌표/지연 보정 (2026-08-26)

- [x] 송명학 PC의 실제 다중 모니터 좌표와 DPI 구성을 운영 Agent heartbeat에서 확인한다.
- [x] ERP 고정좌표를 매 실행 갱신한 대상 모니터 작업영역 기준으로 계산한다.
- [x] 신규 전표 폼의 실제 회계단위 컨트롤을 기준으로 작은 자리별 편차를 보정한다.
- [x] 진행 로그 HTTP 전송을 ERP 키 입력/클릭 스레드에서 분리하고 느린/실패 HTTP 회귀 테스트를 추가한다.
- [x] 운영 1.0.234를 백업·해시검증·6개 테스트·헬스체크와 함께 배포한다.
- [ ] 송명학 PC에서 멈춘 1.0.233 Agent/K-System을 종료하고 Agent 1.0.234 재접속을 확인한다.
- [ ] K-System에서 #209 기존 저장 전표 유무를 확인한 뒤 claimed 큐와 invoice 상태를 안전하게 정리한다.
- [ ] 중복 위험이 없는 1건으로 실제 좌표 캔버스/앵커/거래처 입력/전표 PDF까지 최종 확인한다.

## Invoice #209 coordinate rollback and next repair (2026-08-27)

- [x] Stop the failed 1.0.236 #209 job before ERP save and leave the invoice in error.
- [x] Roll production and the Song operator Agent back to 1.0.235; verify version, bundle hash, health, and eight regression tests.
- [x] Restore the editable worktree to the exact 1.0.235 source hashes and rebuild Graphify.
- [ ] Implement 1.0.237 with account-unit-only live positioning and no form-wide coordinate offset.
- [ ] Use moderate field-specific pacing; require ERP read-back after account unit, slip unit, date, and each vendor management value.
- [ ] Add tests proving Song's account-unit X difference cannot move date, grid, or management coordinates and that a `Text` label cannot satisfy field verification.
- [ ] Perform no-click coordinate diagnostics before any live retry; run #209 only during an explicitly approved operator test window.

## SmartBill clean PDF output (2026-08-31)

- [x] Inspect the signed-in SmartBill invoice and confirm the official print-preview endpoint.
- [x] Preserve vector text/lines/seals while cropping the occupied invoice region and fitting it to landscape A4.
- [x] Add focused layout tests and compile the changed crawler module.
- [x] Visually inspect the transformed `#216`, `#217`, and `#218` PDFs.
- [x] Back up and deploy the crawler change to the 121 server.
- [x] Back up and normalize the three production download PDFs and their output-set copies without rerunning ERP.
- [x] Verify backend task/listener and HTTPS `200` after deployment.
- [ ] Observe one new SmartBill mail end to end and confirm the future-crawl path produces landscape A4 without manual normalization.

## SmartBill receipt approval (2026-08-31)

- [x] Prove that the print button is present while canonical `hdndtistatus` is still `I`.
- [x] Identify the actual approval controls: `btnApprove01/02`, approval iframe, and `fnConfirmClick('APPROVE')`.
- [x] Require an `I -> C` status transition before parsing, PDF saving, or later processing.
- [x] Block the official print form POST when status is missing or still `I`.
- [x] Back up production source and the three existing download/output PDFs.
- [x] Approve `#216/#217/#218` on SmartBill without rerunning ERP and refresh only their PDFs.
- [x] Verify 5 tests, compilation, landscape-A4 visual QA, matching download/output hashes, backend task/listener, HTTPS `200`, and Graphify update.
- [ ] Observe one new SmartBill mail end to end and confirm the log records status `C` before the first PDF print request.

## SmartBill portrait print correction (2026-08-31)

- [x] Confirm the user-authoritative target is Chrome's full portrait A4 print, including blank lower page and native-style header/footer.
- [x] Disable occupied-region cropping and landscape enlargement.
- [x] Generate PDFs through Chrome CDP with A4 portrait dimensions and date/title/URL/page-number header/footer fields.
- [x] Reprint `#216/#217/#218` without rerunning ERP and copy the exact files to the user's local Desktop.
- [x] Verify all three are one-page portrait `595.92 x 841.92`, contain title/source/page fields, and match their output-set copies by SHA-256.
- [x] Verify five tests, compilation, backend PID/listener, HTTPS `200`, and Graphify update.
- [ ] Observe one new SmartBill mail end to end and confirm the stored/output PDF remains the full portrait print artifact.
- [x] Send the verified `#216/#217/#218` portrait PDFs, one copy each, to `평택 프린터 (172.16.10.172)` and confirm the queue drains.
- [x] Repair UID `1087` with encoding-safe console output, exact/semantic duplicate checks, and failure-state clearing only after successful DB registration.
- [x] Prevent cooldown-only completed mail jobs from repeating under the failure-log group by removing the failure keyword from deferred event/notification text.
- [x] Complete invoice `#220` through ERP entry, voucher PDF storage, two-file Pyeongtaek output, spooler verification, and result email.
- [x] Verify post-restart mail jobs complete with zero failures and no deferred-failure wording.

## 2026-09-09 backend/socket and Song-PC follow-up

- [x] Identify why task state was `Running` while 8080 was unavailable (`WinError 64` killed the accept socket; background mail thread kept PID `9720` alive).
- [x] Recover 8080 with a clean backend-only restart and verify HTTPS `/health` returns `200` on production `1.0.237`.
- [x] Add listener-aware supervision; process/task presence alone must not count as backend health.
- [x] Make ERP form calibration X-only and force management summary retries to keep the exact same Y coordinate.
- [x] Add regression tests and deploy WEB/Agent v1.0.238 after a production backup.
- [x] Rotate the user-supplied Voucher Automation API key only in the production secret environment; never commit or document its value.
- [x] Confirm Song, 243 regular, and local operator Agents report v1.0.238, the exact production bundle hash, and successful preflight.
- [ ] Observe one genuinely new Song purchase voucher end to end; do not replay an existing voucher for acceptance.

## 2026-09-09 Compuzone September 7 mail check

- [x] Locate both Compuzone messages in Gmail, including All Mail, without changing read state.
- [x] Confirm both are payment confirmations for orders `28692792` and `28682826`, not tax-invoice messages.
- [x] Confirm there is no tax-invoice attachment, portal link, or separate Compuzone tax-invoice mail through September 9.
- [ ] On receipt of the official tax-invoice mail/PDF, verify it creates two distinct purchase rows and attaches the matching order context.

## 2026-09-09 purchase-page loading latency

- [x] Separate browser/network latency from production loopback API latency.
- [x] Confirm invoice list construction is about 40 ms and is not the primary delay.
- [x] Identify the synchronous `3,615`-file ERP queue scan inside the async Agent claim endpoint as the repeating 1.75-1.99 second event-loop blocker.
- [x] Replace full historical queue scans with actionable-task indexing/filtering and offload unavoidable filesystem work from the event loop.
- [ ] Load health, jobs, mail status, and invoice data concurrently after the application shell is visible.
- [x] Verify sub-second health/list responses with all four currently active Agents polling, back up production, and deploy v1.0.239.
- [x] Preserve all completed/error/stale JSON audit records and the claimed-output 120-second recovery path.
- [x] Verify exact deployed hashes, HTTPS v1.0.239 health, zero mail failures, and exact bundle-hash/preflight status from all four active Agents.

## 2026-09-14 243PC 정기처리 오류 복구

- [x] 운영 정기 목록의 실패 건을 전수 확인하고 ERP 저장 전 실패만 선별했다: #231, #232.
- [x] 243의 실제 실패 화면과 UI 요소 위치를 서버에 보존해 증빙→통화 오입력과 거래처 표 밖 클릭 원인을 확인했다.
- [x] 검증된 243 이동형 폼의 증빙·관리항목 입력 좌표를 수정하고, 거래처 값 검증 실패 시 저장을 막았다.
- [x] 소스·환경 백업 후 v1.0.247 배포, 243 Agent 해시 일치, 정적 회귀 12건과 Graphify 업데이트 확인.
- [x] #231 및 #232의 ERP 저장과 평택 문서 2/2개 출력 완료 확인. 정기 목록 90/90 처리완료, 오류 0건.
- [ ] 다음 신규 정기 D1건을 자연 실행으로 관찰하고 다른 공장/폼 배치는 별도 진단 후 확장한다.
