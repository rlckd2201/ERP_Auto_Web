# Session

## 2026-11-23 restore original Zoom expense form

- User identified a different layout in the morning print. The replacement web layout had been checked for field values but not compared to the original Excel print. Recreated #307 from the actual Excel template and verified all 35 ruled elements match #274 plus all ten values match #307.
- At13:11:10 deployed original-form-only export and replaced both archived #307 expense PDF copies. Invoice status and the earlier output job were preserved. Next exact start is restoring normal Office 2021 activation on243 and running the original-form probe before the next scheduled Zoom invoice.

## 2026-11-23 Zoom #307 Excel export recovery

- Excel in the 243 interactive session reproducibly rejected print-area setup as well as workbook close and Excel quit. Recovered the matching historical Excel lock and changed the live exporter to isolate work files, retry transient COM errors and clean up only its identified Excel process.
- Zoom now uses the existing web PDF layout if Excel ultimately fails. Corrected fallback field clipping and validated all #307 fields in an isolated render. Deployed operating source at08:31:42. See DEBUG for validation and backup.
- #307 automatically retried08:41:31, stored the checked A4 web PDF at08:41:51 and reached 처리완료08:42:49. The Agent verified both files in the Pyeongtaek Windows print queue. The next exact checkpoint on a future Excel incident is the logged operation and owned-process cleanup, followed by the saved PDF and one output job.

## 2026-11-13 upcoming regular invoice query

- Read the live105 schedule module and a read-only invoice snapshot. Next expected invoices: Nov20 Hyundai AutoEver/Etech; Nov30 DaeshinICT/Dongyang/Securepoint and quarterly Pplus DLP. All6 current cycles pending. KT/Daou/Etebus received; Ahnlab received Nov6 versus configured Nov7, a date warning rather than missing mail.
- No source/config/business/mail change. Next exact start: use a fresh live report when asked about receipt or overdue status; this dated snapshot is not a future guarantee. Evidence is recorded in DEBUG.

## 2026-11-13 EML duplicate collection prevention deployed

- User explicitly approved early EML-content dedupe for both purchase and regular collection. Implemented alone in the existing common collector; preserved operating UID scans, retries, exclusions, Zoom handling and purchase analysis/approval dispatch.
- Backed up current source/184-row business DB, passed 53 local and operating-stage tests, and replayed 12 actual originals with all network/document/business effects mocked: 7 distinct contents collected and 5 duplicates skipped. Restart replay skipped all 12.
- Deployed two backend files at14:06:43. At14:08:29 native600/public3010 healthy, automatic IMAP collection completed twice, all184 invoice rows equal backup, and243 fresh on expected41801952... bundle.
- Current release source is the ac12 worktree. Next exact start for this issue: inspect a future naturally repeated message's content receipt and collector skip event. No artificial mail/ERP/print job was dispatched. Relay configuration and the broader manual-upload/shared ERP reservation proposal remain separate, unimplemented work.

## 2026-11-13 EML content comparison confirmed

- Rechecked saved Nov12 read-only IMAP evidence: Daou2073/2074 andKT2106/2107,2110/2111 have different raw-message hashes/Message-IDs but identical decoded body hashes. KT attachment byte hashes also match; Daou has no attachments. Subject and original Date match in all three pairs.
- This supports early canonical EML-content fingerprinting before crawling. No fresh IMAP access, source change or deployment in this turn. Next exact start: define stable sender/recipient/subject/original-date/body/attachment representation, completed-collection state and retry semantics on the operating collector baseline.

## 2026-11-13 early duplicate-mail performance check

- User asked whether inspecting duplicate mail would slow processing. Ran only a synthetic local SHA256/indexed-SQLite benchmark with100000 existing fingerprints; no operating mail, source, database, service or ERP action.
- Recommendation: compare already-read attachment content or validated provider document identifiers before crawling/PDF generation; skip only previously successful matching targets. Keep confirmed failure retry and the separate ERP final duplicate guard.
- Next exact start: inspect the live collector baseline and scope early target fingerprint persistence/concurrency/retry semantics before implementation. This turn did not deploy that feature. Benchmark output/mail_duplicate_benchmark_20261113/result.json.

## 2026-11-12 proposed unified duplicate protection

- User asked how best to handle the confirmed duplication. Recommend one document identity and durable ERP execution record shared by purchase/regular, automatic/manual collection and manual execution. This is a design recommendation, not a new deployment.
- Prioritize application protection, then investigate duplicate forwarding separately. Preserve the current human cleanup and existing output-only reprint behavior.
- Next exact implementation start: inspect operating invoice_db/worker/queue drift, back up source and SQLite, then design a durable identity/reservation migration and mocked ERP verification. Do not generate live financial jobs for tests.

## 2026-11-12 duplicate-mail provenance and purchase/regular scope audit

- User asked whether both workflows' duplicates originate from two emails. Read-only production Gmail INBOX inspection sinceNov1 found209 messages. KT pairs2106/2107,2110/2111,2113/2114,2116/2117 have identical attachment SHA256 within each pair; Daou2073/2074 share CSBill202640769381. Both copies have distinct Gmail Message-IDs with SMTPIN_ADDED_MISSING/BROKEN markers.
- Paired Received headers share the original company gateway transaction IDs. The first differing receiving transaction is the211.233.214.90 ->spam.f0.co.kr handoff; Gmail receives two deliveries. Duplicate mail delivery before collection is confirmed; exact relay/rule cause remains unverified.
- Operating collector uses72-hour Message-ID history; distinct IDs are separately crawled. Existing filename suffixing produced different paths, and the prior identity extraction gap allowed both records/ERP jobs. Current common collection dedupe applies to purchase and regular.
- All47 surviving purchase rows have47 distinct approvals. Recent Compuzone mail2052/2053 maps to292/293 with different XML approvals. SinceOct1,23 purchase queue entries include retries but no invoice has two successful Agent results; failed-after-save records do not prove absence of ERP vouchers.
- Additional source gap: manual upload remains path-only; shared purchase/regular manual queue preparation lacks cross-row approval dedupe/atomic document reservation. Do not describe the prior KT release as universal manual/automatic protection.
- No source/service/business data/mail flags/settings changed; no ERP/print/mail dispatch. Evidence output/mail_duplicate_audit_20261112. Next exact start: common manual-upload/ERP-dispatch identity design preserving output-only reprints, confirmed-unsaved retries and non-tax Zoom; separately obtain relay logs for the repeated transactions. Human cleanup remains untouched.

## 2026-11-12 KT duplicate registration and automatic posting

- User reported pairs296/297,298/299,300/301. Their original tax PDFs have identical text within each pair and the same electronic approval numbers; saved ERP PDFs prove separate voucher numbers.302/303 were an already-claimed later copy of296; their voucher PDFs show two further postings.
- Root cause: KT's PDF extraction separates the 전자승인번호 column label from its 과세-prefixed value. Existing adjacent-label parsing returned no identity, so suffix-renamed paths bypassed collection/auto dedupe; unknown-identity blocking previously covered CSBill only.
- Added tightly scoped KT statement identity extraction and KT unknown/conflicting-identity auto-post hold. Source/SQLite backed up,31 tests passed locally and against operating stage; real8-document/copy-DB rehearsal inserted3 distinct invoices and rejected5 duplicates, and auto selection chose only the3 unique documents.
- Deployed only invoice_identity.py and app.py at16:07:58; final16:09:17 native17672/public3010 healthy,183 business rows identical to predeploy backup,243 fresh onf31ec878... bundle. Live read-only checks resolve all8 originals to existing296/298/300.
- User explicitly said humans are cleaning the existing vouchers and requested only future prevention. Do not delete/restore/replay affected rows or ERP vouchers; no financial/test mail action was dispatched by this agent.
- Next exact start for this issue: if another KT duplicate is reported, inspect its original approval identity and collection/auto skip logs. The implemented cases are verified; a future natural incoming duplicate has not been deliberately generated. Earlier292/SMTP/portal follow-ups remain independent.

## 2026-11-12 SMTP certificate comparison (11:24 KST)

- User asked whether accounting has the same expired SMTP certificate failure reported by the SSL VPN system. Read-only105 probes confirm accounting uses211.233.214.90:25 and presents CN=gw.dae-seung.co.kr, expired2025-08-20T23:59:59Z.
- Operating notifications.py and regular_due_monitor.py call smtp.starttls() without an explicit validating context. The actual Python3.11.5 connection succeeds with TLS1.3, verify_mode0/check_hostnamefalse; this does not mean the certificate is valid. Strict IP verification fails with mismatch64; strict gw.dae-seung.co.kr verification against the same endpoint fails with expired10.
- No authentication, envelope/DATA, message delivery, configuration, source, service or DB change was performed. Evidence output/smtp_certificate_20261112/105_probe.json.
- Next exact start for SMTP: after the mail administrator renews the certificate, validate the certificate chain and matching SMTP hostname from105 before changing accounting to certificate verification. Earlier #292 actual retry/output verification and portal35 maintenance investigation remain separate.

## 2026-11-12 purchase292 wrong date and masked save rejection

- #292/order29023727/186500/P3 failed at08:51,08:58 and09:33. All three243 screenshots show 회계일2026-01-11, blank voucher numbers, and ERP “저장 후 출력해 주십시오.” Original PDF and crawler XML both say2026-11-10. The purchase fast parser split compact20261110 into2026/1/11;293 used AI analysis and retained the correct date.
- Backed up operating source and consistent180-row SQLite, patched only purchase date parsing and legacy save-rejection detection, tested65 cases locally and against the staged operating baseline, and deployed at10:59. The first deployment attempt detected a newly active job and exited before changing files or stopping a service.
- User explicitly confirmed the affected voucher was not created. Corrected only292's three nested invoice_date values, reset it to waiting with the existing manual-reset semantics, and recorded this confirmation in invoice_logs. Other179 invoice rows are unchanged by the repair. No ERP/print/mail job was dispatched.
- At11:01:17 native15732 and public3010 return200;243 is fresh on expected6beffe2b... bundle and the exact patched manager source. A read-only payload build for292 now uses2026-11-10. See DEBUG for hashes/backup/evidence.
- Next exact start: observe the user's next #292 one-click attempt and verify its voucher PDF/number and output receipts. Do not claim live ERP save or printing was validated by the mocked tests. Separate portal35 maintenance notice remains awaiting operator evidence; historical262 date metadata discrepancy needs read-only ERP-date comparison.

## 2026-11-12 portal maintenance notice after Song repair

- User supplied the exact notice: 전표자동화(전산) 업데이트·점검 중 / 잠시 후 다시 시도해 주세요. 다른 시스템은 계속 이용할 수 있습니다. This requires the portal entry state to be investigated separately from Agent setup.
- 10:27 live105 inspection: native38608 unchanged since09:39, signed installation-check ready=true/activeJobs0, public3010 api/version200 in15ms. At10:31 the new native log contains81 natural tuy1120 setup requests, all200, proving the previous403 path is now passing. No code/config/account/service changes were made in this follow-up.
- The portal entry without a browser session correctly returns401 APPLICATION_SESSION_REQUIRED; its public root/scripts load200. These unauthenticated results do not determine why the authenticated maintenance notice appears. Browser inspection was blocked by current tool connection/runtime failures; do not claim the live maintenance UI was inspected.
- Next exact start: obtain the35 portal operator's per-application maintenance/launch failure state for 전표자동화(전산), then verify Song's actual entry. Asked the user to request that check or arrange35 access; earlier35 operator constraint remains in force. Evidence: output/portal_maintenance_20261112.

## 2026-11-12 Song portal permission rejection

- User reported a permission error after installation became ready. Actual requests for /api/setup/status?user_id=tuy1120 returned403. Read-only execution of the operating native resolver reproduced rejection at its text(candidate["agent_id"]) validation: the exact owned Windows identity 송명학-전산 송명학 contains a normal internal space.
- Backed up105 and applied only native-host-agent-name.patch. The database-selected Agent label now permits internal spaces while retaining exact identity/ownership and control/length checks; signed subject/login validation stays unchanged. Native20436 ->38608 at09:39; bridge/portal/other services were untouched.
- At09:39:23 the real resolver selects tuy1120 / 송명학-전산 송명학 /172.17.30.15, setup is fresh/ready without missing items, and purchase execution remains ready243. All180 invoice rows and all Agent owners are unchanged.24 local/server tests passed. Evidence and backup are in DEBUG.
- Next exact start: read output/song_access_20261112/portal_requests_after.json and the pending user refresh reply. No Song portal request arrived in the new runtime by09:40:10; authenticated UI acceptance remains unconfirmed. Do not rerun the installer or financial jobs to test entry.

## 2026-11-12 Song connection and installer-path repair

- The returned v2 JSON/log contain only the 09:01 startup snapshot, with no completion/error. They do not establish the repair executable's final outcome. The user clarified that Song closed the tray Agent; the new Agent had already connected before this v2 run and resumed by 09:14.
- Diagnosed two operating blockers: the new Windows identity 송명학-전산 송명학 was unowned, and both native-host and native-bridge rejected Korean ERP bundle names despite the registered installer route. Restored the exact diagnosed profile to existing account tuy1120 after verifying prior ownership, current identity and heartbeat; patched only the three existing company names in both validators.
- Production backup and verification are in DEBUG. Public company downloads now work, authentication boundaries remain intact, and purchase execution still resolves to ready 172.17.30.243. Song's existing automatic installation resumed without a manual install/ERP/print/mail dispatch.
- At 09:28:39 the natural install job 03160d75-e16e-4b79-bbf4-8f2178a37117 completed successfully for all three companies. At 09:30:17 Song was fresh, owned by tuy1120, ready with no missing checks; shared purchase execution still resolved to ready 243. Public route/auth checks and all 180 invoice rows passed final verification.
- Next exact start: obtain Song's portal refresh result from the pending question. Server/Agent readiness is verified; authenticated purchase-screen rendering is not yet confirmed. If it still fails, inspect the current portal request/session and error rather than rerunning the EXE. Evidence: output/song_repair_followup_20261112/final_verification.json. Keep the tray Agent running.

## 2026-11-12 Song recovery v2 entry fix (08:57 KST)

- User reported no JSON from the delivered recovery. Reproduced a defect in our v1 package: dot-sourcing repair-common.ps1 with -LibraryOnly overwrote the caller's same-named parameter. The main script returned before the repair and report body. Earlier11 tests exercised helpers/library mode, not the full entry; do not attribute this failure to Song's PC.
- v2 preserves the requested entry mode. The EXE creates JSON and a text log before extracting/starting PowerShell, captures child output/exit, reports an early return as failure, and selects a writable result location with visible paths. It opens the result folder on normal interactive completion.
- Delivered C:/Users/user/Desktop/송명학PC_회계연결복구_v2.exe and v2 안내.txt. Use v2 for the next attempt. Actual compiled-EXE/Windows-PowerShell5.1 tests and helper tests passed; details in DEBUG. No production service/source/DB or developer-PC configuration was modified this turn.
- Next exact start: read the v2 JSON and adjacent log from Song's PC, then check fresh natural Agent identity, verified tuy1120 binding and setup readiness. A generated file or process start alone is not completed repair. Prior #292/#293 approval recovery remains complete.

## 2026-11-12 approval recovery and Song PC repair package

- Both supplied P3 approval images match the live purchases: #293/order29023421/195950/document184563 and #292/order29023727/186500/document184597. Their filenames and30-day scope were valid. The configured admpdm account reached the mandatory password-change screen before any search. User changed it to the same password; both normal order searches now succeed.
- Discovered right-side clipping in generated PDFs. Backed up and deployed only the two approval PDF render paths, retaining matching/authentication/A4/margins and existing page-selection behavior. Verified full right approval stamp and tables in both final PDFs, then completed both lookups through the existing service. Both invoices remain waiting with no ERP job; all other178 invoice rows and both targets' non-approval fields are unchanged.
- Operating backend8656 is healthy;243 has the exact new07070853... bundle. Detailed backup/hashes/tests are in DEBUG. No ERP/print/mail request was manually dispatched.
- Song's diagnostic proves an incomplete installation under Windows user 전산 송명학: copied program and Python311 exist, but launcher/protocol/autostart/process are absent and .NET HTTPS trust fails. Old owned Agent 송명학-송명학 remains stale fromNov2; the exact original installer exception was not captured.
- Prepared C:/Users/user/Desktop/송명학PC_회계연결복구.exe and 안내.txt for execution on Song's PC, not the development PC. It preserves existing Python/files, validates the pinned public certificate and HTTPS, backs up changed registration, restores the current user's launcher/trust/startup, and saves a result JSON. Actual Song execution/heartbeat/account binding is still pending.
- Next exact start: read AccountingWeb_SongRepair_*.json generated on Song's Desktop; inspect natural new Agent 송명학-전산 송명학, verified tuy1120 ownership and latest bundle/setup readiness. Do not rerun #292/#293 lookup or financial processing merely to test this.

## 2026-11-11 Song portal PC binding diagnosis (16:14 KST)

