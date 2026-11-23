# Decisions

## 2026-11-23 original Zoom expense layout required

- Supersedes the morning fallback policy. Zoom expenses require the original Excel template. Retry once with a fresh workbook/Excel instance and surface failure if the original form cannot be rendered. Keep isolated temp paths and process-specific cleanup.
- Retain the historical print receipt when correcting the saved forms. Correct both the archived expense PDF and its output-set copy without automatic reprint.

## 2026-11-23 Excel export failure policy

- Let the operating scheduler retry #307 after the existing cooldown. The scheduler issued one output job after PDF upload and reported both queue acknowledgments.
- Use independent working directories and replace the final PDF only after a complete render. Track the isolated Excel PID through its COM window and verify executable identity and creation time before cleaning up. Use short retries for the COM rejected/busy HRESULTs.
- Keep the Excel form as the primary path. Reuse the existing web renderer for Zoom when the template is missing or Excel conversion fails. Keep other workflows on their existing Excel form and report a failed export. Render fallback fields without silently clipping contents.

## 2026-11-13 schedule answer scope

- Quote the registered expected issue dates as expectations, not verified future issuance. Separate actual receipt from exact issue-date matching: Ahnlab's Nov6 invoice is received despite the Nov7 rule warning. Vendor-level monitoring does not establish completeness across every factory or invoice line.

## 2026-11-13 EML dedupe implementation boundary

- Canonical identity includes original From/To/Cc/Reply-To mailboxes, subject/date, decoded text bodies and every decoded attachment. Ignore relay Message-ID/Received headers, transfer encoding, MIME boundaries and attachment filename suffixes. Preserve numbers, URLs, meaningful whitespace and attachment multiplicity; changed original dates remain separate content.
- Parse mailbox syntax before decoding display names: actual Compuzone encoded [LG U+] names otherwise create false invalid addresses. Unverifiable MIME/date/address data returns no fingerprint and follows existing collection behavior.
- Store only fully collected saved/duplicate outcomes in indexed mail_content_state.sqlite3, scoped by IMAP server/account/inbox. Failed, partial, ignored or unsupported mail is not certified. Existing per-message retry/backoff remains; semantic invoice dedupe remains independent.
- Hold a crash-released OS file lock around the whole collector, including legacy JSON state. Concurrent collectors stop before IMAP/crawling; no stale lease cleanup or persistent pending-success assumptions.
- Existing trusted Message-ID successes can learn a content receipt; new records additionally compare the fingerprint so changed content reusing an ID remains eligible. Seed only originals whose exact raw hash/key/prior-success record were verified against the backup.
- This is collection protection, not proof of ERP save or a new shared execution ledger. Preserve the user's human cleanup, existing completed-output behavior and save-confirmation hold.

## 2026-11-13 canonical EML identity proposal

- For exact mail-duplicate detection, compare stable envelope/content fields and decoded MIME bodies/attachment bytes, rather than whole raw EML hashes. Received/transport-added Message-ID/authentication signatures and encoding/boundary serialization can change on repeated delivery.
- Preserve substantive numbers, invoice links, sender/recipient, original date and attachment content; avoid aggressive text normalization or template/subject-only comparison. A changed tax document must remain eligible even when its subject matches.
- A matching fingerprint permits collection bypass only after a prior complete collection success, not merely a previous attempt. This protects mail-stage duplicate delivery; semantic reissues and execution retries still require the separate ERP guard.

## 2026-11-13 proposed early mail dedupe

- A changed transport Message-ID or filename must not defeat exact attachment-content/provider-document identity. Sender/subject/amount or an HTML template alone must not suppress a different invoice.
- Fingerprint previously read MIME payload/validated portal identifiers and use an indexed persistent lookup, not scans/re-parsing of all historical PDFs. Store per-target outcome; a failed or uncertain attempt is not a successfully processed duplicate.
- Recommend this optimization with the previously discussed final ERP duplicate check. Performance numbers here are local synthetic measurements, not an operating-system SLA.

## 2026-11-12 proposed handling policy (not yet implemented)

- Use validated tax approval identity, cross-checked with supplier/buyer information, across both workflows. Use provider-issued billing identity for non-tax documents; ambiguous/missing identity goes to review rather than automatic posting.
- Collection associates repeated mail/manual files with the existing invoice and keeps provenance. Before ERP, atomically reserve the identity in durable storage shared by all entry points and recheck at dispatch/Agent boundaries.
- Track queued/running, confirmed saved, failed before save and save outcome unknown separately. Only confirmed unsaved attempts may re-enter posting; completed invoices use saved outputs, and unknown saves require reconciliation.
- A web-list deletion must not erase the execution history. Preserve correction/reversal workflows explicitly; never silently merge different approval numbers based on amount/date/vendor.
- UI should show the existing invoice link, processing owner/time, allowed reprint or the precise review reason. Mail relay repair remains independent of the application's guard.

## 2026-11-12 mail identity versus document identity

- Distinguish duplicate delivery, duplicate registration, duplicate ERP posting and duplicate result notifications. Message-ID and filename identify a transport/artifact; tax approval identifies the business document.
- Identical company-gateway Received transactions with different spam.f0.co.kr/Gmail transactions establish a downstream delivery split. They do not establish the exact forwarding rule defect or prove the supplier sent twice.
- Scope this turn to the requested diagnosis. Explicitly record manual-upload/manual-dispatch gaps rather than claiming the preceding collection/regular-auto fix covers every path.
- Future shared execution protection must reserve/check document identity across purchase/regular, retaining output-only reprints, confirmed-unsaved retries, corrections and non-tax bills. Amount and filename are insufficient identities.
- Repeated failed jobs do not establish multiple saved vouchers. Preserve the user's human cleanup instruction; no financial mutation, forwarding change or test dispatch.

## 2026-11-12 KT identity extension

- Accept KT's separated 과세/면세 approval values only in a statement carrying 전자승인번호, 명세서 and the KT supplier registration marker. Keep the existing24-character/date validation, letter preservation and ambiguity rejection; do not use amount or filename suffix as identity.
- KT automatic posting now requires a unique verified tax identity just as CSBill does. Existing shared transaction-based collection dedupe and pre-queue identity keys handle renamed/repeated documents without merging distinct approvals of the same amount.
- Preserve completed records and current human cleanup. User explicitly limited follow-up to recurrence prevention; deleting/canceling existing financial vouchers or restoring removed web rows is outside this change.
- Production invoice_db has unrelated drift and remains untouched. Only the verified operating-identical app.py andinvoice_identity.py baselines were patched.

## 2026-11-12 SMTP comparison scope

- Distinguish successful non-validating TLS transport from certificate validity and from actual message delivery. Accounting's current default Python smtplib context does not verify peer certificate or hostname; keep that fact explicit.
- This question authorizes diagnosis, not a silent TLS downgrade, mail dispatch or changes to another system. Certificate renewal and a matching hostname must be verified before a later accounting validation change.

## 2026-11-12 purchase date and save rejection boundaries

- Compact purchase dates consume exactly eight bounded digits; separated dates require separators and complete month/day. Validate real calendar dates. Preserve existing filename → labeled document date → labeled approval-number fallback precedence and unrelated purchase-account/manual-classification behavior.
- Inspect visible validation text belonging to the active ERP before dismissing save alerts and while awaiting RD Viewer. Recognized save-first/closed-period/save-failure messages stop with the original ERP wording under ERP_SAVE_CONFIRM_REQUIRED. They must not trigger a second print attempt or be hidden as a generic viewer timeout.
- A blank voucher number in a failure screenshot alone does not prove every previous attempt was unsaved.292's retry lock was released only after the user explicitly confirmed that this affected voucher was not created; date correction and unlock are audited. Actual business replay remains separate from regression testing.
- Preserve production drift by applying the narrow function/import changes to the deployed purchase-analysis baseline. Never replace that file wholesale with the older worktree baseline.