- User reports Song's portal alert saying no linked PC, and requested another attempt. Current 105 native8492 and public3010 both return200;243 is fresh/ready on the deployed8fd49413... bundle. No server crash is involved in this symptom.
- Song account tuy1120 still owns 송명학-송명학 at172.17.30.15. Last Agent heartbeat2026-11-02T10:25:04, old74e871be... bundle. Its last reported server is already https://172.16.19.105:3010; account ownership was not lost.
- Active native resolver invokes browser_session._owned_agent; only a recent owned Agent is selected for a new portal session. The old heartbeat therefore yields an empty Agent identity and the screenshot's _identity_setup message. This proves why entry is blocked; it does not prove why the local process stopped or cannot reconnect.
- SSH22/RDP3389/SMB445/WinRM5985 and8765 timed out from both development PC and105. User returned a16:22 screenshot of the installer start dialog. Song's172.17.30.15 downloaded the payload twice with200, but no heartbeat returned by16:25:08. No credentials, ownership, authentication, source, runtime or business data were changed; no ERP/print/mail dispatched.
- Verification:23 existing browser-session tests passed locally. Five isolated tests using operating native resolver/owner-selector source confirm offline rejection, same-session late binding, pinning, owner-change rejection and ambiguity rejection. Evidence output/song_binding_20261111/diagnosis.json.
- Prepared user-Desktop 송명학PC_회계연결진단.exe (existing read-only diagnostics, self-test passed) and 안내.txt for delivery to Song. It must execute on Song's PC; its result JSON is written to that PC's Desktop. Existing installer source starts hidden PowerShell and immediately shows the screenshot message without checking child exit/completion.
- Next exact start: read Song-PC diagnostic JSON received from the user; verify runtime/Python/modules/launcher/server/Agent log and installation extraction, then repair the evidenced failure. Recheck tuy1120 heartbeat and current bundle. Download success is not restored access.

## 2026-11-11 duplicate Daou invoice prevention deployed

- User reported two Daou vouchers after recovery. Confirmed294/295 are the same tax document: approval2026111141000018DA100001, total3652000, supplier2208102810/buyer1258105619. Two distinct incoming mail items referenced the same CSBill management202640769381; repeated PDF saves gained_1/_2 names and bypassed path-only registration/automatic dedupe.
- Backed up operating Python/frontend/version files and consistent180-row SQLite at C:/ERP_DB/deploy_backups/tax_identity_20261111_113511. Deployed only app.py,invoice_db.py,new invoice_identity.py at11:35:49, registered backend26248->8492. Native/bridge/authentication/frontend runtime unchanged.
- New identity reads labelled24-character tax approval numbers from original PDFs and compatible structured metadata, preserving letters. Collection checks identity and inserts/logs in one serialized transaction. Automatic selection also recognizes legacy PDF identity and holds CSBill records when identity is missing/conflicting. Repeated amounts alone are never merged.
-37 local/server tests passed. Copied real294/295 rehearsal registered one row, selected only294 and skipped295;178 other fixture rows unchanged. Operating180 rows remained identical to the deployment backup; no live ERP/print/mail or record deletion was manually dispatched.
- At11:37:39,8492 remains healthy/noERROR, native/public200;243ready on exact new8fd494134d5378ff659a09a7a6f74c6cb9817b88ceb32e2b87be6d93969fdd91 bundle. Graphify2339nodes/6596edges/78communities. Primary worked alone in the existing worktree.
- Operating invoice_db had pre-existing Zoom/readiness/system-adjustment/status-log behavior absent from Git. Applied the focused patch to that live baseline, preserved those behaviors, and synchronized this touched file in the release source. Mail collector/CSBill crawler baseline drift was not overwritten.
- User's11:20 screenshot confirms the regular list renders after runtime recovery. Log/DB tab visual acceptance is still separate. Async question about whether Hyeon deleted the duplicate in ERP or only the web list is pending; do not delete/reverse either automatically.
- Next exact start: resolve ERP cleanup confirmation for294/295. Read-only audit also found historical same-approval pairs155/157 and194/195; determine whether their ERP duplicates were already corrected before any data change. Evidence: output/duplicate_dau_20261111/.

## 2026-11-11 native listener outage recovered

- User's portal displayed `Accounting bridge request rejected`. Diagnosed the live native listener loss and failed supervisor recovery; primary worked alone in the existing isolated worktree. Existing authorization to repair faults covers this narrow runtime recovery.
- Backed up the native host, external supervisor, runtime record, task XML and consistent180-row SQLite at `C:/ERP_DB/deploy_backups/runtime_recovery_20261111_110633`. Applied the explicit Windows Selector loop and repaired supervision; authentication/keys, bridge, portal35 and application/Agent code are unchanged.
- At11:07:24 restarted the registered task after evidence-based reconciliation of the orphan's stale record. New native26248 was pinned before startup and adopted at11:07:31. Native8081/public3010 respond200; taskRunning, installation-check ready,243 fresh/ready on unchanged4fbe1ad3... bundle.
- Initial post-restart180-row fingerprint matched backup. Existing automatic processing then resumed naturally: #294/#295 queued11:08:40, ERP completed11:11:36-37, four documents spooler-verified on the平택 printer11:11:45-46. No manual replay/print/mail request was issued. Remaining178 rows are unchanged in the final comparison.
- Source is recorded under `web_v1/deploy/native_runtime/`; six mocked supervisor cases and12 interrupted-TLS/recovery pairs passed against operating files. Graphify updated2304nodes/6481edges/78communities. Local evidence: `output/runtime_recovery_20261111/`.
- Browser inventory is available through cua_repl, but tab inspection/screenshot consistently fail with an internal timeoutMs error. Actual authenticated portal rendering is unverified; user refresh check is pending.
- Next exact start: check the user's portal refresh result. If only the old frontend-loader error remains, resume the November10 compatibility investigation with the current source preserved. Otherwise observe26248/supervisor/243 normally; do not replay completed294/295.

## 2026-11-10 portal rendering incident and compatibility repair

- User reported the portal's full-page "전표 화면을 불러오지 못했습니다" after the viewer rollout. The earlier completion claim was premature: standalone fixture tests and healthy backend responses did not verify the portal's source adaptation.
- Native backend15740 remained ready; portal-origin requests for / and every asset returned200 at105, followed by no setup/invoice API bootstrap. Historical October27 evidence records the same class of portal adaptation failure when app.js source changed. The exact35 adapter exception is not yet available; this is the leading compatibility diagnosis, not an independently captured35 error.
- At09:59:32 restored exact original app.js and index.html on105 to recover the previous entry. At10:03:17 applied the new index and separate viewer-navigation.js. Original app.js remains byte-identical to verified baseline1e19c81a..., with its original cache URL. Both tabs and server permissions are retained; all navigation changes now run in the separate extension.
- Fresh verification:9 isolated browser tests and20 Node tests pass, including a canonical legacy-source guard. NativePID15740/Agent bundle unchanged; all175 invoice rows remain identical. Backup C:/ERP_DB/deploy_backups/log_tab_portal_compat_20261110_100317. No native host/bridge/35 edits, backend restart, ERP, printing or mail.
- Computer-use skill loaded; @oai/sky initialization succeeded but list_apps failed with native pipe unavailable, including after reset. Actual Chrome interaction was not possible. Asked user to refresh; no response or post-fix navigation asset request observed as of10:04.
- Next exact start: check user's refresh result and105 logs for viewer-navigation.js, setup/invoice bootstrap and logs/DB endpoints. Do not call the portal recovered based only on server health or isolated tests. Working branch remains codex/log-tab-20261110.

## 2026-11-10 integrated log and DB tabs deployed

- User explicitly approved moving both viewers into the normal left navigation, with logs for every authenticated account and DB only for rlckd9646. Primary worked alone in managed worktree C:/Users/user/.codex/worktrees/ac12/회계업무 자동화_WEB_Version, branch codex/log-tab-20261110; the original dirty source tree was preserved.
- Implemented separate in-app 로그 조회 / DB 보기 tabs, search, source selection, paging, refresh, and existing invoice/job log shortcuts. Old /admin-db links enter the in-app DB tab; ordinary accounts fall back to logs. DB APIs enforce the verified account, independently of menu visibility.
- Production source and consistent 175-invoice SQLite backup: C:/ERP_DB/deploy_backups/log_tab_20261110_092332. Seven source files applied on105; pinned native backend34356 ->15740 at09:43 KST. Bridge17760 (3010/3011), finance14364 (3012), relay25000 (19443) unchanged. All175 invoice rows and36,806 stored invoice logs preserved.
- Verification:13 backend authorization/query tests locally and on server staging;18 existing frontend session/error tests;9 isolated Playwright UI tests. Operating source hashes match release; native/public version responds200 and anonymous log/DB requests remain403. Browser tests use fixtures, not a live authenticated portal session; current session has no usable browser connector.
- New guards support the native portal host's verified request.state.accounting_identity and legacy verified browser sessions. No portal35 or native host changes, business replay, printing or mail send. Evidence: output/log_tab_20261110, including screenshots and production verification.
- At09:45:40,243 heartbeat is fresh,ok=true,all checks pass and bundle exactly matches4fbe1ad342ab4578aeda07541b9c8c68c6fdfe632bafff8d1c266847e09a655e. Rollout is complete. Release source/docs belong to branch codex/log-tab-20261110.
- Next exact start: if the user reports a menu issue, inspect the authenticated portal tab and the corresponding log/DB API status using this release branch. Do not re-run completed financial work for UI validation. Prior SMTP/APT remediation remains a separate task.

## 2026-11-05 maintenance narration approved and deployed

- User explicitly clarified/approved changing only text before " - "; retain current vendor suffix and do not add corporate designations. Primary agent worked alone. One-line change in erp_runner._summary replaces 통합유지보수료 with 전산, 전화, 방송, CCTV 유지보수료; site/period, supplier formatting and existing maintenance selection remain.
- Backed up52 program/config files plus consistent174-row SQLite at C:/ERP_DB/deploy_backups/maintenance_summary_20261105_085950.90 fixture cases passed locally/server; operating129regular payload comparison changed only intended narration in48 and kept81 identical, with no errors. Eight recent October invoices retain site, month, vendor, account and amounts across all three rows.
- Deployed only erp_runner.py SHA256a3b33a1447ca72591d8a789f6c402428f9abe5970f94a17337654cc261095389 at09:02:26; pinned native backend1884->34356, other listeners unchanged.174invoice rows unchanged. Graphify updated2086nodes/5915edges/124communities. No business replay or print.
- At09:03:37,243 Agent is ready with all checks passed, heartbeat09:03:36 and exact bundle5aaeae4d597912f3961f5be7d2edcc8b202098ed73626ecebcfd4c6610a8fe15. Rollout complete for future maintenance vouchers. Next exact start: inspect the next genuine maintenance voucher if requested; do not replay completed invoices for validation. Local evidence output/maintenance_summary_review_20261105/production_verification.json; no actual financial transaction/print was submitted for testing.

## 2026-11-04 noon scheduler recovery deployed

- User explicitly approved repair. Primary implemented/tested alone. Backup C:/ERP_DB/deploy_backups/regular_due_recovery_20261104_130950 contains45 program files, consistent174-row SQLite, SMTP .env and send ledger.
- Confirmed the main November outage cause beyond the earlier DB-lock evidence: old _parse_date("2026-11-04") returned2026-01-01 (December returnedJanuary2), causing send_regular_due_report to return before_start_date. Fixed separated/compact dates with full component boundaries. Snapshot reads now use one closed, read-only SQLite connection; historical supplier/date matching is reused. Internal daily success and per-supplier success persist separately; failed suppliers retry without repeating successful messages. Thread/file dispatch locks, fail-closed ledger loading and accepted-DATA/failed-QUIT handling protect normal retry behavior.
-31 new regressions plus6 existing sender guards passed locally and on105. Operating-data rehearsal reproduced before_start_date in old source, matched all report fields after correcting only its parser, and simulated one send followed by already_sent. Snapshot0.031s; revised report6.750s vs11.563s for previous matching with corrected parser. Graphify updated2086nodes/5915edges/124communities.
- Deployed only regular_due_monitor.py (SHA2567cabfddef96c7310b1ca2373177337815f21d2df52192088510c2a0d7f8361f2); pinned backend25784->1884. Actual scheduler sent today's internal report13:23:40 to ds1501@dae-seung.co.kr through211.233.214.90; SMTP acceptance and daily ledger verified.174business rows and all previous send entries unchanged; vendor ledger unchanged, no stale supplier reminders. Other service listeners unchanged. Evidence output/regular_due_recovery_20261104/.
- Follow-up13:26:31: one accepted internal message/one daily entry, no due errors; state checkpoint refreshed13:25:53 and scheduler thread is sleeping after subsequent cycles. Next exact start: inspect next scheduled12:00 record if further verification is requested; do not force-resend an accepted message. SMTP acceptance is not an observed inbox receipt.

## 2026-11-02 Dongyang missing mail recovery in progress

- User authorized server105 installer/recovery work and asked to keep proceeding with the open RDP. Primary works alone. Four Oct31 Dongyang emails plus one Nov2 email failed before DB insertion because both WehagoPrint and required local WehagoAgent were missing after migration. Both official signed modules are now installed on105 only; no local-PC installation.
- Backup root: C:/ERP_DB/maintenance/wehago_recovery_20261102_104424. Initial backup contains47 source files, consistent SQLite and mail state. save_timeout_fix and default_name_fix each preserve the prior source/DB/state before deployment. Original vendor exports and user Downloads files are preserved.
- Connected RDP still failed. Python stack dump proved an unbounded Save-button SendMessage wait. Added2second SendMessageTimeout and one-save-request guard. Further filesystem/PDF evidence showed real Developer Express invoices saved as Documents/TX2A_30.pdf and TX2A_92.pdf with management numberTX2026103310980, instead of the requested accounting filename.
- Added recovery of fresh TX2A default exports only after native producer/content validation and exact unique management-number comparison against the requested WEHAGO ID. Copy exclusively to absent destination, preserve original, reject stale/wrong/ambiguous/non-native files.17tests pass locally and on105; staged real PDF recovery and visual rendering passed. Graphify2037nodes5740edges refreshed.
- Deployed only portal_wehago.py. Pinned native26376->19688->13628;3010/3011 bridge17760 and19443 relay10140 unchanged. Agent4688 retained in hosigi session9. All168 invoice rows unchanged across final restart; no manual ERP/print replay.
- Final manual collection11:27:51 restored all5: #284D3, #285D2, #286일강2, #287P3, #288P2; each275000/issue2026-10-31. All exact management IDs, buyer business numbers and native PDFs verified, one DB row per ID, all5mail failures cleared and unread0 at11:33. Existing168business status/ERP/PDF fields unchanged. Authenticated portal shows all5PDFs ready. #284ERP completed11:34:18 and both voucher/tax PDFs were spooler-verified on平택172.16.10.172 at11:34:24 (output55308662-0569-4444-b39a-91de016537f9). #285..288 are ERP대기, existing batch35a6f7b0-3a11-4249-9be7-edcead3f1302 claimed by243 at11:36. Next exact start: observe that batch and subsequent output; never manually replay. Physical paper output not observed. Source/test and only this session document sections committed/pushed as e351cad; unrelated dirty work preserved. SSH credentials remain only in transient tool memory.

## 2026-10-30 approved convenience items 1 and 2 deployed

- User explicitly selected1/2: document/output visibility and currency-prefixed approval totals. Primary implemented/reviewed alone; bounded approval retries and exception inbox remain unapproved. List/detail now show each PDF and printer result separately, printer/time, and explicit failed-only retry. No ERP or print replay was submitted during verification.
- Initial47-file program ZIP/SQLite backup: C:/ERP_DB/deploy_backups/convenience_20261030_143748. Deployment backups convenience_deploy_20261030_145313 and convenience_deploy_20261030_145810. Final8file release includes app,models,invoice_db,approval_matching,new output_progress backend/JS/CSS and index asset references. Main app.js and portal/bridge contract unchanged. Native21884->18484->11160; bridge17760(3010/3011) and relay10140(19443) unchanged.
-107 backend regressions passed against staged production source;16 isolated Chromium tests passed (123 combined). Visual fixtures reviewed. Graphify2022nodes/5711edges/122communities. After a list-path integration issue was found during live QA, include_data=True was added only for internal status calculation; raw/data are removed before returning public rows. The added integration test exercises real list/API functions and prevents this ordering regression.
- Live portal menu re-entry verified new assets and purchase list; #279 modal shows4 PDFs ready,4 spooler confirmations, Samsung M268x_M289x Series,11:23:20. #277 shows3 sent documents and missing approval. Initial503 during transition recovered after refresh following supplemental rollout; no35/shared proxy changes. Health8081/3010=200; source hashes match;277/278/279 row fingerprints preserved. At14:59:38 243/Kim/Hyeon ready on74e871be9c43e3c27bcdcf757fbe45fb1873091f6a446bd80f08200d1dc6e1c0. Song last_seen12:00 predates this work and remains disconnected/old bundle; no remote reset attempted.
- Artifacts: output/convenience_20261030/ and listfix/; remote final stage C:/ERP_DB/incoming_migration/convenience_listfix_20261030. Next exact start: resolve dedicated groupware login (read-only12case rerun timed out at login), then rerun run_backtest.py with final parser; do not claim a new historical retrieval percentage yet. Observe Song Agent update when PC reconnects. Actual paper receipt remains distinct from spooler confirmation.

## 2026-10-29 mail collection now starts approval lookup

- User explicitly requested applying the diagnosed #279 fix. Primary implemented and verified alone. Successful new-purchase mail analysis now calls the existing guarded background lookup after saving analysis. Lookup startup exceptions are logged separately and do not turn saved analysis into a mail failure or stop the next invoice. Existing order-first/30-day fallback, candidate choice and PDF/in-flight guards remain unchanged.
- Backed up 47 current backend/frontend/Agent program files plus SQLite before edits: C:/ERP_DB/deploy_backups/mail_approval_20261029_105653. Second source/SQLite/runtime backup: mail_approval_deploy_20261029_110125. Deployed worker.py only (975c13f3 -> cb595bbc); pinned native backend36736 ->21884.3010/3011 bridge17760 and19443 relay10140 unchanged.
- Ten new flow regressions plus existing matching/atomic/routing/output coverage:88 passed locally and88 against the staged operating-server source. Original worker fails the new automatic-dispatch regression as expected. Graphify updated1956 nodes/5524 edges/121 communities. Artifacts: output/mail_approval_20261029/.
- Native8081/public3010 both200; all47 baseline files compare unchanged except worker. #279 JSON/status/ERP job/processed timestamp unchanged and approval PDF still present. No live re-search, ERP, print or historical batch replay was submitted. At11:03:32,243/Kim/Hyeon/Song all ready with exact updated bundle; all three callers resolve243. Evidence is recorded in verification.json.
- Next exact start: observe the next genuine newly collected purchase for analysis-saved -> approval-start -> done/review/error. Real new-mail end-to-end remains unobserved; isolated flow and production health are verified. Known currency-prefix total warning remains outside this fix. Existing portal tab showed only the identity note before deployment; no navigation or35/shared transport changes were made.

## 2026-10-29 08:27 invoice 279 first approval attempt diagnosed

- User asked why #279 was found only after pressing retry. Read-only live DB logs show mail receipt Oct28 14:34:44, quote order 28953656 attached14:35:35, automatic purchase analysis saved14:36:05, then no approval attempt until user rlckd9646 retry Oct29 08:23:55. That first search found completed document181314 by order number and saved its PDF08:24:16. Invoice remains waiting, with no ERP job/processed timestamp.
- Production/local hashes match for worker, mail_collector, approval_service and approval_fetcher. Worker._run_purchase_mail_collect saves analysis but never calls the approval service; explicit purchase analysis does. Root cause is missing automatic invocation, not a failed historical search or a 30-day matching failure. No source/deployment/business mutation this diagnostic turn.
- Next exact start: connect successful new-purchase mail analysis to existing guarded background approval lookup; test new purchase, regular exclusion, existing PDF/in-flight deduplication, missing quote and lookup failure isolation before deployment. Preserve #279's already attached PDF and do not replay ERP/printing.

## 2026-10-28 11:21 thirty-day approval search and explicit choice deployed

- User explicitly expanded7days to30days and requested original-post links plus requester selection when multiple candidates exist. Primary implemented/reviewed alone. Shared APPROVAL_LOOKBACK_DAYS30 drives completed-date query, candidate prefilter, final validation, progress text and historical test adapter. Exact anchor-30days..anchor boundaries survive calendar month/leap-year changes; groupware month shortcut is normalized to explicit dates.
- Candidate modal now has no preselection, original links opening separately, one radio selection and a disabled-until-selected 이 품의로 지정 button. Original link clicks do not select/submit. Displays title,document number,form,drafter,date and parsed totals or 확인 필요 plus search amount. Existing server search-id/fingerprint/account/amount/site/date revalidation remains; duplicates never auto-select.
- Backup C:/ERP_DB/deploy_backups/approval_30days_20261028_111319 (6sourcefiles + SQLite); second idle deployment backup approval_30days_deploy_20261028_111849. Sixfilesdeployed, mainapp.js unchanged; feedback asset refs?v=20261028_3. Only pinned native backend15704->36736 restarted;35/shared19443relay10140/bridge17760 untouched.
-38tests passed(21matching/auth/atomic,7backtestscoring,10Chromiumfeedback). Historical same12manual cases now12/12correct review candidates,0misses/0errors; automatic acceptance remains0because currency-symbol total parsing still requires improvement. This is a tuned-cohort candidate recovery result, not general accuracy. Stage live search277 current-day returns unique180287 in previewonly mode. No operational approval association/ERP/reprint submitted.
-11:21:09 native8081/public3010/version200,all6hashesmatch;243/Kim/Hyeon/Songreadytrue on bundle00fbdbd90761fc92e92324d314c36dc5a08fa4c03fe5a90032926108fc80842a,allnamedcallersroute243. Graphify1942nodes5496edges121communities. Artifacts output/approval_30days_20261028/ inclbacktestresults,QA,manifest,verification.
- Portal verification blocked: freshChromeaccountingtab andportalroot bothIIS502 afterdeployment; original usertab174leftuntouched.105listenersallnormal andnoportalrootrequest reachednativebackend duringprobes; cannot attribute root cause to35withoutitslogs. No35access/authbypass/sharedrelayrestart. Next exact start: check wholeportal availability,then verify?v=20261028_3 assets inauthenticatedfreshpage; keepcurrencyparserfollow-up separate. User-owned174tab selection/exportstate preserved.

## 2026-10-28 historical manual approval backtest

- User requested real-history retrieval-rate validation. Primary ran read-only evaluation of all12explicit manual-upload records among43current purchases/41with approval PDFs. Ground truth was current stored PDF header number; two scans67/68visually verified. All12areCompuzone.
- Unchanged production amount fallback at first historical lookup/upload date:10/12correct review candidates(83.33%),0/12automatic matches,2/12not recovered,0executionerrors. No wrong automatic match, but auto precision is unmeasurable because none were accepted. This excludes the existing order-first path and actual PDF/ERP/printing.
- Every recovered case warned on labeled total with won symbol/backslash;90alsomentionsD1andD3.174approvedJul14/searchedJul23(9days);230approvedSep4/uploadedSep21(17days), outside7daywindow. Post-score exact-document diagnosis confirmed both exist and body amount matches; not counted as successes.
- Added reusable read-only tool web_v1/tools/approval_backtest.py and7passing scoring/anchor/ground-truth tests. Artifacts output/approval_backtest_20261028/{manual_approval_backtest.html,manual_approval_backtest.csv,results.json,diagnostics.json,manifest.json,verification.json}; generated financial snapshots not committed. Graphify1937nodes5478edges122communities.
- End verification: all12invoice raw JSON/status/processed_at unchanged; production approval_browser.py/approval_matching.py hashes unchanged. No deployment, association, ERP or print. Next exact start: fix currency-prefixed labeled totals with negative parsing regressions; preserve baseline and separately score any tuned version. Review explicit period-extension UX for stale approvals rather than silently changing7days.

## 2026-10-28 10:42 approval amount fallback deployed

- User authorized backup, implementation and testing, and explicitly restricted fallback drafters to the current six: arci(노양래),reum0009(구름),rlckd9646(김기창),kimsanul(김산울),tuy1120(송명학),hah4627(현시훈). Primary agent implemented and reviewed alone.
- Deployed order-first approval lookup; only actual missing-order/no-completed-order-match falls back to body amount. Search uses comma/plain VAT-inclusive total and actual completed-date filter, today minus7days through today. Company/site derive from buyer business number. Body total/site/vendor and profile account corroborate a unique candidate; uncertain/multiple candidates require explicit centered-modal selection. Same-name outsiders, wrong totals/site/order, incomplete/stale documents cannot be chosen. Account policy is APPROVAL_DRAFTER_ACCOUNTS.
- Ordinary users now have 품의 다시 찾기 and candidate selection. Both use the existing verified accounting browser session and existing requestJson transport. A chosen document is searched/revalidated again. Atomic fingerprint/search-id merge rejects changed amount/site/quote, stale choice, concurrent search, or manually attached approval. Approval metadata updates preserve ERP status,job id,last_error; no ERP job or automatic printing is created.
- Full pre-change backup C:/ERP_DB/deploy_backups/approval_amount_20261028_102351 (program.zip155files,SQLite snapshot,hash manifest); second deployment backup C:/ERP_DB/deploy_backups/approval_amount_deploy_20261028_103950. Twelve reviewed files deployed; pinned backend19680->15704. Production app.js unchanged SHA1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36.35/shared relay/auth untouched.
- Verification:19 new matching/auth/atomic-DB tests +10 isolated Chromium feedback tests +57 routing/department/optional-output regressions +13 HTTP guard tests =99 passed. Actual groupware277 resolved uniquely to180287/기안2610-0000877,김산울,일강1공장,413120,approved2026-10-22,bodyorder28929687. Staging full order-miss->fallback->PDF->association passed using copied DB and staging output; two-page PDF contains expected document number,site,amount,order,drafter/approver. Operational277 remains unchanged; no reprint/re-entry.
-10:41 live native8081/public3010 versions200,all12hashesmatch;243/Kim/Hyeon/Songreadytrue on bundlea3d4081327ac93a29ab88a5e1f234e62ccc9e797126ddc4ad0d02ecac7efaf1e; all three named callers route243. Graphify updated1917nodes5411edges. Local deletions/unrelated dirty source retained.
- Authenticated portal UI verification completed after user login: Kim account entered purchase page;277detail displayed enabled 품의 다시 찾기 and 이유 다시 보기, latest JS/CSS?v=20261028_2, and centered native 안내 dialog. Existing voucher/tax/expense all present,approval missing. Dismissed dialog,cleared selection,restored20rowlist/top. No retry/association/ERP/print action submitted. Next exact start: observe the next genuine purchase; do not replay completed277/278 just to test.

## 2026-10-28 09:29 purchase validation and approval feedback

- Implemented the user's department omission / approval failure feedback request under existing immediate-fix/deploy authorization. Primary agent worked alone; no subagents. Existing all-user243 execution and requester-selected printing remain.
- Production105 now rejects missing purchase asset departments before creating one-click/direct-ERP jobs, including mixed batches. Single-item form blocks immediately with a centered dialog and focuses the missing department after dismissal. Existing completed document sets still print without re-entering ERP or requiring a new department.
- New isolated purchase-feedback.js/css show ordinary users a centered approval failure dialog and persistent detail banner, including asynchronous poll results. Reasons distinguish missing quote order, no completed approval matching attachment filename, timeout and runtime failures. No-match guidance includes literal parentheses around order number and completion checks, without claiming a missing filename was proven. Approval remains optional for voucher/tax/expense output.
- Backed up source plus SQLite at C:/ERP_DB/deploy_backups/purchase_validation_20261028_092655; deployed six files and restarted only pinned native backend (newPID19680). Existing main app.js SHA1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36 unchanged.35/shared relay/auth untouched.
-57 Python backend/routing/output tests,7 isolated Chromium UI tests,13 existing HTTP-guard tests passed. Modal screenshots visually checked under output/purchase_validation_20261028/qa. Graphify1843nodes5173edges124communities refreshed.
-09:28:36-38 live105 shows243/Kim/Hyeon/Song fresh readytrue on bundlefa6e7fcd3e79776d375cc9fda7c6ba3125d70c612f4c1dc68caaa9bffb85c125; all three named callers resolve243. Native8081 andpublic3010 version endpoints200, all six deployed hashes match. No business job or reprint submitted.
- User logged into the opened Chrome portal. Live ordinary-user mode: selected existing failed approval236; centered dialog appeared with actual stored PDF-not-found reason and optional-output notice. CSS visibly centered; dismiss leaves the reason banner accessible. Restored20rows and cleared selection. No processing/print buttons used. Next exact start: observe the next genuine purchase with missing department or a new approval-search failure; do not replay completed invoices.

## 2026-10-28 08:41 all users use243 for purchase execution

- User requests purchase processing on243 regardless of account, explicitly Song/Hyeon/Kim. Added full-token wildcard support and deployed PURCHASE_SHARED_USER_IDS=* (previously tuy1120,hah4627). Covers purchase one-click, direct ERP input and expense generation. Regular automatic target already243; manual regular route was outside this purchase change.
- Current code/routes verified against active105 source. All named callers plus reum0009 resolve toDESKTOP-55LQ6BN-TEST/.243 while retaining original author/output Agent/IP/printer. At08:40:52-56 all four users and243 have fresh heartbeats, exact updated bundle andreadytrue. Unknown future named users covered by fixture; absent identity still rejected.
- Found overnight independent outage: native-hostPID24008 remained alive but8081 listener vanished after21:25 WinError64. Scoped pinned-process recovery restored service at08:39:35, newPID16868. Watchdog was also incorrectly checking protected /health(403); changed only its HealthUrl to verified HTTPS loopback /api/version(200), backing up taskXML.3010/3011bridge17760 andshared19443relay10140 unchanged.
- BackupC:/ERP_DB/deploy_backups/all_users_243_20261028 contains original purchase module,.env,supervisor,record,SQLite snapshot andwatchdog XML. NewAgent hash6b6f81e0e12e76e1981b2ae68b70126e5875b48fc4f847fbaf1005c83dde2f32; version remains254. No invoice/ERP/print job was submitted for validation.
-59 Python regressions passed,8 PowerShell recovery fixtures passed; Graphify1791nodes/5084edges/120communities refreshed. Primary agent implemented/reviewed alone under user's existing immediate-fix authorization.
- Next exact start: observe the next genuine purchase request, particularly rlckd9646, for243 sequential execution and caller-selected printing. If another502 occurs, inspect pinned supervisor and actual loopback version health; don't touch35 or shared relay/auth. Live route/readiness verified, no artificial end-to-end financial transaction run.

## 2026-10-27 18:58 purchase output no longer blocked by missing approval

- User explicitly requests voucher, tax invoice and expense report output even when #277's approval attachment cannot be found. Supersedes the17:51 requirement to attach approval before output. Implemented by primary agent alone under existing immediate-fix authorization.
- Production105 output_set.py now treats approval_docs as optional for output: includes it when present; otherwise keeps the missing status and records skipped_docs/warning while preparing the three required accounting PDFs. Explicit selection of missing approval still fails. Required-document, expense-generation, printer and ERP save-confirmation protections remain.
- Existing actual jobs completed while inspected, without any new ERP/print submission by us: #277 print jobb47d6eb4 finished18:47:36 with3/3 Samsung files; #278 subsequently posted18:53:12 and finished4/4 Samsung files18:53:31. Evidence is Agent/Windows print-queue acknowledgement, not a physical paper observation. Do not replay either invoice.
- Deployed18:56 after idle checks and backupC:/ERP_DB/deploy_backups/optional_approval_20261027 (original module, SQLite snapshot, manifest). Accounting native-host restarted30168->24008 through its supervisor; bridge17760/shared relay10140 unchanged. API200, same1.0.254 version/new bundlef04c638ba5b792b75e02e0d23f61dbc3a361566d24079024a7ce903305ff80ab.243 andHyeon match the bundle/readytrue at18:57:31.
- Verification: original51 tests passed; added one-click existing-document regression =>12 output tests pass plus40 routing/expense tests previously passed. Staged-source snapshot also passes11 with1 Zoom skip because that older committed base lacks Zoom. Graphify refreshed1772nodes/5050edges/120communities.
- Next exact start: if paper is still absent, inspect Hyeon's Samsung printer queue/device against the two acknowledged jobs; no blind reprint or ERP replay. Observe the next genuine missing-approval purchase to confirm automatic live printing. Changes retain original approval lookup behavior and do not resolve its missing order-number attachment.

## 2026-10-27 16:38 actual repair result found; TLS gate corrected in v2

- User repeated the original16:18 diagnostic path, but Desktop search found NEW AccountingWeb_Repair_20261027_163233.json (received16:38). It proves Python315 is actually executing and ALL23 real imports pass from the user-site. The package-absence hypothesis is superseded.
- First repair stopped at python_https, before launcher backup/change or Agent launch: CERTIFICATE_VERIFY_FAILED / Missing Subject Key Identifier. Actual launcher configured_python is the alias python. No Python installation occurred because imports passed.16:38:45 server still only has Hyeon'sOct26 10:49:58/v250 record.
- Same deployed105 certificate: localPython3.11 requests with CA+hostname verification returns200/v254; enabling VERIFY_X509_STRICT reproduces exactly Missing Subject Key Identifier. This explains the repair tool's gate failure, NOT by itself every cause of the original Agent absence (original launcher used --insecure).
- Prepared v2: reuse only healthy3.11x64, otherwise install user-scope3.11 and isolated dependencies; retain CA verification, global315, existing user data and shared certificate/server. Seven PS5.1 tests and wrapper self-test pass. Graphify1752nodes/5011edges/117communities.
- CURRENT USER Desktop/현시훈_PC복구_v2.zip is ready for forwarding,9527bytes/SHAf6f04a2ce3f8ac4efb874b386336eb41fa2758806707556fed1a6ce9e99c6280. PriorZIP preserved. Actual v2 execution remains pending.
- Next exact start: inspect new AccountingWeb_Repair_*.json with repair_version2, then verify fresh105 Agent/ownership/readiness. Do not ask for or reanalyze the stale16:18 diagnostic when a newer repair file is available.

## 2026-10-27 Hyeon repair package prepared for execution

- User asks for an actionable next step. Prepared a targeted standalone repair EXE and copied verified ZIP to the CURRENT USER's Desktop/현시훈_PC복구.zip for manual delivery. Nothing was copied to or executed on Hyeon's PC yet.
- tools/hyeon_agent_repair.ps1 checks actual selected Python and imports, reuses a healthy interpreter or prepares isolated3.11 dependencies, validates Python HTTPS with installed CA, backs up/rebinds the launcher and starts the normal Agent. Only 현시훈PC / 현시훈 can run the repair; running Agents are left untouched. No shared server or business job changes.
- Windows PowerShell5.1: six checks pass (real argv/imports, failure propagation, redaction, launcher rendering, target/TLS/no-delete checks). C# wrapper compile/embedded-resource self-test pass. Actual Hyeon repair and heartbeat are not verified.
- ZIP SHA2569da1478f674fe986122e86cf31dc95082010a11408acc90b30ef462307c9de79; EXEed00a9a3b868548c35405df828f29d5589c9194b657993e56c259267642d0d23. Readme explains execution, runtime changes/backups and Desktop result handoff. Built artifacts remain untracked.
- Next exact start: Hyeon runs the delivered EXE and returns AccountingWeb_Repair_*.json; inspect outcome and105 fresh profile. A new hostname/user-derived Agent ID may differ from the historical ID; verify ownership before binding. Process-running status alone is not server readiness. Common portal502 remains separate.