## 2026-11-12 portal maintenance diagnosis boundary

- Keep three distinct claims:105 process/API health, authenticated setup API success, and actual portal document entry. Success at one does not prove the next. The81 successful Song requests validate the prior resolver fix, not the current portal entry screen.
- A maintenance notice alone does not prove an operator enabled maintenance or that disabling it is appropriate. Inspect35's application state/launch reason first; do not bypass the gateway or repeatedly restart healthy105 to suppress the notice.
- Respect the previously stated35 operator constraint. No access to35, session-cookie extraction, fabricated browser identity, or security/permission changes were attempted.

## 2026-11-12 Windows Agent labels versus authentication identifiers

- Treat the stored host/Windows-user Agent label separately from signed subject and login identifiers. Preserve normal internal spaces in the exact database-selected label, its160-character bound and ownership; continue rejecting controls and leading/trailing whitespace. Do not globally relax the token text validator.
- A native resolver must be tested with the actual operating ownership selector and representative Windows user names. Keep ambiguous-PC rejection, session pinning/expiry, same-account lookup, and query/body Agent equality tests.
- A direct read-only resolver diagnostic is supporting evidence, not an authenticated portal session or UI acceptance. No signed browser identity was fabricated, no account/owner was altered in this follow-up, and the primary worked alone under the standing corrective authorization.

## 2026-11-12 installer routes and diagnosed PC ownership

- The bridge and native host independently enforce service routes. Permit only the existing literal company names 대승, 대승정밀 and 일강 on the configured GET installer route; retain ASCII compatibility and all other authentication, path, TLS and parameter rules. Verify public responses after both validators, not only loopback.
- Administrative ownership repair must match the user-supplied computer/Windows-user evidence, the prior account owner, the exact unowned natural Agent identity and a current heartbeat. Update only that profile's owner and retain its old profile/history; never invent heartbeat timestamps or assign by IP alone.
- A startup-only recovery JSON is not a completion report. The Agent was observed before this v2 execution, so its presence is not proof that the EXE repaired it. Track the actual installation report and ready heartbeat separately from an authenticated portal rendering check.

## 2026-11-12 executable entry and result guarantees

- Preserve caller parameters around dot-sourced libraries. A library-only test must not substitute for executing the packaged entry.
- Record launcher state before extraction/PowerShell, then retain the script's completed report or synthesize a clear failure. A child exit code0 without a completed report is failure.
- The default result location is the affected user's Desktop, with EXE directory/local data/temp fallbacks and an explicit path. Keep a separate UTF-8 execution log, including errors raised before the script body. Do not weaken PC/user identity, TLS or ownership guards to make tests pass.
- Full-entry tests deliberately supply an invalid PC/user identity and assert zero repair steps. Harmless synthetic scripts cover failure/success reporting. Actual Song repair and server identity verification remain a separate acceptance step.

## 2026-11-12 evidence-based approval and PC recovery

- A forced groupware password change is an authentication blocker, not a search miss. Wait for the account owner to clear it; do not bypass it, disable policy or switch to another user's session. User confirmed same-password change, so saved credentials remained unchanged.
- Use the existing approval service for recovery, retaining invoice fingerprint/search-id/manual-attachment guards and financial state. Validate exact document number/order/total/site/drafter and rendered approval stamp before calling the task resolved.
- Measure print overflow at A4's printable viewport and reduce scale only when necessary. Both isolated renderers use the same tested function; retain portrait A4,10mm margins and each renderer's existing page selection. No search ranking/date/account policy changes.
- Song's repair belongs to the diagnosed computer and current Windows user only. Refuse a wrong target or concurrent Agent/setup. Verify real Python311 imports and certificate-validated HTTPS before registration; retain existing runtimes, backup prior settings and preserve the verified Python for later updates.
- Keep Agent ownership and SSO checks. Do not reuse the old Windows user's Agent ID, fabricate heartbeat freshness, or bind a new Agent solely by IP. An Agent process alone is not recovered portal access.
- Primary worked alone. Existing immediate-fix authorization covered the narrow PDF defect and reversible repair package; production secrets/certificates/binaries/diagnostic snapshots remain outside the commit.

## 2026-11-11 Song offline Agent boundary

- Preserve verified owner selection and shared243 routing. A working243 does not currently remove the caller Agent requirement: purchase execution uses243, while caller identity and output routing still refer to the requester's PC.
- An existing account-to-Agent row with a nine-day-old heartbeat is not evidence that its process is running. Diagnose the local launch/connection path; do not fabricate heartbeat freshness, overwrite ownership by IP or remove authentication to clear the setup screen.
- No production code change/restart is justified by the current evidence. Installer-start notification and payload200 do not prove install or Agent success: current launcher hides child PowerShell and does not collect its exit result. Use a read-only diagnostic executed on the affected PC to identify the failing stage before repair. The generic direct-login message is misleading for an already-owned offline Agent; consider a narrowly tested diagnostic-message improvement after recovery, without weakening selection rules.

## 2026-11-11 tax-document identity and existing duplicates

- Correct the confirmed automatic duplication within the existing authorized fault-repair scope. Do not infer authorization to delete financial records from the coworker's screenshot; ask whether their ERP cleanup was completed.
- Treat a validated labelled approval number as the document identity across filenames and mail IDs. Normalize Unicode/formatting/case while preserving alphanumeric suffixes; require24characters and a valid date prefix. Never deduplicate on amount/vendor/month alone.
- Read only the source tax PDF and explicit tax-number metadata. Ignore voucher/output/approval-document attachments; reject conflicting identities for automated CSBill processing. Cache PDF extraction by resolved path,mtime_ns,size; transient read errors are not cached.
- Warm legacy PDF identities before the write transaction. BEGIN IMMEDIATE serializes check/insert; registration and its audit log commit together, so retry after a log failure cannot strand a new invoice row. Existing duplicate rows keep their financial/status fields.
- Reuse existing regular-auto skip reporting. Guard old waiting duplicates even if collection happened before the fix. Do not introduce an automatic merge/deletion, new financial status, or authenticated portal/SSO change.
- Active operating source remains authoritative. Preserve its existing Zoom and status/dictionary compatibility behavior when patching invoice_db, and include that touched-file baseline in Git to prevent a later full-file deployment from deleting it.

## 2026-11-11 runtime repair boundary

- The existing instruction to fix faults authorizes restoring the failed runtime. This is a narrow exception to the previous no-native-host-edit rule: change only the Uvicorn loop keyword. Preserve all signed authentication, identity resolution, keys, cohort, TLS, bridge and35 settings.
- Set the loop factory explicitly on Windows. A global event-loop policy is insufficient with installed Uvicorn0.46.0, which supplies its own Proactor factory. Preserve automatic selection on non-Windows platforms; review Selector subprocess/descriptor constraints on future runtime upgrades.
- Pin a child immediately after verified launch, before waiting for its listener. Wait up to180seconds for startup. On listener loss, re-enter recovery only under the supervisor mutex and require exact executable/arguments/PID/creation/hash identity. Foreign or ambiguous ownership still fails closed.
- Stale-record reconciliation is a one-off, evidence-backed maintenance action, not an automatic adoption rule. Require a unique exact process, verified parent/creation time and matching trusted launch logs, and preserve the old record/evidence. Do not restore old PID metadata after a restart.
- Restore existing scheduler behavior without manually replaying financial work. Document subsequent normal queue/status changes separately from deployment preservation checks. Physical paper receipt and authenticated portal rendering require their own evidence.

## 2026-11-10 preserve the portal source contract

- Restoring entry and correcting this regression is within the already authorized viewer change. Keep server account restrictions in place during recovery.
- The portal adapts legacy app.js source. Until a coordinated portal change is available, preserve that source exactly and implement UI changes through a separate deferred extension. Preserve the original cache URL as well; no manager-owned35 changes.
- Pin the normalized original app source in a regression test (canonical SHA256e87a80caaa0a6d148932c0206064c37f447936afa8eb0a9d38cd0546c8e0a57e); operating raw-byte SHA remains1e19c81a.... The extension must load after app.js and use its existing runtime/session transport.
- Backend health, native installation-check and mocked browser tests are distinct from authenticated portal acceptance. State that limitation explicitly and do not report portal recovery before observation or user confirmation.

## 2026-11-10 log/DB navigation and authorization

- Latest explicit user instruction authorizes both viewer tabs and deploy; DB access belongs only to verified user_id rlckd9646, while every authenticated account can read processing logs. UI visibility alone is insufficient; direct DB queries must also be denied.
- Keep logs as a fixed read-only projection (all/purchase/regular/recent jobs), not an arbitrary table browser. Raw tables belong to the restricted DB view. Parameterize search, bound paging, close SQLite connections, open DB in mode=ro, and clear viewer data on logout.
- Trust the existing native host's server-side request.state.accounting_identity after its signed portal verification, as the current application's _browser_identity already does. Otherwise require a real browser session. Query parameters, forwarded IP, arbitrary identity headers and a native marker alone never confer access. Do not modify the manager-owned portal/native SSO wrapper.
- Preserve old /admin-db entry as a same-origin redirect to #db under the current portal prefix. Reuse existing requestJson transport, session handling and safe HTTP errors in both views. Preserve existing purchase/regular selection and actions.
- Use an isolated worktree because the original source tree contains unrelated modifications/deletions. Commit only relevant source/tests/docs; Graphify's large regenerated artifacts stay local. Back up before deployment and restart only the verified pinned backend after the host's read-only installation-check reports activeJobs=0.
- Actual ERP/printing/mail actions are outside this UI task; no live transaction is required to validate navigation or read permissions.

## 2026-11-05 approved narration suffix preservation

- User's latest instruction approves the previously presented scope and specifically limits changes to text before " - ". Keep the current vendor suffix exactly; do not append (주), change supplier names or add alias matching. No further approval is required for this scoped backup/test/deploy.
- Only the existing shared maintenance summary string changes. Preserve site/month selection,250000 supply predicate, account/amounts and V.A.T prefix. Existing completed voucher correction and physical reprinting are outside this request.
- Actual ERP execution imports this builder on243, so server source activation alone is insufficient. Require fresh243 bundle equality and readiness before reporting rollout complete; both verified09:03:37. The successful payload tests and installation checks do not claim an actual new printed voucher was observed.

## 2026-11-04 approved automatic-mail recovery boundaries

- Current explicit repair instruction authorizes implementation/deployment of the explained report-read and failure-recovery fix. November parser failure discovered during tests is in the same dispatch path and must be fixed before rollout. It supersedes the earlier DB-lock-only explanation; historical locks remain a separate demonstrated fault.
- Require separators and complete date components, or explicitly supported compact dates; never split11/12 into month1 and day1/2. Invalid dates fail instead of being truncated.
- Report/history reads must not initialize schemas, repair invoice rows, or invoke ERP/PDF readiness work. A failed or corrupt snapshot aborts the report, so incomplete data cannot generate false supplier reminders. Preserve the latest200-row compatibility limit.
- Preserve legacy send keys; any successful internal entry for that date satisfies the daily report. Supplier cycle success remains independent and is saved after each accepted message. Recheck current invoice state before retries. Explicit force behavior remains available. Serialize same-host dispatch across threads/processes.
- A refused primary recipient is failure even when CC succeeds; a refused CC must not resend an accepted supplier message. An error closing SMTP after accepted DATA is not a failed send. This does not claim exactly-once delivery through an ambiguous DATA acknowledgement or a crash between SMTP acceptance and ledger persistence.
- Deployment is one source file on105; no portal35, shared bridge, authentication, financial replay or supplier-force tests. Observe the real scheduler after restart; preserve all historical success keys.

## 2026-11-02 WEHAGO runtime recovery boundary

- Install missing vendor modules on105 only. Preserve portal35, public ports, authentication, existing243 routing, business records and user Downloads. One-time Agent launch task removed; vendor startup registration retained.
- A Save-button dispatch is not PDF success. Use a bounded synchronous request; timeout is uncertain dispatch, so continue file/overwrite verification without clicking again. Keep existing native-only PDF validation.
- Vendor export may retain default TX2A filename. Recover only a fresh, stable Developer Express tax invoice whose single management number exactly equals the requested WEHAGO document ID. Do not infer identity from amount, filename prefix or newest-file order. Copy without replacing an existing accounting file and retain the vendor original.
- Recovery completion means original tax PDFs and unique list rows are verified. Subsequent automatic ERP/output may still be running; report their actual state separately.
- Retry through existing manual mail collector and processed-message/PDF deduplication. Never manufacture DB rows or substitute browser-page PDFs. Observe existing243 scheduler rather than manually replaying financial work. Spooler evidence is distinct from physical paper receipt.

## 2026-10-30 output evidence and retry boundary

- Calculate PDF availability using full invoice metadata before stripping private/detail fields from list responses. Derive print evidence from persistent output_print tasks, match semantic documents by standardized filename rather than selection-relative file_index, and preserve earlier successful documents when a later retry contains only some files.
- Separate PDF ready, verified Windows spooler submission, unverified submission, unknown legacy result, and changed-after-print files. Manual invoice completion is not proof of ERP save. Never call a queue acknowledgement proof of physical paper output.
- Failed-only retry requires a verified accounting identity, one invoice, physical printer, a fresh server state token, no active work, and matching displayed/current printer mapping. Recompute failed keys server-side under a retry lock and reuse output-set existing_only; successful/unknown/missing-PDF documents are not silently replayed. Existing-only requests cannot trigger Zoom expense generation.
- Normalize NFKC and allow won/backslash currency prefixes only after labeled totals. Require a whole integer token and valid comma grouping. Unit-price/account numbers, malformed/negative/decimal values do not become totals. Conflicting totals and multiple candidates still require manual choice; six drafters, company/site and30day guards remain unchanged.
- Keep main app.js byte-identical because portal transport adapts its source; new status display observes existing fetch responses in an isolated asset without issuing background requests or altering authentication. No portal35/shared service changes.

## 2026-10-29 mail dispatch integration boundary

- Reuse start_approval_lookup through the existing worker wrapper only after purchase analysis has been saved. Do not pre-mark running in the new mail path: the shared service owns eligibility, deduplication and the running transition.
- Approval remains optional. Startup failure is separately logged and must not decrement successful analysis or block subsequent records. Search failures/review stay in existing approval metadata, leaving ERP and printing state unchanged.
- Apply to newly saved purchase records only; no periodic retry of all historical errors, completed PDFs or duplicate mails. Preserve current approved30-day matching and explicit candidate choice.

## 2026-10-29 distinguish unattempted approval lookup from no match

- No approval PDF does not prove a search failed. For #279, the complete log timeline plus matching active worker source establishes that automatic mail analysis omitted dispatch entirely. User retry is the first recorded search and succeeds through the unchanged order-number path.
- Diagnose this omission separately from amount parsing, 30-day filtering or portal availability. This inquiry made no production edits or replay; any follow-up must reuse the shared approval service and preserve completed attachments and ERP/output state.

## 2026-10-28 thirty-day window supersedes seven-day production policy