## 2026-10-27 Hyeon actual 16:18 diagnostic analyzed

- Actual report received: current user's Desktop/AccountingWeb_Diagnostics_현시훈PC_20261027_161843.json, created16:18:41 on Hyeon's172.16.10.18. The diagnostic ZIP was manually handed off after correcting the earlier file-location confusion.
- Version254 files, launcher, requirements/config, protocol and startup registration exist and point to105:3010. Agent processes are empty. Fresh105 read-only profile lookup still shows onlyOct26 10:49:58/v250; no new enrollment.
- At report time105 TCP3010 connected3ms; HTTPS version/certificate endpoints200. PortalTCP443 connected and unauthenticated page302. These do not establish authenticated portal stability.
- Only discovered Python is C:/Python315/python.exe, product version3.15.1; all ten adjacent-site-packages file checks are false. Collector does not test imports, user-site/venv, all registry views or the launcher's selected interpreter. Dependency/startup failure is plausible, not proven.
- Live105 launcher accepts --version-success candidates, runs pip/install and import checks before starting Agent. Historical18 ConnectTimeout matches have no destination/timestamps. No source/service/account changes applied.
- Next exact start: capture actual launcher PYTHON_EXE resolution, interpreter/import/user-site results and pip/startup error/exit metadata on Hyeon's PC; repair the demonstrated failure, then verify fresh254 heartbeat/readiness. Common portal502 remains separate.

## 2026-10-27 15:50 Hyeon setup502; bounded read retry deployed

- User's Hyeon screenshot reportsHTTP502 after "다시 점검". Kim's portal also logged simultaneous setup/jobs502 at15:53:48, proving this is not exclusively a replacement-laptop symptom. This is separate from the fixed app.js blank-screen incompatibility.
-15:52-15:55 checks:105/api/version200/v254/16ms; existing active Agents fresh. Hyeon hah4627/.18 is still the historicalOct26 10:49:58/v250/notready record, with no new registration.105's available access log contains234 Hyeon setup/status responses, all200; recent tails have no traceback. These logs have no per-line time and cannot identify which request IIS failed or prove35's specific cause.
-15:59:21 deployed a scoped workaround: GET /api/setup/status retries502/503/504 twice (350ms/1000ms waits), preserves authenticated arguments, honors cancellation, and leaves final failure visible. NoPOST/upload/ERP/print/install retry or other route retry. Main app.js stays byte-identical, preserving portal adaptation. BackupC:/ERP_DB/deploy_backups/v254_setup_read_retry_20261027_155921; hashes in tmp/setup_retry_20261027_1555/deployment.json.
-18 Node checks pass, including bounded retry, unchanged verified headers, persistent failure,401/POST exclusions and cancellation. LiveKim portal reload, Settings and "다시 점검" complete and return to purchase with normal mailstatus. This does not resolve the proxy root cause or prove Hyeon's Agent installation. No35,shared19443relay,backend restart oraccount mappings changed.
- Asked whether Hyeon ran AccountingWebDiagnostics.exe. User asked whose Desktop; clarified that the JSON is created on HYEON's laptop when the EXE runs there. User should obtain and attach that result; no actual Hyeon JSON received yet. The existing local smoke JSON belongs toKim and must not be substituted.
- Next exact start: inspect Hyeon's attached AccountingWeb_Diagnostics_*.json to identify his installation/startup failure, then repair the demonstrated cause. For recurrent common502, correlate35 IIS/substatus/Win32/time-taken with105 observations when owner access/logs are available; do not guess or bypass that boundary.


## 2026-10-27 14:56 portal blank screen fixed on 105

- Corrected the earlier Storage Proxy hypothesis: live startup instrumentation proved the main `/assets/app.js` never loaded. Portal returned503 JSON ("연결 시스템 화면을 구성하지 못했습니다.") while105 logged200 for that asset. The archived Storage test was not the cause of this production blank screen; do NOT apply the13:17 native-storage patch for this incident.
- Controlled compatibility check: replacing the11:28 app.js SHA cdae70e5... with the exact earlier1e19c81a... restored the purchase screen immediately. The earlier response-parser refactor is incompatible with the portal's source adaptation.35's internal adapter was not accessed; only the input/output incompatibility is established.
- Final fix14:56:13 preserves app.js exactly and loads separate api-response-guard.js before it. This delegates through the installed authenticated fetch transport, validates text API responses, keeps401 handling and upload arguments, and leaves binary downloads intact. bootstrap-guard.js now shows a short reload notice if main-script loading fails, instead of a blank page. No diagnostic response-body fetch remains.
- Backups: C:/ERP_DB/deploy_backups/v254_bootstrap_guard_20261027_144718, v254_portal_compat_probe_20261027_145157, and v254_portal_compat_20261027_145613. Final hashes are in tmp/portal_bootstrap_20261027_1445/deployment.json. No35 edit, backend restart, Agent update, ERP posting, mail sending or printing.
- Verification:14 Node checks passed, including gatewayHTML, malformed200,401, structured business errors, single upload submission, portal transport argument preservation and native Response/binary methods. Live portal purchase43 records, Kimje printer selection, current-PC setup allnormal, and return-to-purchase succeeded. Mail collection advanced through14:59:06 with0failures. One transient setup-statusHTTP503 warning occurred14:58:37; the login/purchase view stayed intact. Do not claim every portal request is now error-free. Graphify rebuilt1733 nodes/4989 edges/116 communities.
- Next exact start: if asked about this blank-screen incident, use the restored portal tab929741438 and verify fresh status; preserve the portal-adapted request helpers during future frontend changes. Hyeon's replacement-PC diagnostic/enrollment remains a separate pending issue. Preserve unrelated worktree modifications and pre-existing frontend deletions.


## 2026-10-27 11:16 reopened incident: intermittent portal502 and Hyeon new laptop

- User reports raw IIS502 HTML in Kim's mail-status summary and Hyeon's setup-check alert; Hyeon installed/executed the package and retried. Corrected the earlier broad "resolved" statement:10:52 proved purchase-screen access and heartbeat only, not all requests or replacement-PC enrollment. User confirms Hyeon's new laptop retains172.16.10.18.
- Fresh105 profiles11:17: Kim.13/Song.15/reum.16/shared243 are254/ready; newkimsanul.17 is254/notready/unbound; Hyeon.18 remains the historicalOct26 10:49:58 profile250 with no new heartbeat. Do not assign another user's unbound Agent to Hyeon. From both this PC and105, .18's22/135/445/3389 time out (local5985/5986 also); no savedRDP credential. User chose to have Hyeon execute a diagnostic file.
- Delivered output/AccountingWebDiagnostics.zip (EXE+README), sourceweb_v1/deploy/AccountingWebDiagnostics.cs. It reads installation paths/startup registration/Python file presence/Agent process metadata/network results and classified log error counts. No credentials, raw logs, business documents, configuration changes or uploads. Creates AccountingWeb_Diagnostics_*.json on Desktop. Compiler/self-test/full current-PC smoke test pass. Await the actual Hyeon result, not the current-PC smoke artifact.
- Confirmed UI bug:requestJson/requestForm converted any non-JSON body to{message:rawText}, allowing proxyHTML to reach alerts/status and HTML200 to masquerade as successful setup data. Static-only fix adds sharedparseApiResponse: short typedHTTP errors, rejects invalidJSON, preserves401 session clearing/JSON business messages, no automatic write retries.12 Node checks pass. Deployed11:28:35 after hash guards+backupC:/ERP_DB/deploy_backups/v254_http_errors_20261027_112835. No backend restart/Agent version change. LiveSHAapp.jscdae70e5004d4e630017dfcf223d202fe40b9f031bb3fa5f4e460597f13a8f8e;indexbc55e8ca39ec7cc1388c76a528e0132d5b4e9ce094f7620d3f5a1f541a3da4c5. Cache query20261027_http_errors.
- Gateway root cause is NOT fixed. A separate portal verification tab showed full IIS502 again around11:30, preventing post-deploy browser acceptance. At11:30:58 backend8081/PID30168 and bridge3010+3011/PID17760 remained listening; direct3010/api/version200/v254. Backend recent logs showsetup/status andmail-status200/no matching server exceptions; this does not establish what35 did with the failed request. Asked user to obtain35 IIS502 sc-substatus/sc-win32-status/time-taken for11:16-11:31;35 remains owner-managed, no access or edits by us.
- Next EXACT start: inspect Hyeon's returned diagnosticJSON and the requested35 IIS evidence, then correct the demonstrated installation/network/proxy cause. Browser bindingportalIssueTab is user's original tab929741348;portalVerifyErrors is a separate verification tab that last showed502. Do not claim complete resolution from intermittent success. Inspect current owner source before further patches; production snapshot/stage/deploy/test artifacts undertmp/portal_incident_20261027_1117. Preserve unrelated local frontend deletions.

## 2026-10-27 v254 portal Agent fix deployed; separate portal runtime blocker

- User approved immediate fixes and asked that identified problems be corrected without repeated permission requests. This authorizes routine fixes in the current scope; retain separate accounting login and preserve business data. Primary agent worked alone.
- v1.0.254 deployed on105. Successful accounting password verification now creates an opaque12-hour browser session, stored only by hash and invalidated by password change/logout. The session pins an owned Agent; a shared public IP/user_id query cannot select somebody else's PC. Missing/ambiguous ownership gives a specific connection message instead of fictitious missing installations. Direct-IP Agent traffic and existing243 execution/output ownership remain intact.
- Initial backup C:/ERP_DB/deploy_backups/v254_portal_session_20261027_085745; final refinement backup v254_portal_session_final_20261027_090039, deployed09:00:54. Final Agent bundle b0df3bf17a17e9f7cd17d7e87f9e17c314679bda18573e0835aa821c369bb900.91 Python and5 frontend checks pass on105. Four active Agents (.13,.15,.16,.243) are254/exact/ready;163 financial states unchanged and SQLite integrity ok. No ERP, document, print or mail test work submitted.
- During browser acceptance the portal changed from /it2-accounting-automation/ to /accounting-automation/ and feature connection1.0.2. Its common runtime1.0.1 fails with Application transport configuration is invalid before accounting login runs. Archived runtime source on105 explicitly requires basePath==='/' + applicationId, incompatible with the current DOM applicationId=it2-accounting-automation/basePath=/accounting-automation. The actual35 source still requires owner review before applying the scoped candidate.
- User confirms172.16.19.35 is managed by the team lead currently using it; a request to that owner is needed. No35 login/access/configuration change or message to the team lead was made. Pending exact action: owner updates common transport's registered-path validation for this accounting alias while preserving application identity, CSRF/storage/cookie checks; then reload and verify actual accounting login/session header/PC/printer route end to end. Candidate/reference are in tmp/portal254, not a completed portal deployment.
- The broken portal JavaScript also let the old form submit credentials in a GET URL. Removed the query from the open address, then deployed a POST-only form with login disabled until its submit handler attaches, plus cache bust. Static-only backup v254_login_form_guard_20261027_090608; applied09:06:10 without backend restart. No credentials recorded in these documents or source; existing logs/history were not altered. Advise user to change the password that appeared in the address through the normal user-controlled flow.
- Browser confirms the guarded portal stays disabled while its runtime fails; direct https://172.16.19.105:3010 still displays the purchase screen after reload. Portal end-to-end acceptance remains incomplete. Hyeon's old172.16.10.18 Agent is still250/offline; he replaced his laptop, so identify its fresh registration rather than assuming the old address. Old121307 remains pending that transition.
- Local focused source/verification stage: tmp/portal254/stage; pre-existing frontend worktree deletions and unrelated changes are preserved. Evidence on105: incoming_migration/release254_verification.json, portal254_acceptance.json, login_form_guard_verification.json. Next EXACT start is the35 portal runtime alias repair, then real browser acceptance and Hyeon registration.

## 2026-10-27 public3010 rollout253;four Agents ready;8081 made private

- User corrected Gimje205 and reported browser access restored. Fresh lookup now matches205 for243 ->172.16.19.105:3010; destination object is now2파트 개발서버. The assistant did not change FortiGate policy. User explicitly authorizes closing old121:8080 and105:8081 once migration is complete; no repeat approval needed for that cleanup.
- At08:32:34 changed only121's forwarding-only runner upstream8081 ->3010 after backup C:/ERP_DB/deploy_backups/redirect3010_20261027_083229.307/path/query preserved.243 immediately reconnected, automatically updated250 ->252, and all preflight checks passed08:34. Original source business/backend/watchdog remain disabled.
- Deployed253 at08:35:29 after backup C:/ERP_DB/deploy_backups/v253_public3010_20261027_083517. Installer now honors explicitly configured WEB_PUBLIC_ORIGIN even when fetched through an old address; no configured origin retains request-origin behavior. Agent default is3010; version bump triggers existing clients' automatic endpoint migration. Runtime WEB_PUBLIC_ORIGIN and due-history links now3010. Bundle4fde8b585d18c647906141ce7ba9a17b501fa4903373328343a33f0dca031359.68 focused tests pass locally, in a clean HEAD-based stage and on105; actual payload coverage/hash verified. Graphify1658 nodes/4408 edges.
-08:38:43:243,Kim.13,Song.15,reum.16 all fresh253/exact bundle/ready and advertise https://172.16.19.105:3010. Read-only resolver confirms Song/Hyeon ERP executor243, original output Agent/IP retained; Kim/reum remain local. Regular auto executor243 is ready. Mail collection completed08:38:00 with0 failures; all163 financial states equal pre253 snapshot, SQLite integrity ok. Public root SHA4aa1961d113015cffe510d51786d1b1afe08d38d51322a36218848960e0afd94 unchanged. No ERP save/replay, generated document, print, or test email submitted.
-105:8081 external access closed08:37:49: backend now listens ONLY127.0.0.1:8081, owned AccountingWeb-HTTPS-Migration105 allow rule disabled. Backup C:/ERP_DB/deploy_backups/private8081_20261027_083737. Management TCP probe:3010 open/8081 timeout. Existing native-bridge3010/3011 continues to use loopback8081; keep this backend running. Target unrelated8080 app untouched. Backend/watchdog enabled; sole due owner WIN-L1NNJRVR4BA/PID38892. Interactive Administrator login dependency remains.
- Remaining: Hyeon172.16.10.18 is offline sinceOct26 10:49:58, old250/old121 endpoint. Keep121's307 ->3010 compatibility only until that PC reconnects or the user explicitly accepts manual3010 installer recovery. Next EXACT start: run/observe Hyeon's existing Agent, verify253/exact/3010 (and output readiness), then stop/disable ONLY AccountingWeb-Migration-Bridge on121 and verify8080 closed. Preserve backup/source/data and management access. Observe next genuine purchase/regular workflow for actual ERP/document/selected-printer output; never replay completed invoices merely to test migration.
- Evidence: target C:/ERP_DB/incoming_migration/{release253_verification.json,private8081_verification.json,migration3010_final_verification.json}; local tmp/server_migration_3010_20261027/ contains baseline,package,clean-stage68-test output and deployment scripts. Earlier sections are historical; current public address is3010 and backend8081 is private.

## 2026-10-27 243 timeout traced to Gimje firewall deny;public3010 confirmed

- User clarified accounting public port is now3010 and supplied a screenshot of the original UI there.08:18-08:19 SSH inspection: https://172.16.19.105:3010/health validates under the original CA and returns healthy252.3010 is node PID22268, D:/PortalConnectedSystems/accounting-automation/feature/backend/screens/connection/native-bridge.cjs; underlying original Python backend PID38896 still listens8081. Preserve both services and the user's3010 public access.
- Exact current FortiGate policy lookup: on Gimje172.17.30.253, source243 ->105 TCP3010 AND8081, ingress6fac_사무용, both match policy11. Full configuration confirms enabled/action deny/send-deny-packet disable, explaining silent timeout. Normal source172.17.30.13 ->105:3010 matches allow155. Policy155 lists .12/.13/.15/.242/.244/.93 but NOT .243. Pyeongtaek172.16.10.253 matches allow117 for243 ->105:3010 and has the return VPN route. Both firewalls SSH remain22;3010 is the accounting web port.
-08:17:49 backend sees243 last_seen2026-10-26T18:11:51, old250/hash58ae, ready=false. No firewall, Agent, backend, queue or financial configuration was modified during this diagnosis. SSH password was used transiently, not saved in scripts/docs/evidence. Read-only CLI evidence: tmp/server_migration_cutover_20261026/firewall_172.*_20261027_*.txt.
- User pointed out policy205. Follow-up inspection confirms205 is enabled/accept, already BEFORE deny11, source243/32 and TCP_3010 correct. Its destination object 전산2파트 개발서버 is actually172.16.10.105/32, while accounting is172.16.19.105. Paired lookups prove243 ->10.105:3010 matches205, but243 ->19.105:3010 matches11. The earlier recommendation to add a policy based on155's missing243 was incomplete and corrected to the user. No firewall changes made.
- Next EXACT start: correct only205's destination reference to a verified172.16.19.105/32 address object after authorization; do not globally change the existing10.105 object without reviewing other references. Keep205's order/source/service/security profiles and11/155 unchanged. Then verify actual243 browser/Agent, align its public endpoint to3010, and require fresh252/exact-hash/ready before shared processing acceptance. Do not replay old invoices for this network repair.

## 2026-10-26 actual105 cutover;243 network acceptance remains open