- Explicit user instruction supersedes prior7daypolicy: allowcompleteddate fromanchor-30days throughanchorinclusive;31daysold/futuredated excluded. Usefixeddaycount,notcalendarmonthshortcut. Historicalbenchmark usesidenticalsharedconstant; retainprior7daybaselineartifact.
- Multipleeligibleamount-searchcandidates requirerequesterchoice. Originaldocument linksareviewonly; selectingaradiodoesnotsubmit; separateconfirmbuttonneededandnodefaultchoice. Keepverifiedsession,search-id,fingerprint,truncationandserver-sidefreshsearchchecks.
- Showonlyvalidatedlabeledtotalsas본문합계;show확인필요whenunknownandlabelinvoiceamountas검색기준. Do notsilentlydeclareunknownbodyamountmatched. Currencyparserrepairisnotpartofthiswindow/selectionchange.
- Currentfrontend mainapp.js andportal35/sharedrelay/authcontract remainunchanged. Globalportalroot502isaseparateunresolvedavailabilityobservation,notproofofafeaturedefectoranidentified35rootcause.

## 2026-10-28 retrospective approval scoring policy

- Manual cohort requires explicit Korean upload log prefix 품의결재본 첨부/교체, not filename guesses. Use current retained PDF header identity as ground truth; exclude related-document references. Visually identify scanned headers before live retrieval.
- Freeze first logged approval lookup or manual upload as historical anchor, independently of outcome; preserve inclusive anchor-7days..anchor and six-account policy. Current parsed invoice context/current groupware permissions are used, so this is not a complete as-of database reconstruction.
- Evaluate amount fallback alone to simulate missing attachment filename order numbers; do not present the result as overall order-first workflow success. Separate auto_correct,auto_wrong,review_correct_candidate,not_recovered,error; all records remain in denominator. No automatic decisions means automatic precision is undefined.
- Ground-truth doc-number searches may diagnose failures only after scoring and cannot contribute to recovery rate. Do not silently tune matcher or widen dates during baseline validation. Preserve operational data/source; report tuned-cohort improvement separately and obtain fresh-case evidence before claiming general accuracy.

## 2026-10-28 approval amount fallback implementation

- Preserve existing order-number attachment search behavior; fallback only on explicit order extraction/matching miss. Login/runtime/timeout/PDF-save failures are not treated as evidence that no approval exists.
- User approved current six 전산2파트 accounts only. Compare document DRAFT profile business email account, not display name or organization-tree member id. Config defaults to the approved six; no public unauthenticated policy editor.
- Seven-day reference is the actual search day, inclusive today-7days..today, using completedAt, never draftedAt. Persist reference and fingerprint; next-day or changed-document choices must re-search. Historical retry does not silently widen the range.
- Total is an exact labeled whole-KRW total, not arbitrary occurrence/unit price. Unknown/conflicting form/site/vendor information requires review; wrong body total/site/order/account/date is excluded. Truncated search never auto-selects and disables manual choice until complete search succeeds. Multiple candidates never pick first/newest/best-score, even when one contains the order.
- Live portal verification uses read-only selection and the reason dialog. Do not trigger an operational re-search/association or replay a completed purchase merely to demonstrate UI; full association was already tested on the isolated copy.
- Selection/retry only associates verified approval PDF and preserves invoice/ERP errors/status. No new ERP/print work. Atomic BEGIN IMMEDIATE merge compares search-id and identity fingerprint and rejects a manual attachment winner. Background lookup shared by API and worker prevents double runs. Main app.js remains byte-identical; separate feedback module calls its existing authenticated requestJson.

## 2026-10-28 purchase feedback compatibility

- Department validation runs in the browser before single purchase execution and server-side before any batch job is created. Explicit blank dept is not silently inferred from an unrelated title; legacy records without a dept field retain existing context inference. Consumables remain exempt; existing completed document output is exempt from new ERP validation.
- Preserve the post-save duplicate-voucher guard before saving analysis. Use string HTTP422 details below600characters so existing portal response guard and error handling remain compatible.
- Keep production app.js byte-identical because portal adapts that source. Add separate feedback JS/CSS and two index references. Observer delegates fetch unchanged and reads clones; no new API polling, auth headers or tokens. Targeted department alert handling replaces only those alerts with centered dialogs.
- Historical277 has no saved approval_fetch_error/status, so do not invent a historical failure cause or edit its data to demonstrate the new UI. Verified the live dialog with actual failed record236. No completed approval found by attachment filename does not prove the filename omitted parentheses. State the actual search result and tell users to check `(order number)`, exact order and completed approval. Retain raw operational logs server-side; do not present tracebacks/credentials in user dialogs.
- Missing approval never blocks otherwise available voucher/tax/expense printing. Ordinary users get an actionable banner and one dialog per selected invoice/failure occurrence; no repeated alarm on every poll.

## 2026-10-28 everyone can use the purchase shared executor

- Interpret the current request in its purchase-processing context: production wildcard applies to purchase one-click/direct ERP/expense generation. It does not silently change regular manual processing; existing automatic regular243 routing remains.
- Use full-token * in PURCHASE_SHARED_USER_IDS, retaining exact allowlist and empty-list local modes for compatibility/rollback. Every wildcard caller must have a nonempty verified user identity; API authentication and PC binding remain unchanged.
- Execute on the configured exact ready Agent/IP and fail explicitly when unavailable, never fall back to another desktop. Keep actual author and selected output printer/Agent separate from executor. Existing saved documents still output without ERP replay.
- Restore the observed502 without broad process termination: recovery requires a single guard candidate matching the stored executable, exact arguments,PID and creation time, with no listener and a second identity check immediately before stop. Other processes/listeners/ambiguous state are rejected.
- Use the verified public loopback version endpoint for liveness. A protected /health403 is an authorization response and must not trigger endless restarts; do not relax NativeGuard or forge portal identity.

## 2026-10-27 missing purchase approval is an output warning

- User explicitly accepts an absent approval attachment while requiring voucher/tax invoice/expense output. Approval lookup and data remain unchanged; only output completeness rules change. Available approval PDFs remain included. Explicitly selecting a missing approval still errors.
- Default purchase output must retain all three required accounting documents; it must not silently print only a tax invoice when ERP or expense output failed. Existing-only output cannot generate a missing expense report.
- Missing optional approval is recorded in docs/skipped_docs and the invoice warning log. A saved three-document set qualifies for one-click output reuse, preventing duplicate ERP entry merely because approval is absent.
- Re-read live state before recovery: #277 and#278 were already acknowledged by the printing Agent during investigation. No duplicate print/ERP submission is justified. Distinguish spooler acknowledgement from actual paper receipt.
- Keep native portal/frontend/auth untouched; deploy only the verified production-matching output module, preserving unrelated local changes through selective staging. Server bundle changes use the existing Agent self-update mechanism; verify243/Hyeon readiness before completion.

## 2026-10-27 actual imports supersede package-file inference

- Correct the earlier package suspicion: real imports all pass from Python315 user-site. Do not reinstall packages into315 or attribute its failure to missing modules.
- Fix the demonstrated recovery-tool blocker with the already used/tested3.11 runtime while retaining CA and hostname verification. Keep global315 and shared105 certificate/35 configuration unchanged.
- The initial repair failed at its additional TLS gate; do not label that automatically as the original launcher's root cause, since the existing launcher uses --insecure. Require actual v2 Agent execution/heartbeat evidence.

## 2026-10-27 targeted recovery instead of speculative shared deployment

- Existing immediate-fix authorization covers preparing the Hyeon-only repair. Primary agent works alone; shared105/35/243 code and account mappings are unchanged.
- Prefer a healthy existing interpreter after real imports. Otherwise use a separately installed user-scope3.11 base plus a new isolated runtime, retaining existing Python and installed business data. Backup the launcher before pinning the verified executable.
- Verify Python HTTPS using the installed CA, propagate native exit codes, keep errors visible/redacted and store results locally for user-directed transfer. No automatic uploads or synthetic ERP/print tasks.
- Package delivery, Agent process launch and server readiness are three separate milestones; the latter two remain unverified on Hyeon's PC until execution and heartbeat evidence arrive.

## 2026-10-27 installed files versus a running Agent