- Supersedes the earlier forwarding-only state below. External SMTP envelope probe from105 returned250 at18:00:22 (MAIL/internal/external RCPT; no DATA). Read-only IMAP authentication passed. Final source freeze completed18:12:31; target business backend activated18:15:01. Original accounting UI is preserved. Actual WEB/DB/mail collection now run at https://172.16.19.105:8081, not on121.
- Source121 AccountingWeb-Backend and its watchdog are disabled/stopped; the two accounting Startup links are quarantined in the final backup. Source files/env/data remain preserved. Only AccountingWeb-Migration-Bridge runs on old8080, returning307 to105 with method/query retained; no business workers. Target's former forwarding-only Frontdoor is disabled. Target Backend and minutely Watchdog are enabled; Backend retains Administrator Interactive/AtLogon execution, so reboot recovery still needs that login session. Target8080 WorkReportIntegration-Web/node and unrelated services remain untouched.
- v1.0.252 deployed18:23:54, bundle27f1f1a8f4bc360bdb369842eaa414f4734258ca23d9c20e2303c9c799ff0640. Fixed an installer/hash mismatch: deploy/migration_bridge.py was hashed but deployment Python files were omitted from the PC payload. The payload now includes .py alongside .ps1/.md; real archive coverage/hash regression passes.66 focused tests pass locally and on target; Graphify current1655 nodes/4396 edges. Five release source/test files only; unrelated worktree changes retained.
- 19:17:41 verification: all163 invoice status/processor/processed_at/ERP-job/error records match the frozen snapshot; SQLite integrity ok; due sent records unchanged. Sole due owner WIN-L1NNJRVR4BA/PID38896. Natural mail collection finished19:16:56, saved0/failed0. Kim172.17.30.13, Song172.17.30.15 and reum172.16.10.16 are fresh252/exact bundle/ready. Hyeon's Agent172.16.10.18 was already offline since10:49:58.
- Remaining blocker: shared243 Agent last seen18:11:51 on250. Agent log reports TCP ConnectTimeout to105:8081, and an independent browser request on243 still gives ERR_CONNECTION_TIMED_OUT after user's firewall change. Target NIC capture19:15:10-19:15:35 sees TCP8081 traffic from .13/.15/.16 but ZERO packets from172.17.30.243. This localizes the failure before the target NIC; exact blocking device/rule is not established. Windows inbound accounting rule already allows TCP8081 from172.16/16 and172.17/16. Requested middle-firewall allow/deny match for source172.17.30.243 -> destination172.16.19.105 TCP destination8081, source portAny. Temporary pktmon capture/filter removed and firewall logging restored. No invoice replay, ERP save, print, or extra test email.
- Recovery snapshot: source C:/ERP_DB/migrations/20261026_142216_to_172_16_19_105/final_20261026_181149, final_data.zip154424944 bytes/SHAdeea4b348365dbd1d73a3e38684dd55502e799d6e25d66d6720bac8b7f58b031,6957 files/163 invoices. Target pre-v252 backup C:/ERP_DB/deploy_backups/v252_payload_20261026_182346. Target evidence in C:/ERP_DB/incoming_migration/{activation.json,payload_fix252.json,migration_verification_latest.json,243trace_1915.txt,v252_tests.txt}. Local current scripts tmp/server_migration_cutover_20261026/; older preview-era scripts are superseded.
- Next EXACT start: check243's TCP8081 firewall policy match, repeat remote browser/Agent connection, then require a fresh252/exact-hash/ready heartbeat and read-only Song/Hyeon/regular routing checks. Do not mark shared processing verified or replay old invoices before this passes. Rollback must first freeze/snapshot current105 and sync NEW accepted data back to121; never restore a stale source snapshot or run two business schedulers.

## 2026-10-26 original web restored on105;121 remains authoritative

- User rejected the unrequested custom migration preview. Removed that feature and restored the original accounting UI/API behavior. Do not replace the application with a separate preview/dashboard during migration.
- Public https://172.16.19.105:8081 now forwards to the live https://172.17.39.121:8080 backend. This is an operational front door, NOT completed backend migration. Existing121 source/config/backend/watchdog remain unchanged/enabled; all real data, ERP, printer and mail processing are still authoritative there. No financial action/print/test email was submitted for verification.
- Target task AccountingWeb-Frontdoor is SYSTEM/AtStartup/running. Action C:/ERP_DB/run_accounting_frontdoor.ps1 launches private Python C:/ERP_DB/runtime/Python311/python.exe with C:/ERP_DB/migration_frontdoor.py, upstream121:8080, public8081 and new105 TLS leaf/old trusted CA. It imports no accounting workers. Proxy preserves request method/body/query, source Host and original client IP; source Host keeps Agent installers pointed at121 while121 is authoritative.
- Target AccountingWeb-Backend is DISABLED/stopped. Its copied v251 source is restored to pre-preview bundle b75d45d94fdffe2698f9a87af2ec6391e6f2a3de95a9a1ec9d38d2b71f1197b5, .env WEB_HOST127.0.0.1/WEB_PORT8082/BACKEND_BACKGROUND_ENABLED0, preview flag removed. Source remains v250/bundle58aeebf421c6698cf5affab8d8cd1029fa81fc98a01d5ff1e4a6dfcb43d97d88. Target8080 WorkReportIntegration-Web/node PID27260 untouched.
- 16:42:55 frontdoor_acceptance: root/app.js/styles.css/sw.js byte-identical to121; actual original login and20 purchase rows render without page errors. Direct access from management172.17.30.13 resolves correct rlckd9646/Kim Agent and ready=true, preserving printer/owner routing. Browser QA used that same client identity and clicked no business action. 65 focused tests pass. Graphify rebuilt1654 nodes/4391 edges/115 communities; intentional deletion of the unrequested feature required backed-up force export after the shrink guard refused a normal update.
- Backup before correction: C:/ERP_DB/incoming_migration/before_original_restore_20261026_163929 (old target env, six preview-era files, task XML and moved removed files). Latest source online data backup remains C:/ERP_DB/migrations/20261026_154801_to_172_16_19_105; copied target snapshot163 invoices/6 users is15:48 point-in-time, not current authority. Local correction evidence/scripts/screenshots tmp/server105_restore_original_20261026/; target frontdoor_activation.json/frontdoor_acceptance.json/frontdoor_final_state.json/original_web105.png in incoming_migration.
- Full backend move still needs new SMTP egress59.13.157.31 relay authorization (last externalRCPT550; source59.1.29.245 accepts250). Keep source service and relay authorization. Do not claim forwarding is a completed migration or run duplicate schedulers.
- Next EXACT start: retain working public105 frontdoor and121. Prepare/verify the copied backend privately on127.0.0.1:8082 with background0 after SMTP is usable; then idle-source freeze/final sync, stop105 frontdoor only for the final8081 port handover, enable new backend alone, and verify Agents/owner/printer/due dedup/natural collection. Preview-era scripts under tmp/server_migration_20261026 still assume73 tests/MIGRATION_PREVIEW/8081 backend and MUST be adapted before use; do not run them blindly against the current frontdoor. Preserve original source/backups and existing UI throughout.

## 2026-10-22 purchase execution on 243

- User explicitly requested a current-version backup followed by a routing change because Song Myeonghak's purchase work repeatedly fails. Primary agent worked alone; other accounts retain local purchase execution.
- Before edits, backed up operating v1.0.249 source/config, SQLite, and queue to `C:/ERP_DB/deploy_backups/20261022_083705_v1.0.249_before_purchase243`. Source archive SHA-256 `298fb5f0d8cc5457c2f39d8a98cb60ebb4042ae77b8c40d13975756aca1a606d`; 159 files, ZIP integrity/hashes checked, SQLite integrity ok. Local immutable source copy: `tmp/purchase_executor_20261022/production_v249.zip`.
- v1.0.250 deployed at 08:43:32 KST. `PURCHASE_SHARED_USER_IDS=tuy1120`, target `DESKTOP-55LQ6BN-TEST` / `172.17.30.243`. Purchase ERP, one-click, and cash-disbursement generation run there; caller identity and chosen output Agent/printer remain attached to the original request. Existing regular processing keeps its settings and synchronous Agent queue.
- 55 focused tests passed in the working tree, clean focused-commit stage, and operating-server stage. Compilation passed. Graphify refreshed to 1,624 nodes / 4,337 edges / 111 communities. Production health is v250; expected bundle `58aeebf421c6698cf5affab8d8cd1029fa81fc98a01d5ff1e4a6dfcb43d97d88`. At 08:44:50 KST, 243, Song, reum, and hah4627 all reported v250 with that exact hash and ready=true. Live routing resolves Song to 243 and both other users to their original PCs.
- No historical purchase was replayed, invoice status changed, print submitted, or test email sent. Live read-only #267 payload check yields P3 / 2026-10-13 / three purchase rows. Its completed status is retained.
- Final 08:45:16 verification confirms all 12 deployed files, enabled backend/watchdog, and unchanged status/processor/processed_at/ERP-job/error fields for all 159 invoice rows. Next exact starting point: observe one genuinely new Song-account purchase through 243. There is no eligible new pending purchase to use as a safe real ERP-save test; do not replay completed #262/#267 or voucher-attached #272 for verification.

## 2026-10-21 expense-report fix deployed and #272 regenerated

- User requested diagnosis and then explicitly instructed implementation. Primary agent worked alone. Fixed current-request completion/path detection and calendar-valid display dates; v1.0.249 was deployed at 13:32:03 KST after backup to `C:\ERP_DB\deploy_backups\20261021_133152_v1.0.249_expense_report`.
- Agent document generation succeeds, but `api_generate_expense_report` reads `refreshed.get('expense_report_pdf_path')` at the top level. `get_invoice` exposes that metadata inside data/raw. The handler also ignores a done job, so it waits 120 seconds and logs/returns HTTP 408 after a successful upload. At 13:14:17, ten #272 expense jobs were done and eight older requests had emitted false timeouts. Latest upload job: `941b2f47-2171-499c-a14b-9decd4ff4a6c`.
- A second bug affects the document itself: stored invoice_date is valid `2026-10-20`, but `output_set._display_date` splits October into month 1/day 0. The inspected existing print-set PDF visibly says `2026. 01. 00`. Unmodified source reproduces October/November/December as January day 00/01/02. Original dates and document files were not edited.
- Existing PDF was downloaded through the already-completed output job, checked by text and full-page rendering, and retained byte-for-byte as `output/pdf/expense_report_272_observed_20261021.pdf`: one portrait A4 page, 44,421 bytes, SHA-256 `ec0d6a5202d51a0b12865d1a2e9433c6d1a822f7e0f9b7846742f213f48ecac3`, author 현시훈, amount 193,100. This is the previously prepared print-set copy; latest source uploads are separately confirmed by their job/metadata records. It is evidence of the bad date, not a corrected deliverable.
- The corrected endpoint checks the nested invoice metadata, matching upload job ID, current job completion, and an actual PDF file; old files cannot satisfy a new request and Agent errors remain visible. Date display reuses the existing validated date parser, supports all months/separators, rejects invalid nonempty dates, and retains the established blank-date default. Unrelated output_set.py changes are preserved.
- Verification: 28 focused tests passed both in the working tree and in a clean focused-commit stage; 13 new tests passed in the server deployment stage. Compilation passed. Graphify updated to 1,569 nodes / 4,217 edges / 104 communities. Production baseline source hashes matched the pre-edit local copies before deployment; watchdog was paused for the swap and restored afterward.
- The purchase row remains error from a separate 13:02 ERP third-row vendor relationship failure. A voucher was manually attached at 13:05, and an existing four-document print job completed 4/4 at 13:06:36. Do not use this document-generation diagnosis as authority to replay ERP or resend those pages. Previously diagnosed #267/#269 now appear completed at Oct 20 13:56:29 by intervening user/server actions; this session did not perform that recovery.
- Management connection recovery: sshd was already running on default port 22; the existing `Accounting WEB SSH - management PC only` rule allowed 172.17.30.13. Added only the current work PC 172.16.10.15 while preserving that address; SSH then connected. User's RDP client to 172.17.39.121:6389 was closed. The preferred Windows helper failed with native-pipe errors; direct Windows control was used after the user insisted on agent-side inspection. No SSH configuration or wider firewall rule was changed.
- Target Agent 현시훈-현시훈PC / 172.16.10.18 reconnected on v1.0.249 and exact production bundle `cff7bd992dece12c03cfcbe74f9daa42892cfa40fcd6f0b0aac52a02a694be3e`. One real expense-report request for #272 completed HTTP 200 in 37.61 seconds, job `eddcbb1e-442e-4e03-b819-2815d0f94801` done. Original invoice status/processed_at/ERP job remained unchanged; no ERP replay, added print, or email was issued.
- Corrected PDF and the existing output-set expense copy now match: one portrait A4 page, 44,418 bytes, SHA-256 `3edf9964a11711b0964d4d9cb39c059395bd19fb555566d6834fcceb312a54e5`. Full-page/text inspection confirms 2026.10.20, 193,100 KRW, author 현시훈, and unclipped layout. Deliverable `output/pdf/expense_report_272_corrected_20261021.pdf`; deployment proof and `invoice_272_expense_recovery.json` are in the server backup; local investigation evidence remains under the same tmp directory.
- Next exact starting point: observe the next normal user-initiated report generation on v1.0.249. #272's pre-existing ERP row-3 vendor failure is separate and remains recorded; its manually attached voucher is not authority to replay ERP automatically. The 현출 repair and regeneration are complete.

## 2026-10-12 Daou date repair deployed; ERP retry awaits 243 Agent

- User reported Daou regular processing failure followed by an unnecessary issuance request despite receipt. Invoice #259 was collected at 10:32:33 KST for D1, 3,652,000 KRW; its original PDF visibly states 2026-10-11.
- Root cause and reproduction are recorded in DEBUG I-050. The stored invalid date caused both ERP header failure and the noon false-missing report. Complete invoice logs/terminal queue evidence show the sole automatic job stopped at accounting-date verification before grid entry or save.
- User approved the repair and chose the original 243 PC for retry. Primary agent/current model worked alone. Deployed v1.0.248, restored every malformed #259 date field to 2026-10-11 without changing the original PDF, and verified its ERP payload date and due report `수신완료/ok`. Other recent regular #258/#256/#255 have valid dates.
- Verification: 12 date tests locally/on server, three self-update/install-root tests locally/on server, Python compilation, installer PowerShell parsing, deployed SHA-256 checks, HTTPS health, and final Graphify rebuild (1,541 nodes / 4,047 edges / 106 communities). Backup `C:\ERP_DB\deploy_backups\20261012_143246_v1.0.248_invoice_date` includes source, secret environment, SQLite snapshot, original #259 row, and repair/deployment proofs.
- During verification, the existing Agent installer repeatedly removed the development `web_v1`/`manager_server` folders. Fixed self-update to pass its actual installation root; installer respects that override and checks cleanup targets. Current-PC Agent/startup/protocol/manual launcher now use `%LOCALAPPDATA%\AccountingWebAgent\1.0.248`; final bundle hash `124795088411410c8a3f5267ef6feef963d68542cf84123f3b30eca089a196e1`. Preserved unrelated source changes; restored the initially clean coordinate regression file removed by the old updater.
- One retry job `d91c7b9c-958f-4c17-8ff5-33e6fa4aeff1` was submitted at 14:59 KST for #259 only, targeting `DESKTOP-55LQ6BN-TEST` / `172.17.30.243` and Pyeongtaek output. The 243 profile still last reports 10:34:13; retry completion, ERP voucher, and physical output remain unverified. No duplicate retry or additional vendor-request email was issued.
- Next exact starting point: when 243 Agent reconnects, verify v1.0.248/final hash, follow that existing retry through correct date, vendor verification, one ERP save, voucher PDF, and two-file Pyeongtaek spooler evidence. Do not enqueue a second job while this retry is pending or after save.

Updated: 2026-08-31

## Current objective

Keep the 1.0.237 operating server reliable, including end-to-end mail collection, ERP entry, and document output.

## Status

The purchase-mail retry/log repair is deployed on `172.17.39.121`; HTTPS health reports version `1.0.237`. The only real deferred failure, SmartBill UID `1087`, was recovered as invoice `#220`, completed ERP, generated its voucher PDF, submitted both output files to the Pyeongtaek printer, and sent the result email. New one-minute mail checks complete without being misclassified as failures.

## 2026-08-24 Zoom expense-report recovery

- Zoom `#212` was not blocked behind Etech. Its automatically queued expense-report jobs repeatedly failed because the active Excel printer driver rejected `PageSetup.PaperSize = xlPaperA4` with COM error `-2146827284`.
- Excel page setup now treats that driver-specific setter as optional, preserves portrait orientation, print area `$A$1:$R$20`, and one-page fit, then vector-normalizes any non-A4 result to exact portrait A4.
- Automatic Zoom generation retries are limited to one attempt per 600 seconds after a queue/failure timestamp; manual requests remain immediate.
- Local and operating-server verification passed 11 focused tests. Deployment completed at `2026-08-24T09:51:02`; backup `C:\ERP_DB\backups\zoom_expense_fix_20260824_095043`, backend PID `7484`, bundle hash `5c25d508c1471269ad3230704e860a979ec2c89c897b2c94cca228ce26ffa536`.
- Target Agent `DESKTOP-55LQ6BN-TEST` reported that exact bundle hash before the live retry.
- Generation job `5064f4ad-67e8-48c3-82d3-9918e03c5f62` completed at 09:55:22. The server report is 31,746 bytes, SHA-256 `E884180C886685DB3D420BB50445AFFA0BE7F741773B034F2D845368BA0B2ED2`, one exact `595.28 x 841.89` portrait-A4 page, and the rendered form has no clipping or overlap.
- Output job `2477e07e-9807-4464-b091-330910d4302c` completed at 09:56:25: the Zoom billing PDF and cash-disbursement PDF were each submitted once to `평택 프린터 (172.16.10.172)`, with `2/2` success and two verified Windows spooler submissions. Invoice `#212` is now complete.