- The returned Hyeon report proves254 files/registration and missing Agent execution, not completed dependency installation.
- Package-file checks cover only adjacent Lib/site-packages. Do not assert all packages are absent or Python3.15 is incompatible without actual interpreter/import evidence; user-site/venv and the launcher's selection remain unknown.
- Current HTTPS200 establishes reachability at16:18. Historical timeout counts without endpoint/time and unauthenticated portal302 do not resolve startup root cause or common502.
- Capture launcher/runtime/import/pip outcomes before changing production behavior speculatively.

## 2026-10-27 bounded setup-read retries and separate PC diagnosis

- Preserve the exact portal-adapted app.js and extend only the separate response guard. Retry only same-origin GET /api/setup/status on502/503/504, at most twice, retaining the existing authenticated fetch chain and request arguments.
- Do not retry mutation methods, other endpoints,401, cancellation or arbitrary network failures. Surface persistent failure and retain accurate missing-Agent state; retries are not proof of installation or a gateway root-cause fix.
- Keep proxy failure and Hyeon's missing new-PC heartbeat separate. Diagnose from the report executed on that laptop; do not attribute another user's unbound Agent to him or alter account binding without evidence.


## 2026-10-27 preserve portal source adaptation while fixing responses

- A controlled rollback proved the11:28 response-parser refactor caused the current portal app.js delivery rejection. Correct the prior hypothesis openly and distinguish this from the earlier intermittent IIS502.
- Keep the main request-helper source that the portal already adapts intact. Apply API text-response validation in a separate preloaded script, outside those helpers. Always delegate to the existing authenticated fetch chain with unchanged arguments; keep401/logout behavior and binary Response methods.
- Do not alter or bypass35 authentication, account mappings, signed context or transport policy. The105-only compatibility fix is within the user's existing instruction to fix observed issues immediately.
- Use a visible startup failure notice for script-load errors. Never silently retry purchase/uploads to hide a gateway failure. Production recovery requires live page/setup/status verification, beyond unit tests or backend200 alone.
- Completion of the blank-screen repair does not establish that intermittent portal API503 is fixed. Preserve the explicit residual warning and avoid a whole-system recovery claim.


## 2026-10-27 response errors and diagnostic privacy

- Existing user instruction to fix observed issues immediately authorizes the scoped frontend correction. Primary agent works alone; preserve active owner-deployed authentication/transport and inspect current105 source before editing. Change only two staticfrontend files for this fix, with exact baseline hashes and backups; do not restart business services.
- Reject non-JSON API responses, includingHTML with200; never display gatewayHTML as user-facing text or silently interpret it as missing prerequisites. Preserve verified401 handling and structured business errors. Never automatically resubmit uploads/business mutations to hide transient failures.
- New-PC diagnostic collects whitelisted metadata and error classifications only, stores locally, and lets the employee/user choose delivery. No credential/raw-log/document collection or automatic upload; no settings mutation or package installation. Do not reuse unrelated accounts or reassign another user's Agent.
- The intermittent IIS502 requires evidence from the owner-managed35 proxy path; a successful105 API probe does not alone identify its cause. Partial frontend correction and one successful purchase view are not full incident resolution.

## 2026-10-27 authenticated Agent binding; preserve portal ownership boundary

- User's latest instruction authorizes immediate routine fixes without repeated implementation-approval questions. Keep separate accounting login; no password synchronization, login removal or bypass of portal validation.
- NAT compatibility uses a server-verified accounting session, never user_id alone or a public-IP-to-PC mapping. Tokens are random, stored by hash, expire after12 hours and invalidate on password change/logout. Bind a unique recent owned Agent, prefer an identified direct PC even during its restart, then pin identity. Ambiguity/missing ownership does not dispatch work or switch to another user's PC.
- Session-bearing setup/printer/install/business requests use the same owner; Agent heartbeat/job traffic retains actual transport IP. Preserve shared243 execution and original caller/output/printer behavior.
- The central portal runtime is independently broken after its route rename. User identifies35 as the team lead's active server. Prepare a narrowly scoped alias-validation candidate for the owner; do not modify35, replace its transport/security checks, or send messages without authorization/access.
- Login forms must remain POST-only and unable to submit before their JavaScript handler attaches. This prevents a script-loading failure from placing a password in a URL. Password rotation remains a user-controlled action.

## 2026-10-27 migrate active Agents before closing legacy listeners

- User authorizes both old web addresses to close after completion.3010 is a TLS bridge to the same original backend; close8081 externally by binding127.0.0.1 and disabling only its owned allow rule. Do not terminate the backend needed by3010 or touch the unrelated105:8080 app.
- Canonical installer endpoint uses explicitly configured WEB_PUBLIC_ORIGIN; an old download URL must not reinstall an obsolete Agent address. Without an explicit origin, preserve previous request-origin behavior.253 updates active Agents and startup launchers to3010; no ERP/printer business logic change.
- Keep121's307 ->3010 compatibility while Hyeon's already-offline Agent still references121. Once it migrates, cleanup is already authorized: disable the redirect task only, retaining recovery data and management access. Do not describe the temporary redirect as an active business server.
- Readiness/routing/package verification is complete for four active PCs, including243. Actual ERP save and physical output are observed on the next genuine business request, not fabricated migration work or replayed historical invoices.

## 2026-10-27 respect public3010;scope any firewall repair narrowly

- Public accounting address is now https://172.16.19.105:3010, confirmed by user and live TLS/health.3010 is the existing PortalConnectedSystems native bridge; original252 backend8081 remains its underlying service. Do not stop it or blindly change backend bind ports.
-243 timeout is explained by Gimje policy11 deny with silent drops. User-identified205 already provides the correctly ordered/source/port-scoped allow, but its destination object points at172.16.10.105, not accounting172.16.19.105. Correct205's destination reference rather than adding a duplicate policy or broadening155. Preserve the shared existing10.105 object unless all consumers are explicitly reviewed; the initial new-policy recommendation is superseded.
- Current task authorized inspection. Configuration changes and end-to-end243 acceptance remain the exact next step; retain original policy evidence and do not replay financial work during network diagnosis.

## 2026-10-26 single backend moved to105; preserve request/output ownership

- The live external SMTP250/read-only IMAP gate authorized the already-requested idle cutover.105:8081 now owns WEB/DB/mail/due scheduling;121 retains recovery files and307 old-address compatibility only. Preserve the existing accounting interface and unrelated target8080 application.
- Source121 cannot itself reach105, so old-address compatibility redirects the caller rather than proxying via121. Agent/server TLS trusts the preserved CA with a105 leaf SAN. Target business task retains its original Interactive login-session requirement; do not claim unattended reboot recovery without testing that requirement.
- Every file participating in Agent bundle hashing must be included in the installer payload. Deployment Python now ships with deployment scripts;252 forces consistent package installation. Keep this fix scoped to packaging/version/regression coverage.
- Treat243's missing fresh heartbeat plus browser TCP timeout and zero target-NIC packets as an unresolved network path failure, not evidence that ERP/config/printer prerequisites vanished. Do not reset financial status, switch execution owners, add speculative alternate ports, or replay jobs to diagnose connectivity. Full shared-executor migration acceptance requires243 ready on the exact bundle.
- A rollback after activation requires latest105 business state to be frozen/synced back first. Preserved121 is a recovery baseline, not permission to overwrite new transactions or restart a second collector/due sender.

## 2026-10-26 preserve the existing application during server migration

- User rejected the separate migration preview. Server relocation must preserve the original UI and workflows; do not introduce a new dashboard, read-only replacement or user-facing restrictions without a request.
- During staged migration,105 may forward the original live application to the single121 business backend. Be explicit that data/ERP/mail still run on121 until actual cutover. Preserve original client IP and use source Host so account/printer resolution and Agent installer URLs remain consistent.
- Keep copied target backend stopped/private8082/background0 while public frontdoor owns8081. Final handover requires fresh data sync, working mail and sole new business execution; source recovery files remain available. Preserve unrelated services and pre-existing checkout changes.