## 2026-08-24 duplicate-noon-sender repair

- Mail source inspection tied the stale message to PID `3836` on `WIN-2H29RFPBUMN`, so the canonical-host check alone could not stop the duplicate.
- The server contained two generations of orphaned multiprocessing workers. PID `3836` inherited a listener from dead parent `1696`; PID `3748` inherited the remaining `127.0.0.1:8080` listener from dead parent `10128`.
- Both stale workers were stopped, the obsolete Common Startup link was moved recoverably to `C:\ERP_DB\backups\duplicate_due_fix_20260824_083859`, and one canonical startup link now targets the Administrator project.
- The scheduler now acquires `C:\ERP_DB\regular_due_sender.lock` before starting. Status exposes its lock owner, and outgoing mail records sender host/PID headers for future attribution.
- Final exact-source deployment completed at `2026-08-24T08:47:59`; backup `C:\ERP_DB\backups\duplicate_due_fix_20260824_084742`, backend PID `9940`, six focused tests passed, import passed, and the final listener set is only `0.0.0.0:8080 / PID 9940`.
- No test email was sent. Acceptance remains observation of exactly one message at the next real noon run.

## 2026-08-21 deployment and repair

- Global authenticated-user document-author resolution is live in `app.py`, `setup_state.py`, `worker.py`, and `models.py`. Full login IDs, exact display names, and unique legacy prefixes resolve canonically; Agent/machine IDs no longer become authors.
- The noon alert is live only when explicitly enabled on canonical host `WIN-2H29RFPBUMN`. The next real 12:00 run still needs observation to confirm that only one message arrives.
- Main deployment completed at `09:54:20`; backup `C:\ERP_DB\backups\document_actor_fix_20260821_095410`, backend PID `7608`, import/database checks passed, and six focused tests passed.
- Historical repair completed for `#176=구름`, `#179=구름`, `#180=김기창`, and `#205=현시훈`. Old reports were backed up; `#205` retained status `오류` and ERP was not rerun. Initial repair printing verified `4/4` spooler submissions.
- PDF QA found that print area `$A$1:$R$42` included 22 empty rows and shrank the form. The user confirmed the required physical output direction is portrait, not landscape.
- Final global layout is `A4 portrait`, print area `$A$1:$R$20`, one page, width `595.20`, height `841.68`. Deployed helper SHA-256: `1C1DE7EBD4DBA4EEE4221760DD7AAEF2388EECC88909A1255F7536008BF27C9F`; final backend PID `7360`.
- Both generation agents (`reum-reum`, `김기창-김기창`) reported current bundle hash `0e098d8e0aae449d15667d2b161d67eba49bd8d70e4cfd7c795b5d0a718db608` before regeneration.
- The interim landscape print job `ab3d3fc6-8351-4586-9e91-2a0c9e206452` completed `3/3` but was superseded after the user clarified that portrait output is required.
- Final portrait reports were regenerated without ERP or printing at `10:29:45`. Server validation passed for `#176`, `#179`, and `#180`: portrait one-page A4, authors `구름`, `구름`, and `김기창`, and `print_skipped=true`. No additional sheets were submitted after the direction correction.
- `#205` remains `오류 / 현시훈 / 기존 ERP 처리 오류 유지`; `#206` and `#207` remain `처리완료 / 구름` and were not duplicated in the final layout pass.

## Expense-report correction (2026-08-14)

- Root cause: the frontend sent the hard-coded processor `WEB v1.0`; backend fallback reduced Agent ID `reum-reum` to `reum`, so the document author was not resolved from login user `reum0009` to display name `구름`.
- Corrected rows: `#206`, `#207`; both now expose `processor=구름` and `expense_author=구름`.
- Regenerated uploads: `codex-expense-author-206-da729432-7f93-4a30-ad89-95c853af3cc3` and `codex-expense-author-207-a83ceb8d-1ee5-44e7-956a-4d96c79ae7bb`.
- Server files: `C:\ERP_DB\expense_reports\206\04_현금출금결의서.pdf` and `C:\ERP_DB\expense_reports\207\04_현금출금결의서.pdf`; prior copies remain as timestamped `pre_regen` backups.
- Individual PDF-save job `34e81b82-6e0a-460f-825b-f8af9a67ddc4` completed for both reports.
- Print job `3ef76859-c824-421d-96fa-4ecb493e6d3f` completed `2/2`; Windows spooler submission was verified for both one-page A4 reports.
- QA copies: `output/pdf/expense_report_206.pdf` SHA-256 `ca7c23c85ab44ef3b90a09e4f0e70c55dfd1603411ed04f45825b237009438e2`; `output/pdf/expense_report_207.pdf` SHA-256 `84733a46829340da42a20fc2bfa699e0dd07e59c07d3ba72605dfb02a919d6e9`. Both contain `작성자 구름` and no `reum` text.
- Permanent source fix is deployed: authenticated user identity is canonicalized server-side and machine/Agent IDs are rejected as authors.

## WEHAGO incident resolution (2026-08-14)

- Root cause: the crawler treated a late Duzon preview as absent, scanned the Chrome UI tree before checking the preview title, and mishandled the native Save As workflow.
- Fix: keep `WehagoPrint.exe` alive, detect the preview by title, click the native PDF control in the server session, skip the obsolete extra print click when Save As opens directly, and use synchronous Win32 messages for filename/save controls.
- Production deployment: 1.0.228 source commit `e0a8ebf`; verified deployment PID 11160 and SHA-256 `164fc90d2cbaa106cb5d01cff0d84f3762fd4a17f1121edeb23f73a786b8e5e6` for `portal_wehago.py`.
- Live retry job `0f382cd4-db29-4225-980f-0f0930c22aa0`: target 1, failures 0, duplicate 34. The target invoice was correctly recognized as existing invoice ID 198.
- Retrieved server PDF: 169,685 bytes, one page, Producer `Developer Express Inc. DXperience (tm) v15.1.7`, approval `20260810-41000096-48917566`, management ID `TX2026083821631`, SHA-256 `ea779d542a293ed4c7d263360e79924a662f5e657230292fd810d7e40f363afb`.
- Manual-normal comparison: same producer, page count, identifiers, and extracted text length; no WEHAGO web-status markers; 2x rendered pixel RMS below 0.102 per channel.
- Focused fixes and deployment updates are published through remote commit `9d9f9b6`.

## Current baseline

- Active product root: `web_v1`.
- Actual WEB/Agent version: `1.0.228`.
- Architecture: operating-server FastAPI coordinator plus manager-PC Agent for ERP GUI, Excel, and printer work.
- Active crawler package: `tax_crawler`; ERP execution dynamically reuses the manager v6.2 source under `manager_server`.
- U+ routing is active. The ERP API/DB RFP describes a future target state, not the current GUI-Agent implementation.
- The worktree still contains extensive unrelated user changes; they remain preserved and outside this task's release scope.

## Completed in this session

- Restored the complete static frontend, preserving the newest verified `index.html` and `app.js` behavior.
- Restored the required setup `.cs/.exe` artifacts from byte-identical Git content.
- Included the verified `web_v1/backend/zoom_billing.py` imported by `mail_collector.py`.
- Established `SESSION.md`, `TODO.md`, `DECISIONS.md`, and `DEBUG.md` as the compact current handoff; labeled older state documents as historical.
- Corrected current architecture, version, U+ status, deployment prerequisites, and ERP RFP scope in documentation.
- Added Graphify/local-artifact exclusions and regenerated the graph from 64 active code files.

## Verification

- Python compile passed for Zoom billing, mail collection, backend app/worker/output-set, Agent, and crawler entry modules.
- JavaScript syntax passed for `app.js` and `admin_db.js`.
- Frontend DOM mapping passed: all 84 static IDs referenced by `app.js` exist; four unmatched selectors are runtime-generated elements.
- Required frontend/setup/Zoom assets and version `1.0.228` were confirmed.
- Graphify regenerated to 1,384 nodes, 3,828 edges, and 42 communities after the Zoom resilience change.
- `git diff --check` passed for the task-owned changes.

## Known verification boundary

Live FastAPI restart/health, Agent self-update, Excel report generation, report upload, output-set construction, Pyeongtaek printer submission, and Windows spooler verification were performed. Installer download and an actual ERP GUI-entry cycle were not rerun because this correction must not duplicate ERP work.

## Next start point

Observe the next 12:00 regular-due run and confirm that exactly one status email arrives from the canonical sender. Also monitor the next genuinely new WEHAGO invoice and confirm that it creates a new DB row rather than taking the already-verified duplicate path.

## Release handoff

- The duplicate-noon-sender singleton repair is published on `origin/codex/regular-due-singleton-20260824`; it includes the focused runtime, startup protection, tests, and session records.
- The Zoom Excel-PDF resilience and retry-throttling repair is published on `origin/codex/zoom-expense-a4-20260824` with the focused source, tests, and session records.
- Cash-disbursement layout source plus current session records are published on `origin/codex/expense-layout-20260821`; the branch tip is the final portrait correction. The earlier landscape state is superseded. No force push or dirty-worktree rebase was attempted.
- Focused reconciliation changes are published on `codex/reconcile-state-20260812`.
- `origin/main` is currently `9d9f9b6` and includes the independently added `excel_voucher_web` subsystem plus manager-side changes.
- Main was not force-pushed, and the dirty 1.0.228 worktree was not auto-stashed/rebased. Before integrating the branch into main, compare the two active product lines and regenerate Graphify from the chosen combined tree.

## Gemini purchase-analysis upgrade (2026-08-24)

- Purchase-document AI analysis now uses the maintained `google-genai` SDK with configurable model `gemini-3.7-flash`; the legacy `google-generativeai` path was removed.
- The rotated API key exists only in the operating server's backend `.env`. It is not stored in source, tests, session documents, or Git history.
- The operating-server certificate chain required Windows trust-store integration. `truststore.SSLContext` is now supplied to the SDK so the production network can validate Google's endpoint.
- The first deployment attempt failed its SDK model probe with `CERTIFICATE_VERIFY_FAILED`, restored the source/environment backup automatically, and restarted the prior healthy backend.
- Final deployment completed at `2026-08-24T11:55:49`; backup `C:\ERP_DB\backups\gemini37_20260824_115520`, backend PID `8568`, and sole listener PID `8568`.
- Production verification passed: 13 focused tests, SDK model lookup `models/gemini-3.7-flash`, a live JSON generation request, external HTTPS `/health`, and regular-due scheduler/process-lock ownership.
- Focused source commits `019f2a8` and `c6ec23f` are published on `origin/codex/zoom-expense-a4-20260824`.
- `graphify update .` was attempted after the code change but declined to replace the existing graph because the regenerated node count shrank unexpectedly. Existing graph outputs were left for a later clean-tree rebuild.

## Next exact starting point

Observe the next purchase case that contains items the fast parser cannot classify and confirm its saved analysis records `analysis_ai_model=gemini-3.7-flash`. Also confirm the next real 12:00 regular-due run sends exactly one status email.

## Gemini 2.5/3.7 sample comparison (2026-08-24)

- Read-only comparison used purchase invoices `#159`, `#207`, and `#208` with identical tax/quote PDFs, prompt, fast-parse context, and JSON mode. No invoice row was updated.
- The rotated key cannot call `gemini-2.5-flash`: all three requests returned 404 because the model is unavailable to new users. Historical stored Gemini results were used as the 2.5-era baseline because the pre-upgrade source hard-coded that model; `#207` includes later manual account edits and is not a pristine raw baseline.
- `gemini-3.7-flash` succeeded for all three samples. Target supply, tax, grand total, and summed item supply matched exactly in every sample.
- Material improvement: `#159` historically treated the RJ-45 `[100개]` package notation as quantity 100, while the quote's actual order quantity is 2; 3.7 returned quantity 2. `#207` still expanded each quantity-2 product into two quantity-1 rows. `#208` matched the historical result.
- All three quotes contain delivery-fee and free-delivery rows that net to zero; 3.7 correctly omitted both adjustment rows from ERP items.
- Critical deployment finding: `google-genai` file upload raises `UnicodeEncodeError` when a Korean source filename is placed in the multipart header. The comparison succeeded only after copying each source to an ASCII-named temporary PDF; the production repair and verification are recorded below.

## Gemini Korean-filename fix deployment (2026-08-24)

- Final deployment completed at `2026-08-24T13:53:53`; backup `C:\ERP_DB\backups\gemini_filename_fix_20260824_135253`, backend PID/listener `6568`.
- Fourteen focused tests passed on the operating server. Read-only production `_ai_parse` verification used Korean-named invoice `#208`, returned three items through `gemini-3.7-flash`, and matched supply `228,527`, tax `22,853`, and total `251,380`.
- Verification confirmed one production-function call, complete temporary-directory cleanup, no invoice DB write, external HTTPS health, sole 8080 listener, and regular-due scheduler/process-lock ownership.
- A final browser check opened `https://172.17.39.121:8080/` and rendered the production UI. Port 8080 is HTTPS-only, so a plain HTTP probe returning an empty response is expected and is not a backend outage.
- SDK calls are bounded to a 60-second request timeout and two total attempts. The verifier does not wrap `_ai_parse` in another retry loop.
- Source and operational records are published on `origin/codex/gemini-filename-fix-20260824` through commit `959d548`.

## Next exact starting point after deployment

Observe the next genuinely unknown purchase item and confirm its saved row records `analysis_ai_model=gemini-3.7-flash`. Separately add a deterministic test case for a non-zero discount line such as `-6,730원`; the three historical comparison quotes only contained net-zero delivery adjustments.

## Executive system PPT draft (2026-08-25)

- Created a 14-slide executive-facing draft at `output/회계업무_자동화_WEB_시스템_소개_초안_v0.1.pptx`.
- The deck covers the agenda, system overview, four concise feature slides using real operating screenshots, daily and exception operator manuals, a conservative time-saving calculation, annualized impact, and a realistic external-development estimate.
- Read-only operating snapshot used in the draft: 100 invoices over 2026-05-12 through 2026-08-24; 73 regular, 27 purchase; 97 complete, 2 waiting, 1 error; 30,676 invoice-log rows.
- Time model is explicitly labeled as a pre-interview assumption: regular 20 to 5 minutes, purchase 35 to 8 minutes. It yields 30.4 hours saved per 100 cases and about 105.7 hours, or 13.2 eight-hour workdays, annualized at the observed volume.
- External-build planning range is `KRW 55-80 million` plus VAT/server/licenses, with annual maintenance `KRW 6-12 million`; the deck notes that this is a planning range based on 2026 KOSA applied-SW wage data, not a vendor quote.
- Verification: `python-pptx` reopened all 14 slides, every slide contains a `[Sources]` speaker-note block, PowerPoint opened the deck and exported 14 PNGs at 1600x900, and all rendered slides were visually inspected at full size. The skill-provided `slides_test.py` could not run because its optional `numpy` dependency is absent.
- Build and QA sources are retained in `output/system_overview_ppt_draft/`; no production code, database row, ERP job, email, or deployment state was changed.
- Added generated `output/` to `.graphifyignore` and rebuilt Graphify after the expected removal of the draft-builder nodes: 1,383 nodes, 3,850 edges, and 42 communities.

## Next exact starting point after PPT draft

Collect executive/operator feedback on terminology, measured per-case handling time, preferred company branding, and whether the cost slide should remain in the main deck or move to an appendix. Apply those choices to v0.2 without changing the evidence snapshot unless a new measurement is supplied.

## Executive system PPT revision v0.2 (2026-08-25)

- Rebuilt the executive deck as 12 slides at `output/회계업무_자동화_WEB_시스템_소개_v0.2.pptx`; v0.1 remains preserved.
- Replaced every reused/user-provided browser image with new clean captures that exclude Chrome tabs, address bar, and bookmarks: accounting mail, regular receipt history, and the live Compuzone quote.
- Removed error-log/retry content and reframed the main story around usefulness, automatic document interpretation, ERP/document-set output, time reduction, direct labor savings, and external replacement value.
- Added actual generated ERP voucher `#180` and cash-disbursement report `#180` as output evidence.
- All slide titles render on one line. PowerPoint reopened the file and exported 12 slides at 1600x900; all slides were inspected individually and in a montage.
- Final validation passed: valid PPTX ZIP, 12 slides, `[Sources]` notes on every slide, no title newline, and PowerPoint COM reopen count 12.

## Next exact starting point after PPT v0.2

Use measured operator handling times to replace the disclosed planning assumptions when available. Otherwise the deck is ready for executive review without any production-code or deployment change.

## Executive system PPT revision v0.3 (2026-08-25)

- Corrected the labor model so automation elapsed time is not counted as operator work; post-adoption hands-on time is one minute per case for click and result confirmation.
- Regular volume uses completed June/July production months at 20 cases/month, or 240/year. Purchase volume uses the user-supplied operating average of 250/year, for 490/year total.
- Revised annual impact: 225.8 hours before, 8.2 hands-on hours after, 217.7 hours or 96.4% saved.
- Direct labor is now a floor based on the official 2026 minimum wage of KRW 10,320/hour: KRW 2,246,320/year.
- External rebuild and outsourced-maintenance ranges were removed from main ROI and placed in an appendix as replacement-market references, not current operating costs.
- Final deck: `output/회계업무_자동화_WEB_시스템_소개_v0.3.pptx`; 13 slides, all titles one line, all notes sourced, PowerPoint reopen/render verification passed.

## Next exact starting point after PPT v0.3

Obtain the actual annual cash operating/maintenance cost. Compare it with the KRW 2.246 million direct-labor floor; quantify deadline/error/continuity value only if management requires a fuller ROI.