## 2026-10-22 opt-in shared purchase executor

- Use a complete-account-ID allowlist plus an explicit target Agent ID/IP. Enable Song's account only in production; empty allowlist preserves the default local behavior. Shared-PC readiness fails explicitly without switching execution to another PC after a failure.
- Separate execution ownership from business ownership: ERP and Excel may run on 243; processor/document author stay with the requesting account, and one-click output returns to the request's original Agent/printer. Existing document sets retain output-only handling.
- Use the existing synchronous Agent task loop for both purchase and regular work. Shared purchases keep strict purchase checks, allow more RD Viewer/PDF wait time, restore task-scoped environment settings, and close their ERP session after each task.
- Preserve ERP_SAVE_CONFIRM_REQUIRED across metadata/PDF updates. For older cleared errors, inspect only the current failed task belonging to that invoice. Explicit reset to waiting acknowledges prior voucher review. Route changes never authorize automatic recovery/replay.
- Roll back new routing by clearing PURCHASE_SHARED_USER_IDS and restarting after active work finishes. Preserve queued targets and current DB data; an old DB snapshot is evidence/recovery material, not an automatic release rollback step. Operator notes: `docs/purchase-shared-agent.md`.

## D-057 - Document completion must match the actual Agent result and invoice schema

The purchase expense-report endpoint must reconcile the current generation job with the persisted metadata in invoice data/raw. A completed Agent job must not become a false timeout because a handler checks a nonexistent top-level field; merely finding an older PDF is also insufficient proof of a newly requested generation. Keep the existing ERP failure state separate from document-generation results, and avoid replaying ERP or printing to resolve a false document error. All rendered dates require calendar validation and complete month/day tokens, including display-only formatters.

The user subsequently explicitly approved implementation and agent-side server access recovery. v1.0.249 checks current done job + matching upload ID + existing PDF, and validates displayed dates through the shared ERP parser. One scoped #272 regeneration passed the real endpoint and complete-page QA; its stored output-set copy was updated without replaying ERP or printing. Preserve the manually attached voucher and existing ERP error state rather than silently treating document completion as an ERP recovery.

## D-054 - Invoice date strings require calendar validation

A nonempty string or eight numeric characters is insufficient proof of an invoice date. Month/day tokens must not be split from within another number, and every candidate must pass calendar validation before persistence or ERP use. Invalid metadata should fall back to source PDF evidence rather than flow unchanged into ERP. Recover the exact invoice date from the original document, never substitute receipt date merely to remove a missing alert. A failed invoice may be retried only after its full execution evidence establishes that ERP save was not reached.

## D-055 - Self-update must preserve the running installation location

Pinning an Agent launcher to an isolated runtime is insufficient if its updater invokes an installer that always targets the Desktop development folder. Self-update now passes its actual `PROJECT_ROOT` as a child-process installation override; the installer resolves that absolute root and checks every recursive cleanup target is its intended immediate child. Manual installation retains the established default. Never let a runtime update reset the editable repository; retain source/tests outside disposable runtime cleanup.

Updated: 2026-08-25

## D-001 — actual code is the source of truth

When old Markdown, Graphify output, and current code disagree, verify the active root and follow current code. Update documentation; do not change runtime behavior merely to match stale documents.

## D-002 — preserve the operating-server/Agent split

Current implementation keeps orchestration, mail, database, and document-set work on the operating server while manager-PC Agent handles ERP GUI, Excel COM, and local printing. The external ERP RFP is a future official-integration target and does not redefine the current architecture.

## D-003 — no destructive cleanup

Historical `_codex_*`, `_release_*`, `_hotfix_*`, ZIP, and backup artifacts are not deleted in this task. `.gitignore` and `.graphifyignore` exclude local investigation/stage copies without altering their contents.

## D-004 — canonical session memory

Use `SESSION.md`, `TODO.md`, `DECISIONS.md`, and `DEBUG.md` as the compact current handoff. Older status, devlog, and AI-memory files remain historical references.

## D-005 — behavior-preserving asset sources

- Restore setup `.cs/.exe` from Git HEAD; audited copies are byte-identical.
- Keep the current 10,279-byte `zoom_billing.py`; it matches the newest preserved candidates.
- Restore frontend static files from HEAD, `index.html` from fix210, and `app.js` from fix214 so later UI behavior is not reverted.

## D-006 — Graphify scope follows active source roots

Use `.graphifyignore` to exclude generated outputs, local investigations, release/check/stage copies, recursive support copies, and standalone audit utilities. The regenerated graph covers 64 active code files with zero historical source-path hits; preserve `graphify-out/GRAPH_REPORT.md`, `graph.json`, and `graph.html` as the tracked navigation outputs.

## D-007 — distinguish static verification from operational E2E

Syntax, imports referenced in source, DOM mappings, artifact presence, hashes, and graph scope are safe local checks. Starting schedulers or exercising ERP GUI, credentials, printers, and production-like queues requires a controlled deployment environment and remains explicitly unverified here.

## D-008 — preserve concurrent remote work

When `origin/main` advanced to `c20a96c`, do not force-push or rebase through the dirty WEB/Agent 1.0.228 worktree. Publish the focused reconciliation commit on `codex/reconcile-state-20260812`; integrate only after comparing the independently added `excel_voucher_web`, manager changes, current-state documents, and Graphify scope.

## D-009 — WEHAGO accepts native PDFs only

A WEHAGO result is valid only when its producer is Developer Express/DXperience and invoice identifiers are present. Chrome/Skia captures of the surrounding web page remain blocked even if they contain readable invoice text.

## D-010 — server-session native controls are authoritative

Do not depend on foreground RDP mouse control. Detect the Duzon preview by window title and use Win32 messages for the PDF, filename, and Save controls. Avoid recursive UI-tree enumeration of Chrome and the Duzon report viewer.

## D-011 — a successful duplicate is not a collection failure

When a retried mail produces and validates its native PDF but its invoice identity already exists, report it as a duplicate with zero failures. Do not create a second DB row solely to prove retry success.

## D-012 — document authors come from authenticated user identity

Cash-disbursement document authors must use the authenticated WEB user's display name (for example, `reum0009` resolves to `구름`). Machine/Agent identifiers such as `reum-reum` are routing identities and must not be shortened into document author names. Existing incorrectly generated reports require both metadata correction and PDF regeneration before printing.

## D-013 — one canonical host owns the noon alert

The regular-due noon status email is permitted only when alerting is explicitly enabled and the running hostname matches `WIN-2H29RFPBUMN`. Copied backend/Agent bundles must remain silent even when they retain mail settings. This prevents duplicate, stale-state `[누락]` messages without weakening the canonical server's check.

## D-014 — historical author repair is recoverable and does not rerun ERP

Before regenerating affected cash-disbursement PDFs, copy the prior reports to a timestamped backup. Correct only author metadata, regenerate through the already connected responsible Agent, preserve any pre-existing ERP error (notably `#205`), and print only the corrected cash-disbursement PDFs. Do not rerun ERP merely to fix a document author.

## D-015 — cash-disbursement PDFs use portrait A4 and the form's real bounds

The Excel export helper must explicitly use portrait A4 and print area `$A$1:$R$20`, the actual cash-disbursement form. Do not include the template's unused rows 21–42 because they shrink the form. Landscape output is not the required physical print direction. A regenerated server file must be one portrait page and retain the canonical author.

## D-016 — final printing follows server-file visual verification

For layout corrections, first regenerate without printing and validate the exact server PDFs. Do not submit test pages unless the user explicitly requests another print. A successful generation job alone is insufficient; orientation, page size, and author must match the requirement while ERP status remains unchanged.