## Executive system PPT revision v0.4 (2026-08-25)

- Removed the duplicated metric summary and merged system introduction/process into one `원클릭 회계처리` slide.
- Reduced the deck from 13 to 12 slides. Slide 3 contains no time or cost metrics; those appear only on `연간 업무시간 절감` and `연간 인건비 절감`.
- Replaced sentence-style titles with concise functional titles across the deck.
- Simplified the cover metrics into four automation-scope labels: automatic receipt, AI analysis, ERP input, and document output.
- Final deck: `output/회계업무_자동화_WEB_시스템_소개_v0.4.pptx`; valid 12-slide PPTX, all titles one line, all source notes present, PowerPoint reopen and 1600x900 render QA passed.

## Next exact starting point after PPT v0.4

Use v0.4 for executive review. Only revise operating-cost economics after the actual current annual cash operating cost is supplied.

## Invoice #209 Compuzone diagnosis (2026-08-26)

- Read-only production inspection covered invoice `#209` and both failed purchase jobs `d9cc4929-8e37-420c-9f35-09991cd3e310` and `f5f0b54e-441f-48d7-91c2-2718ed102f4c`.
- The purchase payload correctly builds four rows: fixtures, supplies, input VAT, and `가지급금(업체)`. Compuzone's intended vendor lookup value is the correct supplier business number `106-81-83458`.
- The management-item defect is state/focus validation: rows 3 and 4 reuse an already-open vendor popup, assume its default search-box focus, run a fixed keyboard sequence, and report completion without reading back the selected vendor.
- The terminal job failure is separate: both runs sent Ctrl+S, then RD Viewer and the Windows print dialog timed out, so no ERP voucher PDF was created. The print helper swallowed the timeout and only the backend's missing-file check marked the job failed.

## Next exact starting point after #209 diagnosis

Before any retry, confirm in K-System whether either Ctrl+S created a saved voucher. If implementation is approved, make vendor selection row-scoped and read-back verified, make print/viewer failure fatal at its source, and apply an appropriate fast profile to purchase tasks without removing critical field checks.

## Invoice #209 purchase ERP safety/performance fix (2026-08-26)

- Preserved the pre-change files under `tmp/erp_purchase_fix_backup_20260826_091706`; SHA-256 verification matched every copied source.
- Purchase tasks now use a dedicated interactive fast profile on ordinary operator PCs. The 243-PC `regular_auto` profile is unchanged.
- Vendor management values are selected from a newly opened row-scoped popup by exact 10-digit business-number match. The prior blind `Tab/Down/Up/Enter` sequence was removed.
- A failure after Ctrl+S now raises `[ERP_SAVE_CONFIRM_REQUIRED]`; the web API blocks a direct retry until an operator checks K-System and explicitly returns the invoice to waiting.
- RD Viewer, print-dialog, and PDF-save failures are no longer reported as success. Progress-event chatter and redundant purchase-only UI scans were reduced.
- Verification passed: Python compile, all 11 discovered `web_v1/test*.py` tests, and `graphify update .` (`1,405` nodes, `3,875` edges, `48` communities).
- Version `1.0.229` was deployed at `2026-08-26T11:07:54`. Production backup: `C:\ERP_DB\backups\erp_purchase_fix_20260826_110738`; backend PID/listener: `3948`.
- External HTTPS health, version, the regular-due scheduler/process lock, and the single 8080 listener all passed. The local ERP Agent restarted as PID `21168`; setup status reports ready, current/latest version `1.0.229`, and matching bundle hash `df297cc0601d8b314205d8367bb7446d7f706eef19b7cd6a7975b690fd9084d7`.

## Next exact starting point after #209 fix

Before retrying invoice `#209`, confirm in K-System that neither prior Ctrl+S attempt already created a voucher. Observe the first safe new purchase job to confirm the live K-System result grid exposes the exact business-number cell as expected; do not use #209 for this acceptance check.

## Purchase fast-profile regression diagnosis (2026-08-26)

- Production jobs `0be1a41e-5d97-4950-8454-e69fc8947972` and `f7e66896-2ec1-4746-b7fc-c427b659637f` retried invoice `#209` from Agent `송명학-송명학` at `172.17.30.15` after the 1.0.229 deployment.
- The first run lost the K-System UI Automation connection immediately after the `회계일` click at `11:18:45`; the server received COM/UIA error `-2147220991` at `11:18:48`.
- The second run passed header/grid entry but repeatedly reused the disconnected UIA wrapper, so the exact-vendor popup could not be found and the job failed before Ctrl+S.
- The regression is the purchase profile's use of `ERP_FAST_INPUT=1` plus `ERP_FAST_FIELD_VERIFY=1`: it reduces global PyAutoGUI pacing and skips read-back of critical header fields, leaving no recovery boundary when K-System recreates or invalidates its UIA provider.
- No further ERP run was started during diagnosis. The current development-PC Agent had no claimed task; the failing jobs ran on the separate operator PC.

## Next exact starting point after fast-profile diagnosis

After implementation approval, preserve fast menu/progress behavior but restore stable pacing and mandatory read-back for 회계단위, 전표관리단위, and 회계일. Reconnect the active K-System window after critical transitions; if reconnect/read-back fails, stop before grid management or Ctrl+S. Back up, test the COM/UIA invalidation path, deploy as 1.0.230, and do not use #209 for acceptance until its earlier saved-voucher risk is checked.

## Purchase header/UIA recovery deployment (2026-08-26)

- Preserved the 1.0.229 pre-change sources under `tmp/erp_header_stability_backup_20260826_114355`; production created `C:\ERP_DB\backups\erp_header_stability_20260826_120208` before replacement.
- Version 1.0.230 removes purchase-task global fast input and verification skipping for 회계단위, 전표관리단위, and 회계일 while retaining the safe menu, progress, management, and output optimizations.
- Critical header transitions now reconnect to the current K-System process/window and require value read-back. A disconnected UIA provider or unverifiable value raises a terminal error before management-grid work and before Ctrl+S.
- The local self-updating Agent was stopped while source and production bundles differed, preventing another overwrite of the editable worktree. It was restarted only after the server published the exact 1.0.230 bundle.
- Verification passed Python compilation, 13 discovered regression tests, `git diff --check`, and `graphify update .` (`1,414` nodes, `3,886` edges, `50` communities).
- Production deployed at `2026-08-26T12:02:34`; backend/listener PID `8268`, scheduler and process lock active, version `1.0.230`, and Agent bundle hash `5eae04b11a38dcdcdd5741d11c29f7d5df5f878508761d05fef657d9141fd1e2` matched exactly.
- Local Agent PID `26008` reports setup ready, version current/latest `1.0.230`, matching bundle hash, all required packages, ERP installations, templates, display, and printers ready.
- No ERP job or invoice state was changed during deployment. Invoice #209 was not replayed; only scheduled purchase-mail collection jobs appeared after restart.

## Next exact starting point after 1.0.230 deployment

Check K-System for a voucher potentially created by #209's earlier pre-fix Ctrl+S attempt before any reset or retry. Use the next safe new purchase case for live acceptance of header read-back, exact vendor selection, and one-time document-set output.

## Invoice #209 vendor-popup restoration and deployment (2026-08-26)

- Backed up 1.0.230 sources under `tmp/erp_vendor_restore_backup_20260826_132020` before modification.
- Direct UIA inspection proved that the K-System vendor result grid exposes no rows or cells to UI Automation. The 1.0.229/1.0.230 exact-result scanner therefore could never find Compuzone even when the visible search result was correct.
- Restored the proven popup-default-focus sequence: `Ctrl+A`, paste business number, `Tab 4`, `Down 5`, `Up 1`, `Tab 3`, `Enter 2`. Removed the active and dead search-Edit click/result-cell UIA paths. Previous-row popup closing and 1.0.230 header/UIA/save guards remain.
- Purchase management items no longer use the over-fast management timing profile; fast menu navigation remains. The 243-PC `regular_auto` profile is unchanged.
- Ran invoice `#209` directly through the product ERP function, bypassing the event queue. Rows 1, 3, and 4 completed their management inputs; the final visible row-4 `가지급금(업체)` value was `컴퓨존`. A harness replaced the save call and stopped at `[DIRECT_STOP_BEFORE_SAVE]`; Ctrl+S was never sent and the K-System test process was closed unsaved.
- Verification passed Python compilation, 10 purchase-safety tests, 3 Gemini tests on the operating server, `git diff --check`, and `graphify update .` (`1,419` nodes, `3,886` edges, `55` communities).
- The first deployment attempt timed out only on the cold `/api/regular-due/status` check and automatically rolled back to healthy 1.0.230. The second attempt allowed 60 seconds for that read-only status calculation and deployed 1.0.231 successfully.
- Production backup: `C:\ERP_DB\backups\erp_vendor_restore_20260826_133229`; backend/listener PID `6160`; scheduler and process lock active. Local Agent PID `9688` is ready/current at 1.0.231 and exactly matches bundle hash `1ce3dbf32a0e363016cf0be9a8a10ace243ef36594db215815568449ea4697e9`.
- A direct-test-only `manager_server/erp_ui_dump.txt` changed the local bundle hash; it was preserved as `tmp/direct_209_erp_ui_dump_20260826.txt`, after which local/server hashes matched. No production invoice or queue state was changed during deployment.

## Next exact starting point after 1.0.231 deployment

Before resetting or retrying invoice `#209`, check K-System for vouchers potentially saved by the older pre-1.0.229 Ctrl+S attempts. The 1.0.231 direct run itself did not save. Observe the next safe purchase case through document-set output; do not re-run #209 unattended.

## Invoice #209 intermittent vendor hardening and 1.0.232 deployment (2026-08-26)

- Production evidence showed the remaining asymmetry: invoice `#209` failed before save when the VAT-row vendor popup did not open, while invoice `#211` passed vendor key entry but reached Ctrl+S before an output failure and therefore remains protected by `[ERP_SAVE_CONFIRM_REQUIRED]`.
- Root causes were treating a sent keyboard sequence as success, retrying only vendor-only rows but not VAT rows, overly short click/key timing, and trusting the ambient Windows clipboard after K-System startup.
- Purchase vendor selection now retries both VAT and advance-payment vendor cells, preserves popup default focus, waits for popup closure, and reads the visible management Edit value back. The expected normalized vendor name must match before the row can continue.
- Purchase tasks force safe double-click/key intervals, a fresh ERP session, and longer menu/new-form readiness waits. The task's `erp_clipboard_rows` are rebuilt at form-entry time, so K-System clipboard changes cannot collapse a four-row voucher to one row. The 243-PC `regular_auto` profile is unchanged.
- Local pre-change backup: `tmp/erp_vendor_state_backup_20260826_140100`. Two consecutive direct #209 runs with fresh ERP sessions preserved all four rows and verified `컴퓨존` in rows 1, 3, and 4; both stopped at `[DIRECT_STOP_BEFORE_SAVE]` and never sent Ctrl+S.
- Verification passed Python compilation, 13 unit tests, focused `git diff --check`, and `graphify update .` (`1,424` nodes, `3,886` edges, `60` communities).
- Production 1.0.232 deployed at `2026-08-26T14:16:44`; backup `C:\ERP_DB\backups\erp_vendor_state_20260826_141624`; backend/listener PID `3976`; scheduler and process lock active; bundle hash `22cab9b29207b627bcd751e435e37fa1237ec52a64fe11e28a81918239685d4e`.
- Local Agent PID `25036` reports `ready=true`, version 1.0.232, and the exact server bundle hash. No production invoice or queue state was changed for acceptance.

## Next exact starting point after 1.0.232 deployment

Do not reset or retry #209 or #211 until K-System is checked for vouchers saved by their older Ctrl+S attempts. Observe the next genuinely new purchase job through ERP save and one-time document-set output; use its logs to confirm the live read-back messages for every vendor row.

## 송명학 PC ERP 좌표/진행로그 보정 배포 (2026-08-26)

- 로컬 변경 전 파일을 `tmp/erp_client_coord_backup_20260826_145136`에 보존했다.
- 송명학 PC의 실제 구성은 주 모니터 1920x1080 125%, ERP용 보조 모니터 1920x1080 100%, 가상 원점 `(-1920,-106)`이다. 해상도는 같아도 Windows 작업영역/좌표 원점이 다른 것이 자리별 클릭 편차의 원인이다.
- ERP 고정좌표 기준을 창 외곽선이 아니라 매 실행 새로 읽은 대상 모니터 `rcWork`로 통일하고, 신규 전표 폼의 실제 `cboAccUnit` 중심점으로 작은 잔여 편차를 보정한다. 거래처 팝업 키 순서와 검증된 입력 로직은 변경하지 않았다.
- 1.0.233을 운영 배포했고 송명학 Agent가 동일 번들 해시를 수신한 것을 확인했다. 이어 #209 재실행에서 진행 로그 HTTP 지연이 ERP 입력 스레드에 전파되어 멈추는 별도 결함을 재현했다.
- 1.0.234는 ERP 화면 입력과 진행 로그 전송을 제한된 비동기 큐로 분리했다. 로그 서버 지연/타임아웃은 화면 자동입력을 중단시키지 않고 완료/오류 보고만 동기 확정한다.
- 운영 1.0.234 배포 시 좌표 3건과 비동기 로그 3건, 총 6건의 서버 테스트가 통과했다. 운영 백업은 `C:\ERP_DB\backups\erp_coord_fix_20260826_154936`, 백엔드 PID는 `7508`, 번들 해시는 `3fb9dfba25ec68add2c58ae5cbb39e5e398d1dc3739646ca5d715e51530bc71f`다.
- 송명학 PC에서 1.0.233으로 시작된 #209 작업은 `PID 3180 확정` 이후 응답이 없고, 서버 재시작으로 메모리 Job도 사라졌다. 송명학 PC 원격관리 포트(135/445/3389/5985)는 운영서버와 개발PC 모두에서 닫혀 있어 원격 강제종료는 불가능하다. Invoice #209는 현재 `ERP대기`, ERP 전표 PDF는 없으며 큐 파일은 claimed 상태다.
- Graphify는 `graphify update .`에서 기존보다 노드가 줄어드는 보호 경고(1,422 vs 1,424)로 갱신을 거부했다. 강제 갱신하지 않는다.

## Next exact starting point after 1.0.234 deployment

송명학 PC에서 멈춘 1.0.233 `pythonw.exe` Agent와 해당 K-System 세션을 종료한다. Agent를 다시 시작해 1.0.234/번들 해시 일치를 확인한 뒤, #209의 기존 전표 저장 여부를 K-System에서 먼저 확인하고 큐/상태를 정리한다. 중복 위험이 없을 때만 새 Job으로 한 번 재실행하고 `ERP coordinate canvas` 및 폼 앵커 보정 로그와 거래처 행 1/3/4 결과를 확인한다.

## Invoice #209 coordinate rollback (2026-08-27)

- Version 1.0.236 incorrectly treated the anonymous account-unit ComboBox's `-76px` X difference as a form-wide offset. The same offset moved the accounting-date click from relative X `375` to `299`, where validation read the `회계일` label instead of the date value.
- Job `a45c2217-c7aa-4c78-91e9-57e915bc65e6` stopped before grid entry and Ctrl+S with `expected=2026-08-18, actual=회계일`; invoice #209 remains error and no new voucher/output PDF was created by this run.
- Production, the Song operator Agent, and the editable worktree were rolled back to version 1.0.235 and bundle hash `1900baa462be33af637905dec64e5c3d4ef64afa361f1d26532996b5f15e4674`.
- Production restore source: `C:\ERP_DB\backups\erp_form_anchor_236_20260827_093703`. Pre-rollback 1.0.236 safety snapshot: `C:\ERP_DB\backups\before_rollback_236_20260827_102111`.
- Rollback verification passed eight tests, external health/version, background backend task PID `7064`, and Song Agent setup/display readiness. No ERP retry was started after rollback.

## Next exact starting point after 1.0.235 rollback

Design 1.0.237 without a form-wide offset: use the live ComboBox only for account-unit selection, keep the proven coordinates for slip unit/date/grid/management, reject label controls during value verification, and apply moderate field-specific pacing with read-back before advancing. Do not run #209 again until the implementation and no-click coordinate checks pass and the operator explicitly provides a test window.

## SmartBill clean tax-invoice PDF deployment (2026-08-31)

- Confirmed in the user's signed-in Daou Office/SmartBill page that the official `인쇄` action posts the invoice form to `/xDTI/arap_repo/common/prt_prev.aspx`. The crawler already reached that preview, but Selenium `print_page()` forced portrait A4 and left the wide invoice in the top half, which looked like a screen capture.
- Added vector-preserving PDF layout normalization: detect the occupied invoice bounds (text, rules, seals), clip only that region, and fit it to landscape A4 with a 24-point margin. No raster screenshot or advertisement/browser UI is included.
- Two focused unit tests and Python compilation passed. Real PDFs for invoices `#216`, `#217`, and `#218` rendered at `842x595` points with 132-134 extractable words and passed visual inspection.
- Production source backup: `C:\ERP_DB\deploy_backups\20260831_smartbill_pdf_layout\portal_smartbill.py`. Original download PDFs and output-set copies are backed up under the same directory.
- Deployed source hash `C556B4ADF9DE3408BA2E491755AD96B60677F1F002A0D490E76F3275FFD36207`. Backend scheduled task is running with listener PID `5872`; HTTPS root returns `200`.
- Existing download PDFs and `output_sets\regular\216..218\02_세금계산서.pdf` were normalized in place after backup. ERP vouchers were not rerun and invoice states were not changed.
- `graphify update .` was attempted but refused the safety overwrite because the new graph had 1,430 nodes versus the existing 1,440. No force update was used.