## D-017 - the noon sender is a process-wide singleton

Canonical hostname and explicit enablement remain necessary, but they are not sufficient when stale backends survive on the same server. The regular-due scheduler must acquire a non-blocking OS file lock in `C:\ERP_DB` before its thread starts. Only one canonical Common Startup link may launch the backend, and deployment must reject any additional 8080 listener. Sender host/PID headers and lock-owner status are retained as operational evidence.

## D-018 - Excel paper-size selection is opportunistic; the PDF contract is authoritative

Printer drivers can reject Excel's `PageSetup.PaperSize` setter even when the template can still export. Cash-disbursement generation must therefore keep portrait orientation, `$A$1:$R$20`, and one-page fit, tolerate only the paper-size setter failure, and enforce the final contract by vector-normalizing the exported file to one exact portrait-A4 page. Automatic Zoom retries use a 600-second cooldown so a persistent workstation/driver fault cannot create a failure job every minute; explicit user requests bypass that cooldown.

## D-019 - Gemini configuration stays external and uses the maintained SDK

Purchase analysis uses `google-genai`, reads both API key and model from environment-backed settings, and defaults the model to `gemini-3.7-flash`. Secrets must remain in the operating server's `.env` and must not enter source, tests, logs, or session documents. On the Windows operating server, Google API clients use a `truststore.SSLContext` so certificate validation follows the Windows trust store; certificate verification is never disabled.

## D-020 - do not silently substitute a model in comparisons

If the requested historical model is no longer callable, report that boundary and use clearly labeled historical outputs only when the source proves which model produced them. Do not replace `gemini-2.5-flash` with 3.6 or another model and present that as a 2.5 comparison. A fair live comparison keeps the same source PDFs, prompt, parser context, JSON mode, and temperature.

## D-021 - Gemini uploads use disposable ASCII filenames

Keep original Korean document paths and filenames unchanged in ERP storage, but copy the two upload inputs into a bounded temporary directory as `tax_invoice.pdf` and `quote.pdf`. Upload only those copies, remove the temporary directory on every exit path, and delete every successfully created remote Gemini file in `finally`.

## D-022 - Gemini request retries are bounded once

The SDK request timeout is 60 seconds and its total attempt count is 2, with a one-second initial delay and five-second maximum delay. Callers must not add another retry loop around `_ai_parse`; a failed bounded request falls back to the fast parser so a transient provider outage cannot hold the purchase workflow indefinitely.

Production acceptance for document-upload changes uses an existing invoice through `_ai_parse` directly, never the persistence API. The check must prove the result model and totals, temporary-file cleanup, and unchanged invoice state before and after the call.

## D-023 - management benefits use operating evidence plus disclosed assumptions

The executive deck uses the current read-only invoice mix and date window for volume, but it does not present unmeasured handling times as observed facts. Regular `20 -> 5 minutes` and purchase `35 -> 8 minutes` are conservative pre-interview assumptions, shown directly on the calculation slide and in speaker notes. Future revisions replace those values only with measured operator data; the value case emphasizes deadline stability, error reduction, traceability, and search-time reduction rather than headcount removal.

## D-024 - external-development cost is a planning range, not a quote

Use official 2026 Korea AI Software Industry Association applied-SW wage data as the labor baseline, then account for analysis, UI/data/log implementation, ERP/portal/AI integration, testing, deployment, documentation, warranty, and integration risk. Present `KRW 55-80 million` initial build and `KRW 6-12 million` annual maintenance as a realistic planning range with VAT, infrastructure, and paid licenses separate. Actual procurement requires scoped vendor quotations.

## D-025 - the executive deck shows business outcomes before operating detail

Use a 12-slide flow of impact, automation scope, actual function/output evidence, simplified operator work, time/cost reduction, and replacement value. Exclude error-log and retry mechanics from the main deck. Feature slides use newly captured application content without browser chrome, and output claims use actual generated voucher/report files. Every title stays on one line; measured operating data and planning assumptions remain visibly separated.

## D-026 - automation elapsed time is not labor time

Count only the operator's active click and result-confirmation time after adoption; exclude unattended system processing because the operator can continue other work. For the executive floor calculation use one hands-on minute per case, 240 regular cases/year from completed-month production volume, 250 purchase cases/year from the user-supplied operating average, and the official 2026 minimum wage of KRW 10,320/hour. Treat external rebuild and outsourced-maintenance estimates as appendix replacement references, never as the current system's operating cost or direct ROI denominator.

## D-027 - slide titles name the subject instead of stating the whole argument

Use concise functional titles such as `원클릭 회계처리`, `연간 업무시간 절감`, and `운영 경제성 판단`. Do not repeat time/cost metrics in the system-summary slide; reserve quantitative evidence for its dedicated impact slides. Merge redundant overview slides before adding more pages.

## D-028 - ERP retry requires proof that the prior save did not commit

A missing voucher PDF does not prove that the ERP voucher itself was not saved. The current flow sends Ctrl+S before opening RD Viewer, and a later print failure can therefore leave a committed ERP voucher behind. Do not automatically retry or re-enter such a purchase job until K-System is checked for an existing voucher. Management-item completion must mean that the selected ERP relation value was read back and matched, not merely that a paste/Enter sequence was sent.

## D-029 - purchase and regular ERP automation use separate runtime profiles

Keep the slow-PC safeguards for `regular_auto` on the 243 PC. Apply the faster navigation, field-verification, management-item, progress, and output timeouts only to interactive purchase tasks on ordinary operator PCs. A fast path may skip redundant scans only when the existing final form-readiness check and fallback remain in place.

## D-030 - vendor selection is exact and post-save output failure is a guarded state

Every vendor relation row must close any stale popup, open the popup from the current row, and select a result whose normalized business number exactly matches the requested 10 digits. Never infer success from keyboard input alone. After Ctrl+S, failure to open RD Viewer, open the print dialog, or create the PDF must raise `[ERP_SAVE_CONFIRM_REQUIRED]`; automatic/direct retry is blocked until the operator checks K-System and explicitly resets the invoice.

## D-031 - production deployment does not use a save-risk invoice as its acceptance test

Deploy and verify source hashes, tests, HTTPS health, version, listener ownership, scheduler lock, Agent heartbeat, and bundle hash without running ERP input. When an earlier attempt may already have committed through Ctrl+S, first inspect K-System for the existing voucher. Validate live exact-vendor selection on the next safe new purchase case, not by replaying the risky invoice.

## D-032 - critical ERP header fields never use the purchase global-fast path

Purchase tasks may optimize menu navigation, progress posting, grid management, and output polling, but 회계단위, 전표관리단위, and 회계일 must retain stable key pacing and mandatory value read-back. After a field or dropdown transition, reconnect the active K-System main window before continuing if the UIA provider is invalid. A disconnected or unverifiable header is terminal before grid management and before Ctrl+S; cached screen coordinates are not sufficient proof that the ERP form is still valid. This narrows D-029: purchase speed improvements cannot include skipping verification of critical header fields.

## D-033 - do not run a self-updating Agent against an editable mismatched worktree

When the local source tree is newer than the production Agent bundle, stop only the exact Agent process before editing or verification. Otherwise its normal self-update can replace in-progress source and test files with the older server bundle. Restart the Agent only after production publishes the matching version and verify both version and bundle hash through setup status.

## D-034 - K-System vendor selection uses the proven default-focus keyboard contract

Live inspection supersedes the exact-result portion of D-030: the vendor popup's visible result grid does not expose rows or cells through UI Automation, so an exact UIA result-cell scan cannot validate or select a vendor. Do not call `popup.set_focus()`, infer/click a search Edit, or scan UIA result cells. Close any stale popup, open the current row's popup, preserve its default search-box focus, and use the established business-number sequence `Ctrl+A / paste / Tab 4 / Down 5 / Up 1 / Tab 3 / Enter 2`. Purchase tasks retain conservative management timing; ordinary-PC speed optimization remains limited to safe navigation and does not alter the 243-PC regular profile.

Direct acceptance may use an existing payload only when the save function is replaced with a hard pre-save stop and Ctrl+S is impossible. A visible final management value plus the pre-save stop is required evidence. This does not clear the duplicate-save risk from older runs that already sent Ctrl+S.

## D-035 - a vendor key sequence is not success without management-value read-back

The popup may keep its default search focus and use the proven business-number keyboard contract, but sending those keys is only an attempt. Success requires the popup to close and the current management panel's visible vendor Edit value to normalize to the expected vendor name. This rule applies equally to VAT and vendor-only rows. A mismatch or missing value retries only the vendor cell and is terminal after the bounded attempt count; it must not advance to save.

## D-036 - purchase vouchers use task rows and a fresh ERP session as authoritative state

K-System can replace the Windows clipboard during startup and a previous unsaved ERP window can leave navigation/focus state behind. Interactive purchase work therefore forces a fresh ERP process and reconstructs the grid clipboard from `erp_clipboard_rows` immediately before form entry. Declared and actual row counts must match. Purchase menu/new-form readiness waits are forced safety values, while the separate 243-PC `regular_auto` profile remains unchanged.

## D-037 - ERP fixed coordinates use target work-area pixels plus a real form anchor

Resolution equality does not imply coordinate equality on a mixed-DPI extended desktop. Fixed ERP points use the freshly enumerated 100% target monitor `rcWork` rectangle when the ERP window is maximized there. A small residual offset is derived from the live `cboAccUnit` control center and applied to form points only. Existing vendor popup keyboard behavior is not replaced with inferred textbox clicks.

## D-038 - progress telemetry cannot control ERP desktop timing

ERP UI actions are authoritative and must not wait for per-step HTTP logging. Progress events are best-effort through a bounded background queue with short request timeouts; stale queued events are discarded before the synchronous final completion/error report. A telemetry outage may reduce detail but cannot fail or slow the voucher input itself.

## D-039 - a control-specific displacement is not a form-wide coordinate offset

An anonymous account-unit ComboBox may be selected from its live rectangle, but its displacement must never be copied into slip-unit, accounting-date, grid, or management-item coordinates. Those fields retain the proven work-area-relative coordinates unless their own independently verified anchor exists. Value verification must ignore static `Text` labels. Interactive purchase pacing is field-specific and moderate: send one action, wait for ERP state, read the resulting value, then advance; neither global high-speed input nor blanket long sleeps are permitted.

## D-040 - SmartBill PDFs use the official print preview and vector layout normalization

Never save the SmartBill detail webpage as the tax-invoice document. Submit the actual invoice form to the official `/xDTI/arap_repo/common/prt_prev.aspx` print preview, preserve its PDF vector content, calculate the occupied bounds from text/drawings/images, and fit that region to landscape A4 with a small even margin. Keep the original file if normalization fails; do not replace it with a raster screenshot. Existing production PDFs may be normalized in place only after backing up both the download copy and output-set copy, without rerunning ERP.

## D-041 - SmartBill receipt approval is a canonical status transition, not a visible-button inference

The print button is not approval evidence. Read SmartBill's canonical `hdndtistatus`; missing state fails closed, and `I` requires clicking only the real receipt-approval control plus the approval iframe's explicit APPROVE action. Continue only after the page reports a non-`I` status and that status is revalidated after closing the modal. The print form itself must reject missing/`I` state as a second gate. Existing completed invoices may have portal approval and PDFs repaired without inserting DB rows or rerunning ERP.

## D-042 - SmartBill PDFs preserve the complete Chrome portrait print artifact

This decision supersedes the layout portion of D-040. Use the official `/xDTI/arap_repo/common/prt_prev.aspx` page, but print it as full A4 portrait with background graphics and native-style date/title and URL/page-number header/footer. Preserve the blank lower page exactly as printed. Never calculate occupied bounds, crop the invoice, enlarge it, rotate it, or convert it to landscape. Receipt-approval requirements from D-041 remain unchanged.

## D-043 - Physical PDF dispatch names the destination printer explicitly

For manual production dispatch, pass the exact registered printer name to the PDF reader's `PrintTo` action and never rely on the Windows default printer. This prevents the default `김제 프린터` from receiving documents intended for `평택 프린터 (172.16.10.172)`.

## D-044 - Deferred mail is not a failed job

A mail-collection run with `status=done`, `failed_count=0`, and only `deferred_count>0` is a successful scheduler check, not a new failure. The UI may show the underlying deferred mail once with its attempt count and next retry time, but must not place every one-minute cooldown check into the failure-job list.

## D-045 - Console rendering cannot determine crawler success

Portal parsing, approval, PDF creation, and DB persistence are authoritative. A Korean diagnostic message that the inherited Windows console encoding cannot represent must be escaped for display rather than raised as a crawler failure. Configure handler stdout/stderr with `backslashreplace`, retain the existing encoding when possible, and keep the business result independent from logging output.

## D-046 - Backend liveness requires a healthy listener, not a live wrapper process

The scheduled-task state and Python PID are insufficient health signals because Uvicorn's Windows accept socket can fail while background scheduler threads keep the process alive. Supervision must probe the local HTTPS health endpoint (or at minimum the 8080 listener) and restart only the identified backend process tree after a bounded failure threshold. Secret values remain outside source, Git, logs, and session documents.

## D-047 - ERP coordinate calibration cannot move a row vertically

The live account-unit control may calibrate a bounded horizontal form offset only. Its vertical displacement is diagnostic and must not alter the slip unit, accounting date, grid, or management-row Y coordinates. A retry that opens a management summary may try bounded X positions on the same row, but it must never probe above or below that row. Vendor selection continues to use the proven popup default-focus keyboard contract and must pass visible value read-back before advancing.

## D-048 - Development worktrees are not Agent installation directories

An Agent updater must not run from an editable repository when production and local bundle hashes can intentionally differ. The local operator Agent is therefore launched from a versioned `%LOCALAPPDATA%\AccountingWebAgent` runtime copied from the exact production payload. The source worktree remains stopped as an Agent target so unrelated local changes cannot be overwritten by self-update.

## D-049 - A payment confirmation is not sufficient evidence for an ERP purchase voucher

Compuzone payment-confirmation mail may provide order number, items, and amount, but it is not an electronic tax invoice and does not authorize a tax-invoice purchase row by itself. Insert the purchase row only from an official tax-invoice portal link, supported attachment, or manually supplied invoice PDF. If payment confirmations are exposed in the UI later, keep them in a separate `awaiting tax invoice` state and merge them by order number when the official document arrives.

## D-050 - Agent polling must not scan historical queue files on the event loop

Completed, failed, and stale ERP queue artifacts are audit history, not task-claim candidates. Agent claim requests must operate on a bounded actionable set and must not synchronously enumerate and parse the full historical queue from an `async` endpoint. Any unavoidable disk scan belongs in a worker thread or a maintained index. Independent page-entry reads should execute concurrently so a noncritical status call cannot delay the invoice list.

## D-051 - 243 정기 폼의 이동형 관리항목 표는 검증 후에만 보정

243의 회계단위 목록이 실제 목표 공장을 포함하고 X 이동량이 안전 범위인 경우에만 이동형 폼으로 분류한다. 왼쪽 증빙 입력칸은 `증빙` 라벨과 실제 Edit 위치로 찾는다. 오른쪽 관리항목값 표는 UIA가 개별 셀을 노출하지 않으므로 검증된 X 이동량과 각 행 중앙으로 클릭한다. 거래처 팝업 선택 후 표시값을 확인하지 못하면 ERP 저장을 금지한다. 다른 담당자 PC의 기존 입력 경로는 바꾸지 않는다.