## Next exact starting point after SmartBill PDF deployment

Observe the next genuinely new SmartBill invoice collection and verify that its download PDF and output-set tax invoice are landscape A4 before ERP output. If production still shows portrait A4, inspect whether that portal bypassed the final `_smartbill_form_post_print_save_pdf` override; do not fall back to printing the detail webpage.

## SmartBill receipt-approval gate and production repair (2026-08-31)

- Root cause: `_handle_approval()` treated the presence of SmartBill's always-visible print button as proof of receipt approval. The official page still had canonical `hdndtistatus=I`, and the print routine's confirmation was dismissed, so PDFs and ERP work could continue while the portal remained `수신 미승인`.
- Approval now reads `hdndtistatus` and fails closed when the value is missing or `I`. For an unapproved invoice it clicks only the real `btnApprove01/btnApprove02` element, then only the approval iframe action `fnConfirmClick('APPROVE')`. It requires the canonical status to transition away from `I` and revalidates it before PDF print.
- The generic text matcher is no longer used for approval. The success modal is closed directly without invoking its unrelated OK-button side effects, and PDF form submission independently rejects missing/`I` status.
- Production invoices `#216`, `#217`, and `#218` were repaired in place: all three live SmartBill pages transitioned from `I` to `C`; ERP vouchers were not rerun; only their download PDFs and `output_sets\regular\216..218\02_세금계산서.pdf` copies were refreshed.
- Visual QA confirmed all three refreshed documents are single-page landscape A4 (`842x595`) with aligned tables, no crop/skew/browser chrome, and `275,000` total. Each download/output-set pair has an identical SHA-256 hash; DB rows remain `처리완료`.
- Production backup: `C:\ERP_DB\deploy_backups\20260831_smartbill_receipt_approval`. Deployed source SHA-256 is `71400F60D9605B98AD3A9FA9C71EE05234D04FEF797504CD59EC84464645B703`.
- Five focused tests, Python compilation, focused diff checks, and `graphify update .` passed. Graphify now reports `1,452` nodes, `3,931` edges, and `75` communities. Backend task/listener PID `5736` is running and HTTPS root returns `200`.

## Next exact starting point after SmartBill approval repair

Observe the next genuinely new SmartBill mail from collection through ERP/output. Require log evidence of canonical status `C` before print and verify the new download/output PDF is landscape A4. Do not infer approval from an available print button or retry an existing completed ERP voucher.

## SmartBill original portrait print restoration (2026-08-31)

- User acceptance corrected the PDF requirement: SmartBill output must match Chrome's original print artifact, not a cropped or enlarged invoice. The authoritative format is full portrait A4 with the blank lower page retained, date/title header, and source URL/page-number footer.
- Replaced the final PDF creation with Chrome CDP `Page.printToPDF` fixed to A4 portrait (`8.27 x 11.69`), background graphics, and explicit native-style header/footer templates. `_normalize_smartbill_pdf_layout()` is now a compatibility no-op and cannot crop, rotate, resize, or rewrite the file.
- Reprinted production invoices `#216`, `#217`, and `#218` without rerunning ERP. All three remain `처리완료`; each download PDF exactly matches its `output_sets\regular\<id>\02_*.pdf` copy by SHA-256.
- Visual and structural QA passed for all three: one page, `595.92 x 841.92` points, portrait orientation, invoice at the top, full blank lower area, `:: Business is ON! ::`, SmartBill source URL, and `1/1` present.
- Local deliverables: `C:\Users\user\Desktop\스마트빌_승인완료_PDF\216_대승_D1공장_세금계산서.pdf`, `217_일강1공장_세금계산서.pdf`, and `218_대승정밀_P1공장_세금계산서.pdf`.
- Production safety backup: `C:\ERP_DB\deploy_backups\20260831_smartbill_portrait_restore`. Operating source hash `A0422B70BBF573A969CCAE17B720565EBDA9CA8D2AEF7B5AD13F39C04E7E6A13`; backend PID `10568`; HTTPS `200`.
- Five focused tests and compilation pass. `graphify update .` completed at 1,455 nodes, 3,936 edges, and 76 communities.

## Next exact starting point after portrait restoration

Observe one genuinely new SmartBill mail end to end. Require canonical receipt status `C`, full portrait A4 with header/footer, matching download/output hashes, and no duplicate ERP execution. Do not restore the superseded landscape normalization.

## SmartBill local print dispatch (2026-08-31)

- Sent the three verified portrait PDFs for invoices `#216`, `#217`, and `#218`, one copy each, to the explicitly selected local device `평택 프린터 (172.16.10.172)`.
- PDF24 Reader returned exit code `0` for every file. The target queue drained to zero; the default `김제 프린터` was not used.

## Purchase-mail repeated failure-log diagnosis (2026-08-31)

- The many visible failure rows are not many failed invoices. The one-minute automatic collector creates a completed job each minute, and every completed job reports the same single deferred mail in its message.
- The sole failure-state record is unread Gmail UID `1087`, dated `2026-08-27 11:15 KST`, subject `[전자세금계산서 정발행] 대신아이씨티㈜ ▶ ㈜대승`, with 11 historical attempts. Last actual failure was `2026-08-31 06:38 KST`; next retry is `18:38 KST`.
- Stored root error: Python Windows encoding exception `'charmap' codec can't encode characters in position 16-17`. The per-minute jobs since then have `failed_count=0`, `deferred_count=1`, and status `done`; they do not execute the crawler during the cooldown.
- Current invoice `#219` (피플러스) is unrelated and completed ERP/output successfully. The three new SmartBill mails `#216/#217/#218` also have distinct message IDs and remain processed.

## Purchase-mail retry/log repair completed (2026-08-31)

- Root cause was one UID `1087` crawler run aborting while Windows `cp1252` stdout tried to print Korean text. The many dashboard rows were successful cooldown checks whose notification still contained the word `실패`.
- Crawler stdout/stderr now use `backslashreplace` when a legacy console cannot encode a message. Cooldown-only job/event text now says `재시도 대기` without the failure keyword.
- Production source, collector state, and SQLite DB were backed up under `C:\ERP_DB\deploy_backups\20260831_mail_retry_fix`; deployed files match the staged SHA-256 hashes and the backup DB passes `PRAGMA integrity_check`.
- UID `1087` was fetched without marking it read, crawled with the normal transient-window retry, checked by exact PDF path and vendor/date/amount/context identity, then inserted once as invoice `#220`. Its failure record was cleared only after DB verification and the mail was then marked read.
- Invoice `#220` (`대신아이씨티(주)`, D1공장, 935,000원, 2026-08-27) completed the normal regular-auto flow: ERP 3 rows, vendor management value `대신아이씨티(DS163)` verified, voucher PDF stored, two output files submitted to `평택 프린터 (172.16.10.172)` with `2/2` spooler verification, and result email sent.
- Post-restart mail jobs show `failed_count=0`, `deferred_count=0`, status `done`, and message `구매 메일 수집 완료: 신규 대상 없음`. HTTPS `/health` returns `200` on version `1.0.237`.

## Next exact starting point after purchase-mail repair

Observe the next genuinely failed mail, if any, as a single underlying failure rather than repeated cooldown jobs. Do not replay invoice `#220`; its ERP and Pyeongtaek output are complete.

## 8080 listener recovery (2026-09-09)

- `AccountingWeb-Backend` still reported `Running`, but `172.17.39.121:8080` had no listener. The surviving Python PID `9720` continued one-minute mail collection after the web socket had failed.
- The first fatal listener evidence is at `2026-09-07 17:03:33`: asyncio `IocpProactor.accept()` raised `OSError [WinError 64]`, followed by `Accept failed on a socket`. The non-web background thread kept the process alive, so the task wrapper never exited and no restart occurred.
- Recovery ended the scheduled-task wrapper, terminated only the confirmed orphan/current backend PIDs (`9720`, `9304`), and started `AccountingWeb-Backend` cleanly after the current automatic mail collection completed.
- Final proof: HTTPS `/health` returned `200`, version `1.0.237`, production/agent mode. The active production root is `C:\Users\Administrator\Desktop\전표 자동화 프로그램_WEB_Version`.

## Next exact starting point after 8080 recovery

Implement a listener-aware watchdog so a live Python process without a healthy 8080 listener is restarted. Then continue the approved Song-PC coordinate repair: never propagate account-unit Y displacement to the form and never retry management rows at a different Y coordinate. Do not replay an ERP voucher during code verification.

## v1.0.238 Song-PC coordinate and backend supervision release (2026-09-09)

- Deployed v1.0.238 to the verified production root with a pre-change backup at `C:\ERP_DB\deploy_backups\20260909_v1.0.238_song_y_watchdog`.
- ERP form calibration is now X-only. A detected account-unit Y displacement is never propagated to the slip unit, accounting date, grid, or management rows.
- Management-summary retries keep the exact row Y and vary only the bounded X candidates. The old `0, +4, +8, -4, -8` vertical retries that could open the next relation row on a slow PC are gone.
- Preserved the established default-focus vendor search sequence; no search textbox-click path was added and the 243-PC regular automation timing profile was not changed.
- Installed `AccountingWeb-Backend-Watchdog` as SYSTEM every minute. It requires two consecutive HTTPS health failures, then ends only `AccountingWeb-Backend` and Python processes whose command line is `-m web_v1.backend`, restarts the task, and requires HTTP 200.
- Replaced the external server runner with an explicit production-root runner so it can no longer select a similarly named Desktop folder.
- Rotated the production Voucher Automation/Gemini key in `web_v1/backend/.env` without placing the value in source, Git, logs, or session documents. `APP_VERSION` is `1.0.238`.
- Production verification: all seven selected deployed files match their staged SHA-256 values; the external runner matches; all coordinate invariants are true; `/health` is HTTP 200; the active listener PID command line is `-m web_v1.backend`; recent one-minute mail jobs finish `done` with zero failures.
- Agent acceptance: Song `172.17.30.15`, regular PC `172.17.30.243`, and the local operator PC `172.17.30.13` all report v1.0.238, exact bundle hash `306e8b91adae798a83d7e12b963cf817d0e6cdcfc38e486987f6645632993469`, and successful preflight. The local operator Agent now runs from isolated `%LOCALAPPDATA%\AccountingWebAgent\1.0.238` so its updater does not overwrite the editable repository.
- Verification passed: Python compilation, 6 focused tests, three PowerShell parser checks, Graphify update (`1,484` nodes / `3,956` edges / `91` communities), healthy watchdog execution, and production hash checks.
- No existing ERP voucher was replayed and no live ERP click/save was issued during this release.

## Next exact starting point after v1.0.238

Observe the first genuinely new Song purchase voucher through account unit, accounting date, VAT/vendor management rows, save, and document-set output. Require the log to show `form-x-only` calibration and same-Y management retries. Do not reuse or reset an older voucher merely to test coordinates.

## Compuzone September 7 mail diagnosis (2026-09-09)

- The two expected messages exist in Gmail and in `purchase_mail_collect_state.json`: 2026-09-07 15:02:06/07 KST, message IDs ending `CDF842400707` and `876B82400706`.
- They are payment-confirmation messages, not electronic tax invoices. Orders `28692792` and `28682826` show amounts `1,220,000` and `282,000`, but contain no tax-invoice wording, no attachment, and no supported e-tax portal link; only generic Compuzone/My Orders links are present.
- The collector examined both before the later 8080 listener failure and recorded `no supported tax invoice target`. This is why no purchase invoice row was inserted.
- Read-only IMAP inspection of Gmail All Mail from September 7 through September 9 found no other Compuzone message and therefore no later official tax-invoice mail to recover.

## Next exact starting point after Compuzone mail diagnosis

Wait for the official electronic tax-invoice mail or obtain its PDF. When it arrives, collect it by its distinct message ID and merge/attach the existing order number as quote context; do not post an ERP voucher from payment-confirmation email alone.

## Purchase-page loading diagnosis (2026-09-09)

- Production contains `3,615` JSON files under `C:\ERP_DB\erp_queue`: `404 done`, `3,207 error`, `3 stale`, and `1 claimed`.
- Every active Agent calls `/api/agent/erp/next` after each heartbeat. That endpoint is declared `async`, but synchronously sorts, opens, and parses every queue JSON before it can return `204 No Content`.
- A read-only production measurement of that scan took `1.75-1.99 seconds` per request (`118-165 ms` directory/stat work plus `1.63-1.82 seconds` JSON reads). Four Agents were active within the last 8 seconds, so their polling repeatedly blocks Uvicorn's single event loop.
- Loopback `/health` consequently alternated between roughly `0.03 seconds` and `2.1-2.25 seconds`; direct invoice DB list construction itself took only about `40 ms`. The purchase list is not the primary bottleneck.
- Frontend entry adds avoidable serialization: after setup status it awaits health, recent jobs, and the 200-row invoice request in sequence before the list finishes loading.

## Next exact starting point after purchase-page loading diagnosis

Optimize task claiming so it inspects only actionable queue files (or maintain an in-memory/indexed pending set), run unavoidable filesystem scanning outside the async event loop, archive completed/error queue files without deleting audit data, and load independent dashboard APIs concurrently. Verify idle task claims and `/health` remain sub-second with all four Agents online before deployment.

## v1.0.239 queue-latency release (2026-09-09)

- Backed up the live v1.0.238 source and secret environment to `C:\ERP_DB\deploy_backups\20260909_v1.0.239_queue_latency`, then deployed v1.0.239 to the verified production root.
- `agent_queue.py` now classifies the historical queue once and retains only pending/retry tasks plus claimed output jobs that require the existing 120-second stale recovery. Completed/error/stale JSON audit records remain in place.
- Each poll performs only a lightweight filename listing to discover new queue entries. Known terminal files are never reopened, avoiding any dependency on Windows directory timestamp refresh behavior.
- `/api/agent/erp/next` runs task discovery through Starlette's worker thread pool. A one-time cold classification can no longer block Uvicorn's event loop, and a process-level lock preserves atomic task claiming across concurrent Agent requests.
- Final synthetic `3,615`-file verification measured `2.194 s` for the one-time cold classification and `30.35-44.07 ms` for warm idle claims. Three focused queue-index tests cover terminal-file caching, immediate new-file discovery, and claimed-output stale recovery.
- Live verification with four active Agents: the final 40 health samples averaged `66.7 ms`, `277.1 ms` p95, and `318.9 ms` maximum. Before repair, the same loopback health request repeatedly reached `2.12-2.25 s`.
- Live setup, jobs, mail status, and 200-row purchase invoice endpoints measured approximately `40 ms`, `66 ms`, `58 ms`, and `102 ms`. Mail collection finished `done` with zero failures, HTTPS health reports v1.0.239, and all deployed source hashes match local release files.
- All four active Agents report v1.0.239, exact final bundle hash `734abad61055e6d9ae2e3c7f7f7aa338b9a0bfc477f9cba73e8314e02c5a6d33`, and successful preflight.
- The local operator Agent was found restarting from the development worktree during self-update. It is now pinned to `%LOCALAPPDATA%\AccountingWebAgent\1.0.239`; both login auto-start and `accountingweb://` point directly to that isolated runtime, and the regression test file remains intact.
- Final Graphify update completed after the regression test was restored: `1,484` nodes, `3,971` edges, and `88` communities.

## Next exact starting point after v1.0.239

Confirm the purchase page feels immediate after one normal refresh. If further optimization is desired, restore/reconcile the separately deleted tracked frontend source first, then parallelize its independent health/jobs/invoice startup calls without overwriting unrelated worktree changes.

## v1.0.247 243PC 정기처리 오류 복구 (2026-09-14)

- 운영 정기 목록의 오류는 #231 에티버스(D1공장)와 #232 KT(D1공장) 두 건이었다. 둘 다 ERP 저장 전 관리항목 클릭 실패였고 전표 PDF가 없어 중복 기표 없이 재시도 가능했다.
- 243 화면 진단에서 회계단위 콤보와 오른쪽 관리항목값 표가 기존보다 X축 181px 왼쪽에 있음을 확인했다. 기존 증빙 좌표는 실제 통화 칸에 입력하고, 기존 거래처 좌표는 관리항목 표 밖을 클릭했다.
- v1.0.247은 검증된 이동형 폼에서만 증빙 칸을 항목 라벨 옆 입력칸으로 찾고, 관리항목값 표의 거래일·거래처·공급가액·사업자번호 셀을 검증된 X 이동량과 행 중앙으로 클릭한다. 거래처 값 확인 실패 시 저장하지 않는다.
- 서버 백업 `C:\ERP_DB\deploy_backups\20260914_082512_v1.0.247_regular_management_grid`; 운영 HTTPS `/health` v1.0.247, 243 Agent v1.0.247 및 동일 번들 해시 `69368e81339b88bbe865b1b50aca4035327ae1dc4cc31ed5b04baf708964c29a` 확인.
- #231과 #232는 243에서 각각 거래처 확인, ERP 전표 PDF 저장, 문서 세트 생성, 평택 프린터 2/2개 Windows 인쇄 큐 확인까지 완료했다. 운영 정기 목록은 90건 처리완료, 오류 0건이다. 정적 회귀 12건 통과, Graphify 업데이트 완료.

## Next exact starting point after v1.0.247

다음 신규 정기 D1건의 자연 실행에서 증빙/관리항목/ERP 저장/평택 출력 로그를 확인한다. 다른 공장이나 다른 ERP 폼 배치가 나타나면 검증된 이동량 안전 범위 밖에서 중단시키고, 화면 진단을 먼저 확인한다. 이미 ERP 저장된 건은 재기표하지 않는다.
