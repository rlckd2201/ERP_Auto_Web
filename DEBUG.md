# Debug

## 2026-11-23 original form and Excel activation evidence

- Review artifacts output/zoom_form_20261123. #274 and regenerated #307 PDF both exact A4 and identical35 ruled drawing elements. Visually checked rendered images and matched all ten populated fields against the live invoice independently.
- Isolated automation window logging captured Excel (제품 인증 실패) and Microsoft Office 인증 마법사 just before RPC_E_CALL_REJECTED. Default PDF printer rehearsal did not clear it and restored the prior printer. Office 2021 volume activation retry failed 0xC004F074, configured KMS unreachable to the activation client. Existing Office 2013 retail license reported licensed; it did not remove the Office 2021 prompt.
- Backup C:/ERP_DB/deploy_backups/zoom_original_form_20261123_130451 contains pre-change source and the two pre-correction PDFs. Verified CodePulse deployment13:11:10, both corrected PDFs SHA256b974167e76233fbd356527c98353ef9bcf5d1a4abd0bb39685a56c93ad5f18c9. The 08:42:49 completion and original output receipt remain.8081/3010 HTTP200.84 regression tests and Graphify update passed.

## 2026-11-23 Zoom Excel export verification

- Live agent243 reported the exact new bundle by08:33:52. #307's natural job a8e0e77e-3c43-4724-8994-6f0945284ed6 generated and uploaded a one-page A4 fallback PDF containing307690 and the automatic author. Output job02b98f4e-cbe0-4aac-87a5-8e8b945cbbb0 recorded2/2 files and Windows queue acknowledgment2, then marked 완료08:42:49. Paper was not observed directly. Another61 purchase/shared/output regressions passed, bringing the checks to84.
- Actual 243 rehearsal reproduced RPC_E_CALL_REJECTED at print-area setup and both close/quit calls. #307 also hit the original COM error at08:19:45 after the first file lock had been released. The default printer reported by the Agent is TSC TTP-247. The exact Office/printer condition was not established.
- Windows interactive rehearsal with the real Excel template generated one A4 fallback page with amount/author and zero new Excel processes remaining. Live #307 data passed isolated text verification for date, department, author, title, basis, amounts, payee, body and footer.23 focused tests passed.
- Backup C:/ERP_DB/deploy_backups/zoom_excel_20261123_082328. Operating output_set.py and expense_excel_export.py deployed through CodePulse at08:31:42.8081 and3010 returned200 with bundle4751eed408fb.243 cleaned up independently confirmed old production Excel24500 and test-only Excel14164/31204.
- Evidence output/zoom_excel_20261123 and remote stage C:/ERP_DB/incoming_migration/zoom_excel_20261123. Graphify3830 nodes/11398 edges/118 communities. Backup and probe artifacts excluded from Git.

## 2026-11-13 live schedule snapshot

- Read-only105 regular_due_monitor build_regular_due_report and upcoming30-day evaluation, using the current deployed module and SQLite mode=ro. Stored report/history in output/due_schedule_20261113/report.json in the ac12 worktree; live module copy retained beside it. No send/scheduler/collection/ERP endpoint invoked.
- Current10 rules:6 pending,3 exact received,1 issue-date warning,0 missing. Pending Nov20 autoever/etech and Nov30 daeshinict/dongyang/securepoint/pplus_dlp. Pplus last DLP invoice219 issuedAug31 (quarterly); Cloudoc excluded by configured rule. Ahnlab290 issued/receivedNov6; configuredNov7. Latest AutoEver270 and Etech271 both issuedOct20 with148830/1589236 respectively; these are historical amounts, not confirmed next bills.

## 2026-11-13 EML release evidence

- Worktree C:/Users/user/.codex/worktrees/ac12/회계업무 자동화_WEB_Version; evidence output/eml_dedupe_20261113. Production backup C:/ERP_DB/deploy_backups/eml_dedupe_20261113_135724 includes source, consistent learned_data.db,184-row snapshot and legacy collector state. Remote stage C:/ERP_DB/incoming_migration/eml_dedupe_20261113.
- Operating collector baseline93035b46... was newer than git by419 additions/7 deletions. Synchronized that existing behavior before applying the narrow content check; did not deploy unrelated invoice_db/worker/config drift.
- New collector SHA256796b59297f61332c6af4ce93b8be739d299bf07f294d29656780f6da87c8d1bf; mail_content SHA256a67a2bec2baf3e75611a7ab61e99735260ba75615da4c49c73fa56b0c90a5d3f. Two production source files changed.
- 53 tests: unittest web_v1.test_mail_content web_v1.test_mail_approval_dispatch web_v1.test_invoice_identity. Local/staged passed; existing invalid-escape DeprecationWarnings only. Actual EML groups:2052;2053;2073/2074;2106/2107;2110/2111;2113/2114;2116/2117. Purchase and regular mocked replays each7 collected/5 skipped; second run12 skipped/zero crawls. Production-stage MIME parse+hash median6.213ms/p95 6.989ms excludes network/crawler/ERP.
- First deploy preflight falsely reported source drift because Windows PowerShell5.1 read a BOM-less script's Korean path incorrectly; byte-for-byte source comparison showed no actual drift. UTF-8 BOM fixed it. A subsequent preflight found active work and exited unchanged. Final14:06:43 deployment required ready/activeJobs0 under the existing pinned supervisor guard.
- Seeded7 content receipts from12 hashes/Message-IDs whose saved outcome was verified in the backup. No invoice/mailbox flags/ERP mutation by the seed; seed_result.json and verification.json record the evidence.
- Final14:08:29 native17672->600, native8081/public3010 HTTP200, ready/activeJobs0,184 invoice rows exactly equal backup.243 DESKTOP-55LQ6BN-TEST last_seen14:08:28 on41801952cde1bea7feb59d7eb4cac3c39b2e9e9c446ac8bc09129392fcd6e9ca. Automatic IMAP cycles14:06:49 and14:07:49 completed with0 unread/new messages, no new runtime errors. No natural post-release duplicate was available yet.
- Graphify AST update completed3747 nodes/11129 edges/116 communities. Evidence/raw EML/generated graphs are not staged. Existing invoice cleanup remains human-owned; no test SMTP/ERP/print work was triggered.

## 2026-11-13 offline EML comparison

- Evidence read from C:/Users/user/.codex/worktrees/ac12/회계업무 자동화_WEB_Version/output/mail_duplicate_audit_20261112/mail_db_audit.json, captured Nov12. Offline comparisons: pairs2073/2074,2106/2107,2110/2111 each raw_equal=false,decoded_body_equal=true,message_id_equal=false,subject_equal=true,date_equal=true. KT attachment lists have identical content hashes/sizes; Daou lists are empty.
- These results establish equal decoded content without claiming every other raw difference is only a header. No source/runtime/DB/mail flag or financial change, and no new IMAP fetch. Current working-root output lacks this historical artifact; the original worktree contains it.

## 2026-11-13 duplicate-mail benchmark

- Synthetic local Python3.11 hashlib SHA256 + SQLite primary-key lookup,100000 fixture fingerprints, WAL/synchronousFULL.110000bytes/300runs: median0.0973ms,p95 0.1163ms,max0.284ms.1MiB/150runs: median0.7371ms,p95 0.8693ms,max1.0475ms.110000byte hash+new-row durable commit/100runs: median2.9163ms,p95 3.4006ms,max10.2054ms.
- Excludes IMAP transfer,MIME parsing,web crawling,PDF parsing andERP. Previous evidence file was absent under the current working root, so the benchmark used synthetic bytes rather than claiming to rerun the original KT attachment. Fixture DB was closed/deleted; result.json retained under output/mail_duplicate_benchmark_20261113. No production access/change or source edit.

## 2026-11-12 unified-guard design review

- Re-read the four session documents and Graphify report. Recommendations are grounded in the preceding operating-source/IMAP/SQLite audit; no new mail/server query, source change, migration, restart or ERP/print/SMTP action occurred.
- Proposed reservation must account for the non-transactional external ERP save: after a lost response, absence of a success receipt cannot be treated as proof of no voucher. Preserve ERP_SAVE_CONFIRM_REQUIRED handling and require reconciliation before retry.
- No tests were run for the proposed design; prior31-test KT verification applies only to the earlier deployed scope. Four session documents record this boundary and the next exact starting point.

## 2026-11-12 16:15-16:19 duplicate delivery evidence

- Evidence output/mail_duplicate_audit_20261112: mail_db_audit.json, purchase_queue_audit.json, purchase_results_since_oct1.json, summary.json and operating source snapshots. IMAP readonly=True/BODY.PEEK and SQLite mode=ro; no collect/store/mark-seen/SMTP/ERP endpoint invoked.
- Daou2073/2074: same2026-11-11T10:05:02+09 Date andCSBill202640769381. Shared gw Received1794359112.65450.140063135667968.gw and forwarded spamgw1794359116.396152.140519184799488.spamgw. Separate spam.f0 transactions1794359113.613727.140301500847872/1794359113.610539.140301712275200, different Gmail SMTPIN_ADDED_BROKEN IDs. Collector saved10:15:31/10:17:43KST.
- KT2106/2107: identical109359bytes/SHA470932c339d8fc6f08c9e3c8d0ae9433f1ad98ab7b8c628baa85dd32c77cc838; shared gw1794463280.542690.140062637414144 and forwarded spamgw1794463285.376911.140519322605312, separate spam.f0 transactions andSMTPIN_ADDED_MISSING IDs; saved15:02:40/48.2110/2111 share SHA13654c92d9aef7e6d9bade8e680b2da8893f69799a3be38a2a8fd436b6516e4f and original hops, saved15:46:24/28.
- Reissued KT2113/2114,2116/2117 are also exact attachment pairs.2115/2118 is excludedW00127. Original attachments are encrypted, so text extraction returnedValueError; raw byte equality is established, and the preceding KT audit established decrypted tax identities. No encryption bypass attempted.
- Compuzone2052 approval2026111041000115g81davyo and2053 approval2026111041000115g81daw00 are distinct XMLs for292/293. Current184rows=47purchase/137regular;47purchase approvals allunique. Historical same-approval regular groups155/157,194/195,261/263,294/295 remain observations, not cleanup authorization.
- SinceOct1 purchase queue23entries:6distinct successful IDs277/278/279/280/292/293; no ID has two successful Agent results.292 naturally completed11:15:55 with server voucher PDF after earlier date fix. Earlier save ambiguity for other rows is not resolved by these results.
- Operating app matches local; mail_collector/worker/invoice_db/erp_queue have independent deployed differences. Collector checks Message-ID before targets, prunes72hours and unions unread/new/manual48hours; KT attachment save suffixes existing names. insert_crawler_invoice uses approval+BEGIN IMMEDIATE for bothtypes. insert_manual_invoice checks onlypdf_path; shared worker and Agent row/job checks lack cross-row taxidentity reservation.
- Exact forwarding configuration uninspected. No source/runtime changes; no graph update required. Audit artifacts stay outsideGit. Human cleanup unchanged.

## 2026-11-12 KT duplicate evidence and validation

- Evidence output/kt_duplicate_20261112; remote C:/ERP_DB/incoming_migration/kt_duplicate_20261112. Initial296–301 data and original tax/voucher PDFs saved before human cleanup. KT table extraction places hundreds of characters between 전자승인번호 and 과세YYYYMMDD-XXXXXXXX-XXXXXXXX; previous tax_approval_number returnedempty and auto keys contained onlyid/path.
- Same tax text/identity groups:296/297/302/303 approval2026110650000002E2382940 (일강1,1878800),298/299 approval2026110750000002E3519533 (P1,1058200),300/301 approval2026110750000002E3625722 (P4,2511300). Separate saved voucher numbers:296IP-P1-20261106-0021;297...0022;302...0023;303...0024;298P3-P1-20261107-0001;299...0002;300K7-K3-20261107-0002;301...0003. Current ERP cancellation state was not inspected.
- At16:01:38 later302/303 queue36e3edb3... was already claimed since15:59:25 and302 already had a voucher. No mid-save termination was attempted. At16:04:55 rows297/299/301/302/303 were absent due to external cleanup. User confirmed humans are handling existing records and requested only future prevention. No rows/vouchers were deleted or restored by this agent.
- New tests cover distant KT table values, supplier/label markers, invalid/trailing numbers, electronic-approval metadata, renamed copies,4 simultaneous collectors, completed/pending duplicate exclusion, distinct approvals with identical prices, and missing/conflicting/multiple-number holds.31 tests pass locally and on staged operating source. An initial test edit left the prior CSBill assertions under the last added method; corrected placement and reran all31.
- Real8-file rehearsal on a copy of the183-row snapshot with only the three current KT originals removed: insert flagsT,F,T,F,T,F,F,F;3unique/5rejected; original180rowsunchanged. Pending auto selection296/298/300; after marking those completed in the fixture, all5copiesblocked. No live collection/job/print/mail dispatched.
- Backup C:/ERP_DB/deploy_backups/kt_identity_20261112_160552 contains exact two source files, consistent learned_data.db and183-row snapshot. Deployed16:07:58 under pinned supervisor lock after activeJobs0; native15732→17672, unrelated bridge27636/finance14364/relay25000 not targeted.
- SHA invoice_identity f61cc9e66a8712e1ed7ccb5892d290092c3f41fe51a15577a68a6a32556faa97→562f3a3b7af157e92876fef0c10a6442e818c33d92bb3dc7049f6722b60da995; app08b9a9a23c55590e0c8cb8bacd07fd5f0ad5995b4ac9316d713a5f0dd65c7bc3→b2c1eda97d0c93896c3129ac17a076ec94a87e95fdc8e0afcbfde36c1b404ebd.
- Final16:09:17: native/publicapi/version200, operationready/activeJobs0; all183businessrowsbyte-equal to backup, manually deleted IDs remainabsent. Live read-only find_tax_duplicate resolves8 samples to296/298/300.243heartbeat16:09:17 exactf31ec8781e63e8b076154757d854c844df03042f574432e51df7deeca889f8b8 bundle. Graphify AST3368nodes/9763edges/109communities.

## 2026-11-12 SMTP live certificate probe

- At11:24:38 on105 Python3.11.5, regular_auto_result SMTP is211.233.214.90:25, authentication not configured, display name회계처리프로그램. Operating notifications.py65 andregular_due_monitor.py1005 both call smtp.starttls() with no context.
- Exact existing-client flow: EHLO250, STARTTLSadvertised, STARTTLS220, TLSv1.3, SSLContext verify_mode0/check_hostnamefalse, postTLS EHLO250. No login/MAIL FROM/RCPT TO/DATA sent.
- Presented certificate subjectCN=gw.dae-seung.co.kr, issuerSectigo RSA Domain Validation Secure Server CA, valid2024-08-29T00:00:00Z through2025-08-20T23:59:59Z; SHA2560a0fb10384222e00fd1f97811122d15edc51bfe9f217f9118c5fcf20e7354755.
- ssl.create_default_context against the configured IP rejects with SSLCertVerificationError/code64 IP address mismatch. Same endpoint with TLS SNI/namegw.dae-seung.co.kr rejects with code10 certificate has expired. Thus the SSL VPN report's certificate problem is reproduced, while accounting's current client does not enforce it.
- No SMTP/other configuration or runtime changes. Evidence output/smtp_certificate_20261112/105_probe.json; initial cryptography naive-date deprecation warning concerns the diagnostic formatting only, not connection status.

## 2026-11-12 purchase292 date and save rejection evidence

- Evidence folder output/erp292_rdviewer_20261112; remote C:/ERP_DB/incoming_migration/erp292_rdviewer_20261112. Three243 captures030a9d2d...(08:51:38),49bd20ee...(08:57:58),591772ba...(09:33:33) all show2026-01-11 and “저장 후 출력해 주십시오.” Screenshot establishes the current form was not confirmed saved; it does not reveal the earlier dismissed save alert or independently prove a closed-period rejection.
- Original292 PDF and XML: 작성일자2026/11/10, order29023727, approval2026111041000115g81davyo, supply169545/tax16955/total186500. purchase_analysis._extract_date's optional separators plus first one-digit month alternative reproduce20261110→2026-01-11.293 same-layout source dates2026/11/10; analysis_ai_used=true vs292=false.
- Backup C:/ERP_DB/deploy_backups/erp292_date_20261112_105729 includes both exact source files, consistent learned_data.db and180 invoice rows. Local original-source copies retained. purchase_analysis has unrelated deployed manual-account/item-normalization drift; only the date function/import were changed on that baseline.
- Tests:65 local and65 staged-server cases pass; new10 tests include all365 days of2026, invalid/leap dates, actual292 layout, approval-ID bounds, legal-date exclusion, save error before Enter/Print, same-process visible alerts, unchanged success path, and no printer/retry after rejection. Initial mocked success fixture lacked two timing constants; fixed fixture and reran the full65. Existing unrelated legacy invalid-escape DeprecationWarning remains.
- Deployment first aborted with Business work active before any mutation. Successful10:59:03 source-only release under pinned supervisor lock: native38608→15732; bridge27636, finance14364, relay25000 not targeted. purchase_analysis SHA276c3ef48a464db474734a041869a63262e8154088362c64fa478c1a8ccf982a→5af78bf341570e5d3c377d5b01b5994827a9a7d8eaabbfc470b67dd3bf9b57fd. Manager SHA5853f92167ca955646d16e6bf1e1efd0eee2ca71c972b9724cf7e9499a519566→3c9ba02a0361eed467d1ddd168a043a62fd3c8acab06cff2e9e9d6081b63e23f.
- At10:59:44, after user no-voucher confirmation, an immediate transaction compared292 against backup then changed only root/data/data.data invoice_date to2026-11-10, status대기중,processorempty,processed_atnull,last_errorempty. Prior erp_job_id retained for audit; invoice_logs records original-date evidence and explicit user confirmation. Other179 rows identical before/after. No new ERP/print/mail request.
- Final11:01:17: native/public api/version200 in23/20ms, activeJobs0, native15732.243 heartbeat11:01:14 exact expected bundle6beffe2bd982ce3d40168f13bf577985bed6a79c8c02fdc7f80ece29595087cb; direct SFTP manager hash matches patch. Actual operating build_purchase_erp_payload for292 returns three rows and invoice_date2026-11-10. Await real save/output result.
- Read-only XML/date audit also identified completed262: metadata2026-01-01 versus XML2026-10-12, no stored voucher PDF; actual ERP date unverified and no262 mutation made. Graphify AST refreshed3353nodes/9575edges/105communities.

## 2026-11-12 10:27-10:33 portal maintenance notice

- User text: 전표자동화(전산) 업데이트·점검 중; 잠시 후 다시 시도해 주세요. 다른 시스템은 계속 이용할 수 있습니다. At10:27:27 native38608/created00:39:02.7108000Z and command hash405cac... unchanged; operation-state ready=true,activeJobs0,total49/terminal49; public3010 api/version200/15ms/version1.0.254.
- Current native stdout20261112T0039026955971Z contains81 GET /api/setup/status?user_id=tuy1120 requests, all200 at10:31:33. No403/5xx entries were returned by the same monitor. This is natural portal traffic, not a synthetic signed user.
-10:29:54 unauthenticated GET https://portal.dae-seung.co.kr/accounting-automation/ returned401 JSON APPLICATION_SESSION_REQUIRED, no-store, ARR/3.0. At10:32 root and three referenced JS assets returned200. Public application shell references POST /api/apps/{applicationId}/launch; neither this public source nor105 feature sources expose the exact per-app maintenance cause. No authenticated launch request was synthesized.
- Browser diagnostics could not inspect the rendered notice: chrome-devtools connection timed out; Chrome extension inventory works but navigation/snapshot/evaluate/close methods fail with undefined timeoutMs; native Computer Use pipe is unavailable. The failed creation left an agent-owned about:blank tab929745104, with close also failing; rely on automatic ephemeral cleanup rather than claim it closed. Existing user tabs were not navigated or modified.
- All evidence is under output/portal_maintenance_20261112: initial_probe.json, song_requests.json, portal_response.json/html and observed public assets.35 operator state/launch reason and actual Song UI acceptance remain pending. No business action, credentials change, service restart or source edit occurred.

## 2026-11-12 09:35-09:40 Song permission rejection

- Current native logs show three GET /api/setup/status?user_id=tuy1120 requests rejected403, while other users' setup calls returned200. User/account exists with is_initial0; new owned Agent is fresh/ready. The request carried no agent_id override. Evidence output/song_access_20261112/{initial_probe,current_requests,setup_requests}.json.
- Direct read-only resolver diagnostic (no signed token/HTTP identity) reproduced Rejected403 at native-host.py line195: require(text(candidate["agent_id"],160)). text rejects ASCII space, so the valid stored 송명학-전산 송명학 cannot enter the portal path. The previous setup_status-only check never exercised this resolver.
- New16-case regression executes the actual native resolver and actual _owned_agent function against isolated SQLite. Baseline has8 errors on valid names with spaces; patched16/16 pass. Existing installer/native-guard8/8 also pass locally and on105 staging. Covers controls/length, token/login spaces still rejected, owner selection, ambiguity/offline/pinning/expiry, exact query/body matching and no DB writes.
- Backup C:/ERP_DB/deploy_backups/song_access_20261112_093834 contains original native source, supervisor/runtime record and consistent180-row DB. Source SHA3d5e422067855e5dfa6f7f89802e8be89a0565d50030a7ab6a33b8e4e896081b ->7f845d8a4e4ac0c801c1435f0c7a5a8fdf0efbc32e64c9305c90875f8e033f77. Deployment09:38:59 checked activeJobs0 twice and exact pinned20436; registered supervisor restarted native38608. Other bridge27636/finance14364/relay25000 listeners unchanged.
- At09:39:23 real resolver returns tuy1120/current Song identity/IP; Song heartbeat09:39:22 ready=true/missing_items=[],243 heartbeat09:39:20 ready=true. Public installer ranges206; unknown company/unsigned browser/anonymous DB403. All owners unchanged; all180 invoice rows retain3ce7e0a132cf6d401de8dad31fd454bc17da7d5509f2ffc3dcdfe0b0b322eea4. No manual ERP/print/mail dispatch.
- Graphify refreshed2791 nodes /7814 edges /99 communities after the resolver tests and patch.
- Staging C:/ERP_DB/incoming_migration/song_access_20261112; local evidence output/song_access_20261112 including baseline/after test reports, patch/backup/deployment/final verification manifests. New native stdout20261112T0039026955971Z. No Song portal request yet at09:40:10; user was asked to refresh. Actual screen confirmation is pending.

## 2026-11-12 Song live recovery after v2 files

- Received AccountingWeb_SongRepair_20261112_090145_b753ad8b.json (221 bytes) and .log (243 bytes): repair_version 2, correct 송명학 / 전산 송명학, status started, no steps/completed_at/error. Copies and hashes: output/song_repair_followup_20261112/inputs and received_file_manifest.json. User clarified the closed icon was the tray Agent, not evidence about the EXE's exit path.
- At 09:12 the old 송명학-송명학 profile remained owned by tuy1120 and stale since November 2; new 송명학-전산 송명학 was unowned, bundle 07070853..., Python 3.11.9, all packages/TLS/printers/display/output/template checks good, three ERP updaters missing. Install jobs began at 08:49:50, before v2 execution, and repeatedly failed 403. The new Agent resumed by 09:14.
- Both operating AccessPolicy implementations used ASCII-only placeholders. Python baseline tests reproduced all three company failures; its narrow patch alone gave native8081 206 but public3010 still 403 from the bridge. Bridge baseline reproduced the same failure. Eight Python guard tests and eight Node policy tests passed locally and on server staging after the paired patches, including other-name/method/path rejection and retained browser authentication.
- Backup C:/ERP_DB/deploy_backups/song_recovery_20261112_091935 contains consistent 180-row SQLite, original host/supervisor/runtime, original bridge and its task XML. Host SHA 83ad043c... -> 3d5e422067855e5dfa6f7f89802e8be89a0565d50030a7ab6a33b8e4e896081b; pinned native 8656 -> 20436 at 09:20. Bridge SHA 6718c0d7... -> 4970aaef1a6ddccc87eed42c4d419b5581c1f5a18b221ecb1a0acc75bd3e3228; exact bridge 17760 -> 27636 at 09:24. Both changes required activeJobs=0 and verified process/source identity; no changes to 35, keys, signed identity contract, original app/Agent bundle or other listeners.
- 09:20:53 audited administrative owner repair changed only the exact new profile's empty user_id to tuy1120. Preconditions included the supplied Windows identity, existing 송명학 매니저 account, prior owned profile and fresh heartbeat. Old profile/history and all heartbeat fields were retained. Audit saved in the backup and local binding_audit.json.
- 09:25-09:27: all three public Range bytes=0-0 requests return 206; unknown Unicode company, unsigned browser download and anonymous DB remain 403. Native20436, bridge27636, finance14364 and relay25000 healthy; 243 fresh/ready with unchanged 07070853... bundle. All 180 invoice rows retain SHA 3ce7e0a132cf6d401de8dad31fd454bc17da7d5509f2ffc3dcdfe0b0b322eea4. Song job 03160d75-e16e-4b79-bbf4-8f2178a37117 started naturally at 09:24:49; observed actual 대승 and 대승정밀 GET 200, completion pending. No manual financial/print/mail action.
- Final 09:30:17 validation: job 03160d75-e16e-4b79-bbf4-8f2178a37117 is done, updated09:28:39/result completed09:28:40, all three company results ok with updater files present. Song heartbeat09:30:15, owner tuy1120, ready=true, missing_items=[]; 243 heartbeat09:30:16 and ready=true. All public Range responses206 and negative checks403, exact expected listeners, unchanged180-row invoice hash. Portal refresh/entry confirmation was requested; no response yet.
- Graphify updated 2566 nodes / 7148 edges / 99 communities. Evidence is output/song_repair_followup_20261112; full public update-note text was excluded from verification artifacts. Next check is actual Song portal view; do not repeat installation or dispatch a financial job as an access test.

## 2026-11-12 08:57 Song EXE no-JSON root cause and verification

- v1 artifact d43003eb50d715cbb9379b5b9f1ea5b65522206ffda6f017ff4f3d4fcc868a6c contains param([switch]$LibraryOnly), dot-sources common -LibraryOnly, then returns if($LibraryOnly). Read-only reproduction: caller false -> true after dot-source. Thus the actual entry exits before Assert-SongIdentity/try/finally/report creation. Earlier11 helper tests passed because they explicitly used library mode.
- Preserved baseline sources/EXE under output/song_repair_v2_20261112/before. Fixed with independent songLibraryOnly entry flag and explicit ResultPath. Launcher reserves a unique JSON/log before child startup, records incomplete/early exit, preserves completed child status, and records output-path fallback failures.
- Launcher sets UTF-8 before parsing the child, disables progress serialization and requests plain text so Korean startup errors stay readable. Normal completion opens Explorer selecting the JSON; automated tests use --no-pause and isolated output directories.
-7 compiled-launcher cases passed on Windows PowerShell5.1: real script target rejection with Korean/apostrophe paths and zero repair steps, early zero exit, nonzero17, syntax failure, missing dependency, completed harmless report preservation, and blocked preferred directory fallback.11 existing helper/resource tests also passed explicitly under PowerShell5.1. No repair, Agent start, registry or trust change ran on the developer PC.
- Final Desktop v2 EXE SHA25658c6b9ce38cd6fc6fc7992650535119c02496212204f3c4b3a1ef459f1a8c7a2,39424bytes. Evidence: output/song_repair_v2_20261112/{launcher_tests,verification}.json; test-case directory is recorded in launcher_tests.json. User execution is pending; no newer Song heartbeat was assumed or fabricated.
- Graphify updated2428nodes/6742edges/96communities. No operating105 source/runtime/database changes were made for this client-package correction.

## 2026-11-12 approval login, print overflow and Song installation

-08:07 server-owned browser login returned200 for admpdm but ended at https://gw.dae-seung.co.kr/passwordChange; visible mandatory-change notice explicitly warns of messenger/mobile/external-mail logout. Historical #293 searchNov10 14:37:17-14:37:42 and #29214:34:56-14:35:33 stopped waiting20s for nav#menu-container, before searching. User subsequently confirmed same-password change; both original searches completed.
- Correct document numbers are 가DJ2611-0000002 (184563/#293,order29023421,total195950) and 가DJ2611-0000003 (184597/#292,order29023727,total186500), Song/P3, approvedNov9. Initial audit typo 가지... failed validation and was corrected against the supplied images and original print text before association.
- Original PDF clipped the right approval stamp and final table columns. Print DOM contains1100px fixed tables, overflow1124px at the718px printable viewport. New scale716/1124=0.6370106762 fits both final pages. Poppler-rendered actual final PDFs show complete 노양래 approval/date and every rightmost column.
- Backup C:/ERP_DB/deploy_backups/approval_width_20261112_082108 contains both operating sources and consistent180-row SQLite; before_apply.db is the immediate pre-deploy snapshot. Operating/local normalized source hashes matched before patch. Applied only manager legacy helper5853f92167ca955646d16e6bf1e1efd0eee2ca71c972b9724cf7e9499a519566 and approval_browserb2e92a2f72939579adb684e318887c287767a5d3ad4555ce91652c9868b2b0a6.
-29 local tests (5 width +24 existing amount/atomic/auth cases) and5 width cases on server stage passed. Service installation-check activeJobs0 before pinned8492 restart; supervisor launched8656 at08:24:24, healthy08:24:28. Its first existing background job resumed naturally; no business dispatch was invoked for deployment.
- Existing service retrieved/attached both PDFs after deployment. Final hashes: #293849efb9898dd3fa19e79bff4f2125b3c82758b51a3193bde1ae7510c031b53d3; #2925cbacc3f12197f6077413a02d0420f02eda6664ae6337080b90629b661c67d81. Both1page, correct document/total/drafter/full approver; waiting/ERP-job fields unchanged.08:26:26 all180rows remain, only292/293json_data changed and only approval_* fields; other178 rows unchanged. Public3010=200,8656 stable;24308:26:24 fresh/ok on0707085301649109e8d7299d2c758500407ef55e3af8bffbdbe3462a5a815b47.
- Song JSON20261111_163838: computer송명학,user전산 송명학,IP172.17.30.15; root C:/Users/전산 송명학/Desktop/개발파일/회계업무 자동화_WEB_Version. Version1.0.254, Agent/requirements/config copied; no launcher/protocol/startup/process. Python3113.11.9 has all10 checked module files (not actual import proof); Python315 lacks them. Two extracted installer folders exist; HTTPS TCP works but .NET returnsTrustFailure. This does not expose the original hidden installer exit reason.
- Recovery EXE SHA256d43003eb50d715cbb9379b5b9f1ea5b65522206ffda6f017ff4f3d4fcc868a6c,32768bytes;11 checks passed (target guard, path/quoting, pinned/tampered cert, failed-child handling, launcher semantics and resources). Exact public certificate SHA2978977502684f6822d9d046f194f7f9e978357457d3a87385d33cc66e1fb8fd; real verified HTTPS returned200. No repair/Agent/registry/trust mutation was executed on the development PC.
- Evidence output/approval_song_20261112/{login_probe,backup,deployment,refetch_validation,restoration,final_verification}.json and final_292/final_293 PDFs/PNGs; package output/song_repair_20261112. Desktop recovery result must come from Song's PC.08:26 old Song heartbeat stillNov2; new identity/ownership/readiness unverified.
- Graphify refreshed2399nodes/6666edges/94communities. Generic password-expiry messaging and #292's suspicious invoice_date remain explicit follow-ups; financial date and original first-page-only behavior were not changed.

## 2026-11-11 16:10-16:14 Song identity evidence

- Native8492/runtime record creation2026-11-11T02:35:52.3163040Z unchanged; native8081/public3010 api/version200,1.0.254/bundle8fd494134d5378ff659a09a7a6f74c6cb9817b88ceb32e2b87be6d93969fdd91. Recent setup requests user_id=tuy1120 return200 with no matching Agent heartbeat; no current stderr ERROR/traceback.
- users tuy1120=송명학 매니저/is_initial0. agent_profiles 송명학-송명학 remains owned by tuy1120/IP172.17.30.15/last_seen2026-11-02T10:25:04. Saved capabilities ok/ready=true are stale, bundle74e871be9c43e3c27bcdcf757fbe45fb1873091f6a446bd80f08200d1dc6e1c0. Certificate setup reports correct105:3010, trusted_current_user=true. Other current Kim/Hyeon/243 profiles have fresh heartbeats.
- Read-only execution of actual _owned_agent returns None for tuy1120, current profiles for Kim/Hyeon. NativeIdentityResolver lines186-198 invokes this selector and returns empty agent_id/client_ip; app._identity_setup line1446 emits the screenshot message. RECENT_HEARTBEAT_SECONDS=20. browser_sessions is empty because native portal identity uses its own resolver.
- Five ports22/3389/445/5985/8765 each timed out from both105 anddevelopment PC. This establishes no usable management channel through those ports, not that the PC is powered off.
-23 local browser-session cases pass. Five native-source isolated SQLite fixture cases pass including existing-session late binding after heartbeat, pinning and ownership/ambiguity rejection. First fixture cleanup failed because SQLite context manager did not close writer handles; rerun used contextlib.closing and completed. No operating DB/session writes were used.
- Evidence local output/song_binding_20261111/diagnosis.json and remote C:/ERP_DB/incoming_migration/song_binding_20261111/diagnosis.json. At16:14 last Song heartbeat was stillNov2;243 seen16:14:01.
- Follow-up16:22-16:25: user's screenshot shows Accounting WEB setup has started. Native stdout lines53199/53888 record172.17.30.15 GET/api/setup/user-pc-payload.zip200; no Agent heartbeat or other Song requests after that. At16:25:08 Song remainsNov2,243 fresh16:25:08. Screenshot does not establish an install error or successful completion.
- AccountingWebRequiredSetup.cs calls Process.Start(hidden PowerShell), then immediately MessageBox(started) and return0; no WaitForExit/exit-code/result capture. Installation errors can therefore remain invisible. Existing read-only diagnostic self-test passed; executable SHA2568B55AC90226028373F68F32543FEF6DB12DEE4084E039698DB93DD5F096A0F4B copied to user Desktop 송명학PC_회계연결진단.exe with instructions. No diagnostic scan/installer was executed on the development PC, only the self-test. Await Song-generated JSON; access restoration and underlying local failure remain unverified.

## 2026-11-11 Daou duplicate evidence and validation

- Saved ERP voucher PDFs identify294 as P1-P1-20261111-0003 and295 as P1-P1-20261111-0004, both dated2026-11-11. These identify the specific duplicate for cleanup confirmation; no ERP deletion/reversal was performed by the agent.
- Native29380 logs show two unread/new mail items:10:13:40 and10:15:32 both crawl https://www.csbill.co.kr/noRegIssueView.do?mode=view&mana_Bill_Numb=202640769381. Registered294 at10:15:24 and295 at10:17:13, before the10:27listener failure and11:07recovery. Thus the duplicate rows already existed when the restored scheduler processed them.
- PDFs differ in bytes (1b11917c... vs a7e1cb55...) but extracted document text is identical, including approval2026111141000018da100001, issue2026-11-11, supplier220-81-02810,buyer125-81-05619,supply3320000,tax332000,total3652000. CSBill result omitted approval identity; DB dedupe compared only pdf_path and auto keys contained only row/path. Both rows entered batch6dd80df0... and separate ERP PDFs.
- New module parses labelled/structured approval values, validates date/length and preserves letters; PDF content cache avoids re-reading stable originals. Inserts use an explicit immediate transaction and close connections; row+registration log are atomic. Auto keys use the original PDF identity and CSBill without a unique identity is skipped with a reason.
-12 focused regressions plus25 invoice-date/log-viewer regressions pass locally and on the server's actual staged baseline. Covers concurrent4collectors, renamed retries, legacy completed preservation, rollback after logging failure, same-price/different approval, alphanumeric/Unicode/hyphens, conflicting metadata, transient reads and waiting/done/queued selection. Initial test cleanup exposed old init_db connection lifetime; fixture initialization now closes its connection explicitly, without expanding this release's production scope.
- Stage preparation initially ran git apply from an ignored subdirectory and skipped changes. Server regression failures caught that before deployment. Reapplied with explicit --directory, verified function-level AST differences (only insert_crawler_invoice and two auto-selection functions) and reran all37 successfully.
- Real rehearsal uses a copy of110633backup and original tax PDFs: insert_results[true,false], one new row, selected294/skipped295duplicate, other178rowsunchanged,10.953seconds cold. Full read-only180-row scan identified99documents in12.781seconds; all CSBill identities were readable. Other same-approval pairs:155/157=2026070641000008F6Z09IP9;194/195=2026081041000008F6Z09KF6. Both pairs show completed database statuses, but ERP correction history was not inspected.
- Backup113511 initial180-rowSHA12a5b476ad8f1d48a29b512471021f8d55fd1b6c62bee66ca0a67bf9f758dd77. Deployment11:35:49 after installation-check activeJobs0; only verified26248 stopped, registered task launched8492. After11:36:24 all180rowsmatch, native8081/public3010=200, installation-checkready/active0; bridge17760,finance14364,relay25000 unchanged.
- Operating SHA: app08b9a9a23c55590e0c8cb8bacd07fd5f0ad5995b4ac9316d713a5f0dd65c7bc3; invoice_db5ae88c80b83f14ac0448bd4b7a3b8dc75a9d113eb3bce090998e765a20d4615a; identityf61cc9e66a8712e1ed7ccb5892d290092c3f41fe51a15577a68a6a32556faa97. Follow-up11:37:39 agent243 exact8fd49413... bundle,ok/readytrue; new stderr0ERROR. No live financial action was invoked for testing.
- User screenshot confirms the regular screen loads; both294/295still existed at the backup/check. User clarification on ERP-vs-web deletion remains pending. Audit artifacts output/duplicate_dau_20261111 and same server incoming_migration directory. Graphify2339nodes/6596edges/78communities.

## 2026-11-11 accept failure plus supervision deadlock

- 10:55KST: native127.0.0.1:8081 refused connections; public3010 returned502 `Accounting bridge request rejected`. Bridge17760(3010/3011), finance14364(3012), relay25000(19443) were alive. Native29380 retained background threads but had no listener.
- Native stderr `20261111T0112106038758Z.stderr.log`:29380 created01:12:10.615Z by supervisor36728; startup completed~10:13:36KST. Supervisor log `supervision-20261111T0112077914772Z-36728.log` rejected at01:13:12.7235789Z because old startup deadline60s expired before the~86s launch. Record still pointed11368; retries rejected `ORPHAN_RUNTIME_IDENTITY_DIFFERS`.
- At10:27:17, Proactor accept failed with WinError64 at asyncio/proactor_events.py843 and windows_events.py finish_accept; listener disappeared. Installed Uvicorn0.46.0 selects ProactorEventLoop itself despite native host's earlier WindowsSelectorEventLoopPolicy. Stale record then prevented safe automatic termination/restart.
- Backup110633:180 invoices/176completed+4pending, fingerprint92ed0bd5951a756c618537fe00ae79a9a054abe52e980a851b08331b37278014. Native-beforefa674125..., supervisor-before821badb2.... Mutations ran under Global\\DSIGAccountingNativeRuntimeSupervisor; exact29380 provenance and command hash were checked and saved before repinning/recovery. First attempt failed reading a shared log before any mutation; retried with FileShare.ReadWrite.
- Final hostSHA83ad043c933fc8e20e4d1134229c2d32a30490c5fd9fe349e2d7722d3b59ed59; supervisorSHAb076f91bedab9137de9fdad6f7474bf11a1f07a67e0e4c6aeea9275b5cef78ce. Registered restart11:07:24; child26248 pinned02:07:27.199829Z, listener adopted02:07:31.0185356Z; no other listener owner changed.
- Six mocked supervisor cases passed on Windows locally/server: early pin, stale record, reused PID, missing owned listener, foreign listener, exact pinned termination. Actual patched-host loop evaluated to WindowsSelector; isolated ephemeral TLS server survived12 interrupted handshakes with12 subsequent certificate-validated200 responses. Fixture cleanup reached its deliberate1s grace bound (0running tasks), then stopped; this is not an operating-server error.
- 11:08 installation-check ready=true/activeJobs=0 and invoice fingerprint unchanged. At11:12:56, six certificate-validated native/public requests returned200 in15-31ms;243 last_seen11:12:54,ok/readytrue,unchanged4fbe1ad3... bundle. New operatingstderr contains0ERROR/accept failures.
- Final fingerprint14d966e33cf21775509ab133a988f603e675d409885083891da3538c97c3befa differs only for naturally processed294/295: scheduler queued6dd80df0...11:08:40, ERP completed11:11:36-37, output4c316fd7...spooler verified4files11:11:45-46 and existing result mail11:11:46. No manual dispatch was invoked. All other178 rows match backup.
- Browser: legacy Sky native pipe still unavailable; cua_repl now lists Chrome/accounting tab, but getTab/domSnapshot/screenshot fail `Cannot read properties of undefined (reading 'timeoutMs')` before interaction. No token extraction or alternate browser-debugging transport used. User refresh verification remains pending.
- Evidence under output/runtime_recovery_20261111 and matching server incoming_migration folder; backup path in SESSION. Graphify AST update2304nodes/6481edges/78communities.

## 2026-11-10 portal entry regression

- User screenshot shows the portal loader failure, not the app's own bootstrap-guard message. Native stdout contains / and new assets200 but no browser setup/invoice API calls after initial rollout. No app exception in backend logs. Public unauthenticated portal entry returns401 and cannot expose the authenticated adapter response.
- Historical DEBUG October27 14:51 records portal-served app.js503 while105 served200; restoring original raw app SHA1e19c81a... recovered the live portal then. Current changed app source was restored exactly at09:59:32; current35 source/exception has not been read, so do not label this a proven identical error.
-10:03:17 frontend-only correction: index SHA5419e8b21bb999d74a4885138812723ebf26351bbdb3ac1878124d081f432c94; new viewer-navigation.js SHAe46128cab2355ce32e308972c8a0757f72bd5c034120f167286c8ea2a9f632e2. Original app.js and cache version retained. Native15740 unchanged, expected Agent bundle4fbe1ad3... unchanged,175 business rows unchanged.
-9 Playwright viewer scenarios pass again using the original app plus extension;20 Node tests pass including2 new source-contract/load-order checks. This does not simulate the actual35 adapter. Graphify refreshed2274nodes/6408edges/78communities.
- @oai/sky list_apps fails "Computer Use native pipe is unavailable ... os error2" before any input, also after node_repl reset/reinitialize. No browser tokens or Chrome debugging endpoints accessed. User refresh question pending.
- Evidence under output/log_tab_20261110/portal_fix plus remote portal_restore.json,portal-fix-deployment.json,portal-fix-verification.json. As of10:04,no post-fix viewer-navigation request had reached105; actual portal recovery remains unconfirmed.

## 2026-11-10 viewer integration evidence

- Local/server-stage unittest web_v1.test_log_viewer:13 pass. Covers six users, owner-only DB, expired/revoked sessions, native server-side identity, spoofed query/IP/headers, malformed native state, bounded/parameterized queries, source projection, orphan/malformed invoice JSON, read-only DB and no business-row changes.
- Existing node session/HTTP frontend regressions:18 pass. New isolated Playwright test_viewer_tabs_browser:9 pass (member/owner navigation, no extra window, search/filter/paging/refresh, prefixed old-link redirect, anonymous deep link, safe502 recovery,401 clearing,420px overflow). Screenshots output/log_tab_20261110/screenshots inspected. No real portal credentials or session tokens were extracted.
- Production native-host.py lines312-322 inserts verified accounting_identity into ASGI state and discards browser tokens. Initial new guard would have tried resolving its marker as a browser token; caught before deployment and corrected to consume trusted state first. Native wrapper and bindings were not changed.
- Read-only snapshot queries:36,806 logs total,7,854 purchase,24,594 regular; remaining records have older/unknown/orphan invoice types. Current business DB175 invoices all completed. Backup/source manifest and release hashes in output/log_tab_20261110.
- Host's existing installation-check operations endpoint reported7195 terminal jobs,0 active before restart. A dedicated service check used only purpose=installation-check; no user identity/session was minted. After native34356 ->15740,ready=true,0 active; old in-memory job history follows existing restart behavior, while stored invoice logs persist.
- Release ZIP SHA2563f084dcfa01e4305cd3161a20765115fafed9d0a2136d3167adc86fbb3a44c7a, seven applied files all hash-matched. Native/public api/version200; anonymous log/DB403. Other listeners3010/3011/3012/19443 retain their owners. Invoice SHA256 unchanged and log count36,806 after deployment.
- Graphify AST refresh completed:2271 nodes/6406 edges/76 communities. Existing invalid Python escape warning in app.py appears during AST tests; no new failure. Generated graph files are local, not part of the focused release commit.
- At09:44:14,243 was connected/ok on previous5aaeae4d... bundle. Normal auto-update completed by09:45:40:exact expected4fbe1ad3... bundle,ok=true,no failed checks. Authenticated operating portal UI is not directly observed because no browser connector is available.

## 2026-11-05 maintenance narration regression and rollout

- Backup C:/ERP_DB/deploy_backups/maintenance_summary_20261105_085950:52files, consistent174invoices; baseline sourcebe2fb044... and invoice SHA256dd6e6094efd07bad9cd5b80cbf21453dbc1b30dcbf09b846c7379b384bbde336.
- output/maintenance_summary_review_20261105/verify_change.py AST-loads unmodified old/new builders without application startup or dispatch.90fixtures cover both suppliers,8sites,months1/9/10/11/12, total/item supply fallbacks, period preference, VAT prefix and unrelated vendor/service cases. Full payload equality permits only intended narration replacement; supplier suffix/account/amounts are explicitly checked. Operating snapshot129regular records:48changed/81identical/0errors; recent281..288 all match requested format.
-3805queue files scanned; no recent pending/claimed/running/retry jobs. No active invoice statuses before activation. Only erp_runner.py differs among backed-up files. Deployed09:02:26 newSHA256a3b33a1447ca72591d8a789f6c402428f9abe5970f94a17337654cc261095389. Pinned supervisor restart1884->34356; bridge17760 ports3010/3011,finance14364 port3012,relay10140 port19443 unchanged.
-09:03:03 verification:174invoice rows unchanged; certified native8081/public3010 return their expected anonymous403.243 heartbeat09:03:01 still oldbundle6155cfc...; only missing check is bundle update. Expected5aaeae4d597912f3961f5be7d2edcc8b202098ed73626ecebcfd4c6610a8fe15. At09:03:37,243 reports exact expected bundle, readytrue, missing_items=[] and heartbeat09:03:36. All174invoice rows still match backup. Final production_verification.json saved locally; rollout complete without live financial replay.

## 2026-11-04 noon recovery implementation evidence

- Old source805c6d79... regex allowed zero separators and partial components: 2026-11-04=>2026-01-01,2026-12-04=>2026-01-02. Operating-data rehearsal explicitly returned before_start_date with old sender, even without DB locking. Fixed parser returns requested dates and invalid-date tests reject truncation. This explains absence beginningNovember1; previous DB errors were real but not a complete explanation.
-31 new tests include all12months, November/December transitions, compact/Korean/timestamp/filename dates, invalid dates, real SQLite writer reservation/exclusive lock+recovery, malformed rows/ledger, read-only history, concurrent callers/native file contention, legacy daily keys, explicit force, failed-vendor retry/cancellation after receipt, independent success checkpoints and SMTP primary/CC/QUIT behavior. Six existing sender guards also pass;37 on local and isolated105stage. Expected fault logs are injected tests, not live failures.
- Staged129regular invoices yield identical report to original algorithm with its parser fixed: missing0/warning0/pending10/ok0. One simulated internal send then already_sent; no real SMTP or live state writes during rehearsal. Snapshot0.031s, fixed report6.750s, original matching+fixed parser11.563s.
- Backup/deploy C:/ERP_DB/deploy_backups/regular_due_recovery_20261104_130950.45-file ZIP, SQLite, .env and ledger retained. Queue scan exceeded firstSSH40second response timeout; read-back confirmed deployment completed13:22:35, no duplicate mutation was issued. New sourceSHA2567cabfddef96c7310b1ca2373177337815f21d2df52192088510c2a0d7f8361f2. Restart25784->1884 at13:23:29;3010/3011owner17760,3012owner14364,19443owner10140 unchanged.
- Actual regular-due-monitor acquired lock13:23:32 and logged SMTP accepted13:23:40, messageID<179376621958.1884.1371175448791269902@WIN-L1NNJRVR4BA>, to ds1501@dae-seung.co.kr, elapsed7.234s. Ledger gained one2026-11-04 internal entry; all old internal entries preserved, supplier ledger unchanged.174-row fingerprinta9e55165f009c8de37b09c55b83bdbaa5fad8a5dae87c261340fbadcb8102ece unchanged. Certificate-validated anonymous3010/8081 HTTPS checks return expected403. Local artifacts output/regular_due_recovery_20261104/.
- Follow-up13:26:11 still has exactly one SMTP acceptance and one internal-send log with no due errors. State last-written13:25:53 proves subsequent checkpoints; py-spy13:26:31 shows thread27464 regular-due-monitor sleeping at_loop1318. No repeated send or manual production dispatch was used for verification.

## 2026-11-02 WEHAGO runtime evidence

- Original four message IDs202610311156493078/1156513243/1157542876/1159027542@mail.bill36524.com each had7failures, last07:19-07:21. Nov2message202611021041178093 initially1failure10:42. Expected IDs TX2026103310980,TX2026103310992,TX2026103311007,TX2026103311024,TX2026113444485. Baseline168rows123regular45purchase/max283; no Dongyang October rows.
- Official print installer36771232bytes SHA25640e73c8ef44697a647c798bb6709175e93b5ae320be0d18a6f1082902b7241cd; Agent7532376bytes SHA256f269201e0fa2bd2fa87366cacd46328cfe5c022f9d8dcb14a5f4fa6e89e92931. Both valid DOUZONE signatures, /S exit0. Server curl TLS1.2 maximum succeeded with normal validation. Agent4688/session9, localhost8233 HTTP.sys listener. Current hosigi profile is C:/Users/Administrator.
- First print-only replay failed local Agent; after Agent installation native preview worked. Connected RDP11:04:45 did not solve saving. py-spy dump of26376 at11:15 proved worker blocked at portal_wehago._click_save_as_save_button_win32 SendMessage(BM_CLICK). Diagnostic py-spy is isolated under recovery-root/diagnostic_tools, no global package change.
-2second SendMessageTimeout deployed11:19, new19688. Replay11:22 advanced past button and failed only file discovery. Native PDFs actually appeared as Documents/TX2A_30.pdf11:23:21 and TX2A_92.pdf11:24:14, each230960bytes. Producer Developer Express15.1.7, exact managementTX2026103310980, approval20261031-41000096-58395093, buyer4038523311, supplier4028123213,Oct31,total275000. PDF rendered and visually checked; vendor log confirms native PrintDialog.
- Final default-name recovery17tests pass locally/server, including wrong/extended ID, stale/unstable, existing target, ambiguous ID and non-native rejection. Real fixture recovered in isolated stage with original preserved. Final handler SHA256a3b9aa254f3d782cd862a2503c61db7634a426d33cb974b64870e3ec3eb61432. Backup/deployment/default_name_fix; pinned19688->13628; bridge17760/relay10140 unchanged.168rows hash16c8c4f1735d0a57c3d8b3e79854ef919e6544b87e6572f2bcbfc0643de23bcc unchanged across final restart. Final collection11:27:51 completed: IDs284..288 map respectively toD3/D2/일강2/P3/P2, each275000,issue2026-10-31. Native producer, exact management ID and buyer business number validated for all5; duplicate counts1each. Five failure records cleared by11:33; next auto scan unread0. Existing168business fields unchanged. #284ERP completed11:34:18; output55308662 completed11:34:24,2/2files eachWindows GDI spooler_verified=true on평택172.16.10.172. #285..288batch35a6f7b0 claimed by243; stillERP대기11:36. Physical paper not observed. Audit verification_current.json in recovery root, local output/wehago_recovery_20261102/.
- Windows UI helper reported missing native pipe before/after documented reset; no alternate UI driver used. Source's coordinate-layout hypothesis was not established and is superseded by stack/filesystem evidence. Runtime8081 uses HTTPS; earlier plain-HTTP RemoteDisconnected is not outage evidence. Protected /health403 is expected without authentication.

## 2026-10-30 output/currency rollout verification

- Backend regressions:107 pass on105 staged source. UI:6 new output tests plus10 existing feedback tests pass in isolated Chromium. Checks cover optional-document file-index shifts, partial retry history, corrupt task records, stale tokens, active/pending jobs, unauthenticated requests, mapping changes, legacy/unverified evidence, regenerated PDFs, text escaping, modal confirmation, and no requests/print side effects during display. Currency tests include ₩,￦,backslash,fullwidth digits,NBSP and conflicting/invalid values.
- Initial server stage used old/missing test fixtures and failed9 fixture cases; uploaded current test set and106 passed. Live QA exposed list_invoices stripping data/raw before status enrichment, losing exact PDF paths. Fixed with default-off include_data option and post-enrichment trimming in API; integration test raises final count107. Main app.js unchanged. Raw metadata remains excluded from public list payload.
- Read-only165row status benchmark with full metadata: cold3.227s, warm0.630/0.611s. Final actual list path benchmark (init_db disabled, SQLite mode=ro): purchase45 rows DB0.035s + status0.391s, regular120 rows DB0.035s + status0.481s. No business record writes for probes.
- #279 persistent output job f233068d-70ae-4be2-8f75-eb5542b06fa7 atOct30 11:23:20 has all4 keys and spooler_verified reports. #277 job b47d6eb4-d4bc-47f1-b63d-b3492d724f42 has3 keys; selected file_index3 means expense, not approval. #278 and #280 also show4 confirmations. No production print was queued by this work.
- Final nativePID11160 and bundle74e871be9c43e3c27bcdcf757fbe45fb1873091f6a446bd80f08200d1dc6e1c0. Final source hashes/health and unchanged277..279 recorded in listfix/verification.json; anonymous asset probes correctly hit403 security guard, while authenticated portal visibly loaded output-progress.js and rendered list/modal. Initial portal blank/stale session recovered through its own menu. An earlier503 during refresh was observed, then successful purchase refresh/modal verified; root cause of that transient503 is not asserted.
- Historical12case live re-search did not reach candidate retrieval: approval_browser.login timed out waiting for nav#menu-container after submit. No new match-rate result exists. Do not substitute the prior12/12candidate result or synthetic unit tests for a new measured live result. Song Agent last_seen2026-10-30T12:00:00, before deployment; three connected Agents updated and remain ready, Song awaits reconnection.

## 2026-10-29 automatic mail approval regression and rollout

- New isolated flow test executes production worker methods plus actual approval_service guards, with temporary quote/PDF files, in-memory records and held background callbacks. It verifies persisted analysis is visible to lookup, asynchronous completion/error/review, existing PDF preservation, both active-set/recent-running guards, missing quote logging, optional start failure isolation, regular/missing/duplicate exclusions and failed-analysis exclusion. Existing atomic SQLite tests cover real metadata writes. Original worker fails the new dispatch test; revised worker passes.
-88 tests passed locally; first server staging run had85 passes/3 fixture errors because Agent source was omitted from staging. Added the existing Agent source to the isolated stage;88 then passed. No production behavior change was made for that test harness issue.
- Deployment read-only guards found no active invoice/approval/Agent tasks. Native child was the Windows System32 conhost console helper, explicitly distinguished from active browser/worker subprocesses.47-file preimage checked; source/SQLite/runtime backed up again immediately before atomic worker replacement. Restart validated exact executable/command/PID/creation time and listener ownership.
- Production worker SHA256 cb595bbc4802cc41083b883467cf7783a9561409c0703b6bc01933a4e62cb0c9; new bundle f3cdc666a878d475ed0a6675e0a6f7d72659adb8de62e18e4144513eba6ec129; native PID21884. Verified both version endpoints200, other source hashes unchanged and #279 row fingerprint/PDF preserved. At11:03:32 all four Agents were ready with the exact new bundle and the three caller routes remained243. See deployment/restart/verification JSON under output/mail_approval_20261029/.

## 2026-10-29 invoice 279 timeline and source evidence

- Live read-only invoice_logs ids36111..36114: Oct28 mail receipt14:34:44, quote auto-attach14:35:35 (28953656), dictionary update/analysis saved14:36:05. IDs36115..36129: Oct29 first approval start08:23:55, completed row found08:24:11, document181314 resolved08:24:12, PDF saved/done08:24:16. Title 전산 소모품 구매 건(일강1공장); total774740; requester rlckd9646. No earlier approval failure/start exists for279.
- worker.py SHA256975c13f30f6de28712df57ee1d3847873e4e38e5d39e38c2f07eeda855007885 matches105. _run_purchase_mail_collect lines150..186 saves analysis and increments count without dispatch; _run_purchase_analyze line277 invokes _start_approval_fetch_background, which calls start_approval_lookup. purchase_analysis only preserves existing approval paths. mail_collector/approval_service/approval_fetcher also hash-match production.
- Graphify query used for flow navigation; source is authoritative. No code changes, tests, graph rebuild or deployment were needed for this read-only diagnosis. Preserve current279 approval_fetch_status=done, waiting ERP status and attached PDF.

## 2026-10-28 thirty-day and selection verification

- ObservedDaoudetailsearchterms:all,today,week,month,year,specify;datefieldsreadonly. ProductionselectscompletedAt/monththen normalizesobservedquerytoexactfromDate(anchor-30)00:00:00.000+09:00/toDate(anchor)23:59:59.000+09:00/searchTermspecify;waitsAPIresultmetadata+DOMcountsbeforeenumerating. Sameconstantusedbyvalidator/backtest. Boundaryfixtures9/17/30daysaccepted,31days/futureexcluded;March/nonleap/leap/Januaryrolloververified.
-38testspassed:21approvalmatching/auth/atomic +7backtestscoring +10ChromiumUI. Popuporiginalrouteinterceptedatcontextscope(noexternalcontact);linkclickdoesnotselect/POST;radioalone0POST;confirmonlysendschosen180288+searchid;truncatedradioandconfirmdisabled. QAapproval-choice-modal.png reviewedcentered/legible;injectiontesttitleescapedastext.
- Stagebacktest12/12review_correct_candidate,0not_recovered,0error,0auto;all12hadexactly1eligiblecandidate.174and230recoveredafter30dayextension. Separatecurrent-daystagebrowser.run preview277=>matched180287;nomutations/PDFcreation. Filesunderoutput/approval_30days_20261028/.
- Productionbackupsapproval_30days_20261028_111319 andapproval_30days_deploy_20261028_111849;backendPID15704->36736.11:21:09verificationall6filehashesmatch,8081/3010version200,4Agentsreadytrue/bundle00fbdbd90761fc92e92324d314c36dc5a08fa4c03fe5a90032926108fc80842a,routes243. app.jsSHA1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36 unchanged.
- FreshChrome929741669/accounting-automation andportalroot bothIIS502;reload/hardreloadsame.105loopback3011unauth403expected;native/publicroot302expected;19443PID10140,3010/3011PID17760unchanged. NewnativeaccesslogshowshealthyAgentrequestsbutnoportalrootrequest(onlyourunauth127.0.0.1root302). Thislocalizesfailedobservationbeforebackendbutnotitsrootcause. UserChrome929741651had174selectedandcompleted11:11PDFexportbeforeinspection;leftunchanged,noneofourtestssubmittedit.

## 2026-10-28 manual cohort baseline evidence

- Source manifests in output/approval_backtest_20261028/manifest.json match production/local approval_browser.py and approval_matching.py. Historical search adapter changes observed completedAt URL amount/fromDate/toDate/page only; existing candidate_detail/assess_candidate/decide used unchanged. Snapshot cohort.json is private/generated, not staged.
- Ground truth67=기안2605-0000190(document144375),68=기안2605-0000267(document144910) read from scanned PDF headers. Remaining10header numbers extracted from text; related-document numbers excluded. Primary dataset12explicit upload logs, not all41attachedPDFs.
- Correct unique eligible candidates:67,68,78,85,86,90,131,205,206,207. Each warning 본문의 합계 금액을 확정하지 못함. Actual groupware text uses backslash before won amounts, e.g. backslash229,200원; current stated_totals requires digit immediately after label/colon/space.90additionally containsD1andD3. Three outsider candidates across90/206were blocked by drafter account (and extra contradictions on one).
-174reference2026-07-23/approved2026-07-14;230reference2026-09-21/approved2026-09-04. Both primary searches0hits. Separate post-score document-number lookup confirmed exact body amounts and date-window blocker. These diagnostic lookups are excluded from10/12recovery.
-7unittests pass: wrong auto decision not rescued by candidate list, review distinct from auto, errors/misses retained in denominator, first attempt rather than finalprocessed date, explicitmanualcohort, relateddoc exclusion, independently verified scan override. Live batch12completed0errors. End verification12raw/status/processed unchanged and bothproductionhashesunchanged. No jobs/printing/deployment.

## 2026-10-28 amount lookup verification and production evidence

-277: buyer125-81-51622,일강1공장,total413120,order28929687. Real approval180287/기안2610-0000877 is completed2026-10-22 bykimsanul; attachmentfilename 일강1공장 소모품 견적서.pdf omits order while body includes it. ProfileDRAFTuserid977 differs from orgMEMBERid3484; matching uses actual profile email account.
- Daou dateType readonly input itself does not open dropdown; click .wrap_select_list .btn_select then#completedAt. Search UI initially renders0before AJAX. Wait for /api/search/approval successful response and matching page.total/data length in DOM; networkidle never completes reliably on this app. Body amount variants comma/plain deduplicate by document number. Candidate click resolves actual document id; verify drafter profile/account and complete body; print page document number and amount checked before PDF save.
- New19 matching/auth/SQLite tests and10 Chromium UI tests passed; existing57 backend/routing/output and13 transport regressions passed. Initial test cleanup errors were fixture SQLite handles, corrected with tracked closes; new production atomic helper explicitly closes connection. Isolated DB integration preserved277status/jobid,blocked duplicate start,stored only under staging; result output/approval_amount_20261028/integration_result.json. PDF195543bytes,2pages,all six text assertions passed.
- Fullbackup approval_amount_20261028_102351; deploymentbackup approval_amount_deploy_20261028_103950. All12releasefilehashesmatch; mainapp.js unchanged; runtime15704.10:41:31 snapshot output/approval_amount_20261028/verification.json shows native/public200 andallfourAgentsreadywithbundlea3d4081327ac93a29ab88a5e1f234e62ccc9e797126ddc4ad0d02ecac7efaf1e. Allnamedusersresolve243.
- User subsequently logged in; live Chrome portal at /accounting-automation/ showed Kim identity and normal purchase list. Selected277 and observed latest purchase-feedback.js/css?v=20261028_2,enabled retry button and reason dialog. Actual dialog560x293.95 centered vertically(y280.52..574.47 in855px viewport) and within content width; screenshot visually checked. Detail showed voucher/tax/expense present and approval missing. Closed dialog,clearedselection,restored20rows/top; no new business API mutation or print. Independent10Chromium tests cover candidate-choice payload and truncated-choice blocking; no real ambiguous approval was fabricated in production.

## 2026-10-28 department and approval feedback verification

- Baseline production app.py16f9819e... / erp_runner.py ee4e986a... / approval_fetcher.py7b18e810... matched before deployment. Before this change, department rejection occurred in payload build after dispatch and detailed approval error was admin-only.
- Legacy helper extracts order from quote/PDF filename, checks electronic-approval attachment filename `(8 digits)` and filters completed approvals. Known failure string: `(12345678) 로 검색된 결재완료 품의 문서가 없습니다.` New error normalizer covers this and actual missing-order/timeout/runtime outcomes without a misleading definitive filename diagnosis.
- Deployed app.py627d19d1...,erp_runner.pybe2fb044...,approval_fetcher.pyc0703bca...,feedbackJSfd41f5c1...,feedbackCSSe992eee7...,indexa827c3d8.... Native backend pinned restart16868->19680; original app.js remains1e19c81a.... BackupC:/ERP_DB/deploy_backups/purchase_validation_20261028_092655 includes original files, SQLite online snapshot and supervisor metadata. No processing/ERP-wait invoices at deployment.
- Tests: py -3.11 -W ignore::DeprecationWarning -m unittest web_v1.test_purchase_feedback web_v1.test_purchase_shared_execution web_v1.test_purchase_output_optional_approval -q =>57 pass. Browser fixture: web_v1.test_purchase_feedback_browser =>7 pass, center position/focus/no dispatch/ordinary-user banner/poll recovery/escaped content/regular unaffected. Existing test_http_error_frontend.cjs against unchanged production snapshot =>13 pass.
-09:28:36-38 all four relevant Agents have current/expected hashfa6e7fcd3e79776d375cc9fda7c6ba3125d70c612f4c1dc68caaa9bffb85c125 andreadytrue; live route resolution remains243 forKim/Hyeon/Song. Version endpoints200. Direct unauthenticated asset403 and portal asset401 are expected guard responses; do not count them as successful asset delivery or bypass them. Portal opens Sign In; user login requested for remaining live UI check.
- After user login, Chrome portal displayed purchase page normally with new script reference /accounting-automation/assets/purchase-feedback.js?v=20261028_1. Ordinary-user mode236selection produced centered native dialog and visible reason banner after dismissal; screenshot visually confirmed styling.277currentlyhasnoapprovalstatus/error,278hasapprovaldone. Verified without data mutation, new job or reprint; reset20rowview and clearedselection.
- Local frontend main/index/styles deletions predate this task and remain untouched. Deployment index based on production snapshot; commit index stages only the two new references againstHEAD, preserving unrelated dirty worktree changes. Generated backups/screenshots/stage folders not committed.

## 2026-10-28 all-user routing and overnight502

- Production baseline purchase_execution.pySHA bf4d4a0643092edbba6afb422f0c049d90a783fe57c00b01f33259d8c23eee27 equaled local; deployedSHA758a00102ec0152f63bec0c1c767e162b8d4019c2bb2feec0de9d91f874687eb. .env changed only PURCHASE_SHARED_USER_IDS=tuy1120,hah4627 to*. Blank identity and unready/wrong shared target fixture cases still409.
-08:35 direct243 log repeatedly502 heartbeat/certificate.105 still hadnative-host24008 butno8081listener; stderr20261027T0956218555701Z records21:25:09 IocpProactor.accept WinError64/Accept failed, then mail scheduler continued overnight. Prior SQLite lock warnings also existed; no evidence they caused the socket failure. Supervisor retries rejected the orphan each time.
- OriginalsupervisorSHA061bd734d9891cb0ecb711f5bdd7d502800149587057385c4f6d32087992b095 ->821badb237491867e4f52135a78b42985e24b6692e82cfb2609d10ac4682abdd. Log23:39:29Z recovering pinned runtime without listener24008;23:39:35Z adoptedlistener16868. Foreign/ambiguous/reusedPID/late-listener cases tested with mocks, never real processes.
- Watchdog task argument https://127.0.0.1:8081/health returned403 despite public3010/version200. PlainHTTP loopback resets (listener usesTLS); TLS loopback /api/version verified200. Exported watchdog taskXML then changed onlyHealthUrl to that endpoint, preserving schedule/principal/settings. Subsequent watchdog run result0; backend taskRunning andlistener16868 stayedstable. No35 or shared relay edits.
-08:40:56 live source/read-only setup and resolver:243readytrue;rlckd9646(.13),tuy1120(.15),hah4627(.18),reum0009(.16)readytrue andall resolve243, eachoutput_agent_id/client_ip retained. Allcurrent bundles6b6f81e0e12e76e1981b2ae68b70126e5875b48fc4f847fbaf1005c83dde2f32. kimsanul still unbound/notready as before; no account/installation bypass.
-59 Python tests pass includingnewall-userhandler/author/printer follow-up;8 PS5.1 recovery tests pass; whole supervisor parser passes; Graphify1791nodes5084edges120communities. No financial mutations; deployment idle checkACTIVE_DB empty andno current pending queue.

## 2026-10-27 optional approval output fix evidence

- Root cause: OUTPUT_DOCS.purchase.approval_docs requiredtrue made build_output_set_status ready/can_outputfalse; prepare_output_documents(existing_only=True) failed before write_output_print_queue. The original277 follow-updc1394b6 therefore never printed. Changing requiredfalse alone is insufficient: default _docs_for_output also must skip unavailable optional files, or copy raises a missing-file error.
- Production/source baseline SHA25679f6de61f5ddf7fe0f975b660fb19cb2fd5adee61cc4167484d863a806b4c2f1 matched exactly. Deployed moduleSHAde51e5e1c55a497d3f36175c4f8cdd9bcb0e624f931b9b4e99a97855ec428c6a. Pre-restart active DB and today's queue were empty. One historical claimed queue fromAug26 was excluded from today's activity rather than changed.
- Latest277 print jobb47d6eb4-d4bc-47f1-b63d-b3492d724f42: created18:47:30,done18:47:36,3/3,requesterAgent현시훈PC-현시훈/.18,printerSamsung M268x_M289x Series/pyeongtaek.278 ERPjobad65f364-cd71-4587-909a-3fccaa08688d completed18:53:12,4/4 print acknowledgment18:53:31. These preceded our18:56 deployment; do not attribute their printing to this fix or queue again.
- After restart public TLS-verified3010/api/version200 returned bundlef04c638ba5b792b75e02e0d23f61dbc3a361566d24079024a7ce903305ff80ab, matching source computation. Read-only production status:277readytrue/can_outputtrue withkeys[erp_voucher,tax_invoice,expense_report],missingapproval;278readytrue withall4. Both243/Hyeon exact bundle and setupreadytrue18:57:31, no missing checks. Native listener8081PID24008;3010/loopback3011bridge17760 unchanged;19443relay10140 unchanged.
- Tests:51 routing/expense/output regressions passed, then added duplicate-post prevention test and all12 output tests passed. Real temporary PDFs checked content/order, approval merge, missing required docs, explicit missing selection, repeated preparation, warning, requester queue destination and one-click output-only job. No live output calls in fixtures. StagedHEAD source12 tests =>11pass/1Zoomskip. Graphify first update hit transientEINVAL; retries succeeded, latest1772nodes5050edges120communities.

## 2026-10-27 16:32 repair result and v2 checks

- Found Desktop/AccountingWeb_Repair_20261027_163233.json,9015bytes, completed16:32:47. Python315x64 actual sys.version3.15.1; user-site Roaming/Python/Python315/site-packages; all23 importsok. python_https exit1 SSLCertVerificationError Missing Subject Key Identifier. No launcher_backup/agent_after step, proving first repair never started Agent.
- Original16:18 diagnostic unchanged: SHAe7c129d93aa4c3d1ebc8b077e8ded81501eb6b3c68d77147a1722dafbb7b6a8e.16:38:45 read-only105 query: Hyeon remainsOct26 10:49:58/v250/notready.
- Real network regression: local py3.11 requests.get(/api/version,verify=C:/ERP_DB/certs/web_v1.cert.pem)200/v254. urllib verified context with added VERIFY_X509_STRICT reproduces missingSKI. No verify=False/globalTLS override applied.
- v2 adds repair_version2 and Select-RepairPython requiring healthy3.11x64. Seven PS5.1 tests include healthy-import315 excluded, compatible311 selected, incomplete311 routes to isolated installation. C# wrapper compile/resource test pass; Graphify1752/5011/117.
- ZIP Desktop/현시훈_PC복구_v2.zip9527bytes/SHAf6f04a2ce3f8ac4efb874b386336eb41fa2758806707556fed1a6ce9e99c6280; EXESHA22c51d1ae5f479fb8822ccd63fb9fd8a40a1a391ce8c3a659fa35fa9a857c235. Not executed on Hyeon yet.

## 2026-10-27 repair artifact verification

- Sources: tools/hyeon_agent_repair.ps1, AccountingWebRepair.cs, test_hyeon_agent_repair.ps1, HYEON_REPAIR_README.txt. Standalone C# executable embeds the script and runs an interactive PowerShell console; no administrator elevation requested.
- Six Windows PowerShell5.1 checks pass. Native argument roundtrip covers spaces/quotes/trailing backslash/Korean; actual import probe runs without installing; exit17 must halt and record failure; credentials/query redaction and generated launcher parsing pass. Test array handling was adjusted for PS5 ConvertFrom-Json behavior; runtime quoting roundtrip passes.
- Compilation/resource self-test pass. Desktop ZIP9007bytes/SHA9da1478f674fe986122e86cf31dc95082010a11408acc90b30ef462307c9de79 matches output copy; EXESHAed00a9a3b868548c35405df828f29d5589c9194b657993e56c259267642d0d23.
- No full repair/WinGet/pip/Agent launch was executed on this management PC or Hyeon's PC by these tests. Actual success/failure evidence must come from Hyeon's Desktop repair JSON and105 heartbeat.

## 2026-10-27 Hyeon16:18:41 report evidence

- File: current user Desktop/AccountingWeb_Diagnostics_현시훈PC_20261027_161843.json. Host현시훈PC/user현시훈/IP172.16.10.18. Version1.0.254; launcher/protocol/startup/server3010 correct; Agent processes[]. Latest setup16:14:28 has payload.zip/setup.ps1.
- Agent log modified16:14:58; last64KB markers:ConnectTimeout18,heartbeat failed7,ConnectionError1; ReadTimeout,SSL,ModuleNotFoundError,PermissionError,package repair failed,Traceback,403,502 all0. Counts have no destination/time mapping and exclude pip/PowerShell output.
- Only discovered Python C:/Python315/python.exe reports3.15.1, ten adjacent-package checksfalse. Diagnostic source confirms no imports, user-site/venv or actual launcher PYTHON_EXE collection; registry coverage is limited.
- TCP3010 connected3ms; HTTPS version/certificate200; portalTCP443 connected9ms and unauthenticated page302. Relative redirect appearsinvalid_or_absent due the diagnostic URL sanitizer.
- Live105 app.py1171-1198 accepts --version success, installs3.11 only when no candidate, then verifies pip/imports. deploy/start_user_erp_agent.ps1 repeats pip/import checks before spawning Agent. Fresh105 Hyeon lookup remainsOct26 10:49:58/v250/notready. No remediation deployed during this analysis.

## 2026-10-27 15:50-16:00 setup502 evidence and mitigation

- Screenshot15:50:36: friendlyHTTP502 alert afterHyeon recheck. Kim's browser has setup monitor andbackground jobsHTTP502 at06:53:48.844UTC. Native API/version remains200/16ms at15:52:11; own/shared243 heartbeat fresh. Hyeon234 setup/status log entries are all200, but the available access log lacks per-line timestamps, so failed frontend requests cannot be matched precisely.
-105 listeners remain8081/PID30168,3010+loopback3011/PID17760. Shared19443relay permits35 with mutualTLS and serves multiple apps; inspected code only, no modifications. Its own error handlers do not record transport diagnostics.35 IIS evidence is still unavailable.
-15:59:21 finalstatic deploy:app.js1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36 unchanged,indexd81b6ab9887e7cbf4ac1ee6d98f98b83d63468083780fa633aed677319b91907,responseguard8623ce68bec65485fbe9bfe779f02afc54851c114c0d539ed07aa404f89322fc. Backupv254_setup_read_retry_20261027_155921.
-18 Node tests pass; localKim live Settings/recheck completes and returns to purchase, mailstatus15:59:09/0failed. No production fault injected. New browser retry logs expose onlystatus/attempt/path (noquery/token). Graphify1734nodes/4990edges/116communities.
- DiagnosticZIP remainsSHA986bb962ab12a41a483dd04f5086bf3d3299b4872a2695332d4718686a27665c. No actual Hyeon result inDownloads/Documents. Clarified generatedJSON belongs onHyeon's Desktop; only his runtime evidence can establish installation failure cause.


## 2026-10-27 14:47-14:56 actual blank-screen failure and verified recovery

- Added a temporary startup observer on105 after exact app/index baseline checks and backup. Live Chrome captured script load failure, then static-asset GET503 / application/json /68bytes witherror "연결 시스템 화면을 구성하지 못했습니다.".105 backend asset logs remained200. No app.js runtime/storage exception was reached.
-14:51:57 restored exact pre11:28 app.js1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36; the same portal immediately rendered purchase43 records. This isolates source compatibility against the portal's adaptation layer; its35 implementation was not read or edited.
-14:56:13 final105 static deployment:app.js1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36,index8e49bdb7dd1e3f198fe227b9a446e1a166617c01daee6d3a8b61f3ff97a49810,api-response-guard.js d8f9698cf2ba5a0ab0fe692632b31609d457007031b13e68d00b8bb81322db2a,bootstrap-guard.js25668db6f49d20f7e85bfa5f19e7ebf0cdf598f20c98be46a662399e67c4d0ab.
-14 Node checks pass in isolated stage, including real Response property/method binding, binary downloads and delegation to existing portal fetch without argument changes. Live reload after finaldeploy succeeds; setup reports allnormal forKim/selectedKimje printer and returns to purchase; mailstatus14:56:09/0failed; a later warning at05:58:37.889UTC reports setup monitor HTTP503 while keeping current login. Purchase remains visible and mailstatus advances14:59:06; no repeated app.js load failure. Record this as separate residual portal API instability.
- Graphify1733nodes/4989edges/116communities. Artifacts:tmp/portal_bootstrap_20261027_1445. Diagnostic fetches removed from final guard. Previousoutput/portal_native_storage_fix_20261027.txt is marked superseded.


## 2026-10-27 11:16 intermittent502 investigation and static fix

- User screenshots show raw IIS XHTML502 in mail summary and Hyeon alert aftersetup recheck. Backend frontendsha matched the priorv254 files. requestJson/requestForm used{message:text} onJSON parse failure and returned it forHTTP200;loadMailCollectStatus printed error.message verbatim. Fixed in isolated stage withparseApiResponse;12 tests coverHTML502/503/504,HTML200 rejection,HTML401 clearing,structured409,empty204,multipart single submission,mail-poll recovery andHTML-in-JSON sanitization.
- Static deploy11:28:35:backupC:/ERP_DB/deploy_backups/v254_http_errors_20261027_112835;appSHA cdae70e5004d4e630017dfcf223d202fe40b9f031bb3fa5f4e460597f13a8f8e,indexSHA bc55e8ca39ec7cc1388c76a528e0132d5b4e9ce094f7620d3f5a1f541a3da4c5. Both old hashes checked before any write; backend not restarted. Browser acceptance remains blocked by a new full IIS502 around11:30.
-11:30:58:105 still has8081/PID30168 and3010+3011/PID17760;GET3010/api/version200/v254. Public/loopbackhealth403 under the owner's native-auth deployment is not equivalent to a dead process. Prior duplicate backend startups until11:04 logged10048/address in use; later supervision logs exist. No matching backend exception explains the screenshot502. Requested owner35 IIS fields sc-substatus/sc-win32-status/time-taken rather than guessing or editing35.
- Installer endpoint3010/api/setup/user-pc-installer.exe returns200,7270bytes,overlayhttps://172.16.19.105:3010. Hyeon172.16.10.18 has no freshheartbeat; TCP22/135/445/3389 frombothlocal+105 all time out, localWinRM also times out, no storedRDP credential. .17 newly connectedunboundAgent belongs to a different displayed identity; not reassigned.
- Diagnostic sourceweb_v1/deploy/AccountingWebDiagnostics.cs compiled withframework4csc;URL redaction/self-test andfull current-PC smoke pass. EXESHA8b55ac90226028373f68f32543fef6db12dee4084e039698db93dd5f096a0f4b;ZIPSHA986bb962ab12a41a483dd04f5086bf3d3299b4872a2695332d4718686a27665c. Smoke report is undertmp/portal_incident_20261027_1117/diagnostic_test and is Kim's PC, NOT Hyeon's. Actual Hyeon result pending.

## I-064 - renamed portal path rejected by its common transport runtime

- After254 backend deployment, reloading the existing portal tab redirects to /accounting-automation/. DOM now loads /accounting-automation/__portal/runtime-1.0.1.js and /features/it2-accounting-automation/1.0.2/connection.js. The latter calls transport.install at line10, which throws Application transport configuration is invalid at runtime line5. The accounting login handler never runs; no /api/login reaches105 and browser_sessions remains empty. The user's attempted login reloaded the form, which initially was mistaken for absent credential entry; that diagnosis was corrected to the user.
- DOM metadata (no secret values extracted): applicationId it2-accounting-automation, basePath /accounting-automation. Archived105 reference D:/PortalConnectedSystems/_deploy/it2-network-menu-ui-20261022/release-r3/platform/registered-upstream-sso/client.js has exact guard config.basePath!=='/'+config.applicationId. A candidate permits only this application's new registered alias, retaining application-ID pattern, CSRF, storage scope and cookie-prefix validation. It is archived-reference based and NOT deployed; inspect35's current source before applying.
-105's mTLS relay allows source172.16.19.35. User confirms35 is under the team lead's active management and requires contacting them. No credentials were reused against35, no portal tokens were extracted, no security controls bypassed and no outside message sent. Browser asset export does not support JavaScript; public runtime reads were denied. These paths were not forced.
- Existing login form lacked method and its submit handler was absent after the runtime failure, causing a password-bearing GET query. The address was restored to the clean portal path; credential value is deliberately not documented. No logs/history were erased. Static form guard deployed09:06:10: method POST, disabled button until handler registration, initial loading message and cache-busted script.5 Node regressions pass on105. Public index SHA7d19cdd48cf991225f4fcd773bdfcf1a861df874b0e087a12ce9bbbb96bc248a; app.js SHA1e19c81afbd800aa3106f1643cef7f5ba0fe600ce4c7571096288987e41c3e36. Browser shows disabled portal login and a working direct3010 purchase screen. Recommend user-controlled rotation of the password that appeared in the URL.

## I-063 - portal NAT identity repair deployed in254; live portal login still blocked by I-064

- Original reproduction: Kim's direct3010 tab works, portal setup requests arrive as59.1.29.245 rather than Agent172.17.30.13. Backend log offset194107 plus the visible portal refresh established the real NAT mismatch. Agent installations are present; exact-IP profile lookup caused generic missing prerequisite results.
- New browser_session module stores hashed opaque sessions in the existing DB. api_login verifies the existing password before issuing a session; initial-password flow still requires change. User/Agent ownership, expiry, credential changes, logout, ambiguous profiles, late registration, pinned identity, direct-PC restart and printer mutations are tested. The native bridge's signed proof and forwarding-header sanitation are unchanged.
- Final254 deployed09:00:54 after backup; all91 Python tests pass on server, plus frontend session tests. Exact payload coverage/hash b0df3bf17a17e9f7cd17d7e87f9e17c314679bda18573e0835aa821c369bb900 verified.09:01:53 four active Agents are254/exact/ready; Hyeon's historical.18 remains250/last_seenOct26 10:49:58. New laptop identity is still unknown. Public requests lacking a session behind NAT or using a forged token return401 rather than a successful empty setup.
- Read-only routing retains Kim.13/reum.16 locally and Song ->243 with output.15; financial comparison against pre254 snapshot shows0 changed states across163 rows and SQLite integrity ok. Existing private8081/3010/3011 service boundaries retained. Live portal session/header acceptance is NOT claimed because I-064 prevents its login request; source/tests and actual backend deployment are complete.

## I-062 - Agent endpoint transition to3010 and private8081 completed

- After user fixed205, browser3010 worked but243 last heartbeat remainedOct26 18:11:51. Source121's307 still targeted8081, so its old250 Agent followed the blocked destination. Changed forwarding runner only to3010 at08:32:34 after backup. Fresh243 heartbeat08:32:51;252/exact/ready08:34:16 proves automatic recovery through the corrected redirect.
- Other active Agents still used105:8081. Installer previously embedded request.base_url, so updating through the old listener would perpetuate that address.253 selects explicit WEB_PUBLIC_ORIGIN, falls back to request origin when absent, and defaults Agent to3010. Runtime public/due-history origins updated. Two regressions cover old-address generated installer content and absent-origin compatibility;68 tests pass local/clean stage/live server. Real payload hash4fde8b585d18c647906141ce7ba9a17b501fa4903373328343a33f0dca031359 exactly matches all packaged hashed files.
-08:36:41 all four active Agents(.243,.13,.15,.16) are253/exact/ready with certificate-check endpoint3010. After a fresh four-Agent gate and idle backup, changed WEB_HOST to127.0.0.1 and disabled owned AccountingWeb-HTTPS-Migration105 at08:37:49.105 now listens only127.0.0.1:8081 internally; external probe times out while3010 remains healthy. Native bridge uses8081 loopback and must retain that backend.
-08:38:43 proof: shared Song/Hyeon ERP routing remains243 and output targets remain.15/.18; reum/Kim stay local. Regular243 ready; mail collection done0 failures;163 financial rows unchanged vs pre253 DB, integrity ok, original root SHA4aa1961d... unchanged. Source business tasks disabled, target backend/watchdog enabled, one due owner PID38892. No test ERP/document/print/mail actions.
- Backups/proofs are listed in SESSION. Hyeon.18 remains old250/offline sinceOct26 10:49:58; source121307 compatibility retained until its3010 update, then authorized stop/disable of the bridge closes8080. Do not mistake this remaining offline client for a recurrent243 failure or reopen105:8081 externally.

## I-061 - Gimje policy11 silently denies243 to accounting105

-2026-10-27 08:18-08:19 read-only SSH: Gimje172.17.30.253 iprope lookup243:60000 ->105:3010/8081 TCP6 ingress6fac_사무용 both match11. Full11: enabled/action deny/send-deny-packet disable. Normal .13:60000 ->105:3010 matches155 accept.155 source objects include .12/.13/.15/.242/.244/.93, not243. This explains why the user's working PC screenshot does not prove243 access and why changing web ports alone did not remove the block.
- HQ172.16.10.253 lookup243 ->105:3010 matches117 accept/ALL; route back172.17.30/24 uses DS_6fac. Gimje destination172.16.19/24 routes DS_HQ2. Actual243 ARP was present in the preceding Oct26 check. No firewall policy/configuration changed in this investigation.
- User says public web port changed to3010. Server confirms3010=node PID22268/native-bridge.cjs under D:/PortalConnectedSystems/accounting-automation; original Python252 PID38896 remains8081. HTTPS3010 /health passes the preserved CA and is healthy; HTTP3010 closes without response. Both firewall SSH22 banners respond; their3010 management attempts timeout.08:17:49 target still has243 last_seen Oct26 18:11:51/250/not-ready.
- User identified205. Actual order places205 before11. Full205 is enabled/accept, ingress6fac_사무용/egressDS_HQ2, sourceLocal_172.17.30.243/32, serviceTCP_3010 (destination3010/sourceAny), IPS retained. Destination 전산2파트 개발서버 resolves172.16.10.105/32. Paired iprope lookups differ only in destination:10.105:3010 ->205;19.105:3010 ->11. Root cause is this destination mismatch; earlier155-only/new-rule recommendation was incomplete and explicitly corrected. HQ's separate205 is disabled/unrelated HTTP egress and is not this rule.
- Read-only evidence in tmp/server_migration_cutover_20261026/firewall_172.*_20261027_*.txt. Next: correct only Gimje205 destination reference to verified19.105/32, then real243 connection/Agent public URL and252/exact/ready verification. Do not globally alter shared10.105 address object, broad11/155, or reset/replay invoices. No firewall configuration was changed.

## I-060 - actual105 cutover; payload fixed;243 traffic absent at target NIC

- External relay changed from550 to250 on a fresh105 connection18:00:22. IMAP read-only login also passes. Source121 frozen at idle18:12:31, final archive SHAdeea4b348365dbd1d73a3e38684dd55502e799d6e25d66d6720bac8b7f58b031; target activated18:15:01. Source business/watchdog disabled; only old8080 redirect remains. Target backend/watchdog active, former Frontdoor disabled. Earlier I-059 forwarding/relay-blocked state is historical.
- Initial251 Agent update hash differed despite successful installation. Real payload audit found exactly missing web_v1/deploy/migration_bridge.py: bundle hash includes deployment .py but installer accepted only .ps1/.md. Added .py and252 version; deployed18:23:54 after backup. Current expected27f1f1a8f4bc360bdb369842eaa414f4734258ca23d9c20e2303c9c799ff0640; real payload contains every hashed file with exact bytes.66 focused regressions pass both locally/on105; three active personal PCs now252/exact/ready. Graphify refreshed1655 nodes/4396 edges.
- Shared243172.17.30.243 remains250/last_seen18:11:51. Existing Agent log shows ConnectTimeoutError to172.16.19.105:8081; independent remote Chrome /health gives ERR_CONNECTION_TIMED_OUT after user reported opening the route. RDP3389 works; SSH/WinRM on243 unavailable. Preferred computer-use helper still fails native-pipe initialization; scoped Python Win32/ImageGrab fallback used only for the user's243 session, existing Agent shortcut/log and Chrome navigation. No terminal commands/authentication actions entered through the UI. PrintWindow was stale; foreground ImageGrab gives current evidence.1920x1080 remote session retained.
- Target accounting Windows Firewall rule allows TCP8081/172.16/16+172.17/16. Scoped NIC capture19:15:10-19:15:35 while243 Chrome reloaded: TCP8081 Rx packets .13=290/.15=266/.16=280,243=0. No event loss. Exact blocking firewall/router/client policy is unproven; requested actual intermediate-firewall match for243 ->105 destinationTCP8081/sourceportAny. Trace C:/ERP_DB/incoming_migration/243trace_1915.{etl,txt}. Capture stopped, own filter removed, temporary per-profile LogBlocked flags restored false.
- Fresh19:17:41 proof:163 invoice states equal frozen snapshot, SQLite ok, due sent map unchanged, sole due owner WIN-L1NNJRVR4BA PID38896. Natural mail job finished19:16:56 with0 failures; original UI retained. Hyeon personal Agent was offline already10:49:58. No financial/document/print replay or new mail DATA was issued. Evidence migration_verification_latest.json/payload_fix252.json/v252_tests.txt in target incoming_migration, current scripts tmp/server_migration_cutover_20261026/.
- Next: resolve243 network policy, require fresh252/exact/ready, recheck existing routing without submitting work, then observe a genuinely new request. Do not infer missing ERP installations from a stale/unresolved Agent's generic setup response.

## I-059 - unsolicited preview reverted; original web works through105

- Cause of user's unexpected screen: an unrequested MIGRATION_PREVIEW page replaced the original root and blocked normal API actions. This was a scope mistake, not a missing source frontend. Restored the four pre-preview source/test files and removed only the new preview module/test after backup; no old production code was changed.
- Target16:39:35: new SYSTEM AccountingWeb-Frontdoor forwards105:8081 to121:8080 using trusted TLS. Copied target AccountingWeb-Backend disabled/stopped and configured private127.0.0.1:8082/background0. Restored staged bundle b75d45d94fdffe2698f9a87af2ec6391e6f2a3de95a9a1ec9d38d2b71f1197b5. Target8080 node PID27260 preserved.
- 16:42:55 verification: root/app.js/styles.css/sw.js byte-for-byte equal to121, Agent bundle remains source58ae, current management PC172.17.30.13 maps to correct Kim Agent/ready=true. Real original login and20 invoice rows render with zero JS errors. Initial QA used nonexistent #appView, then matched an empty placeholder; corrected to await #invoicesTable tr[data-invoice-id] and visually checked populated records. No business operation was clicked.
-65 tests pass. Graphify initially refused expected node shrink after removing preview code; graph files were backed up under local correction directory, then AST rebuilt with force export to1654 nodes/4391 edges/115 communities. No library files were modified.
- Source verified v250, config byte-identical to its backup, backend/watchdog enabled. Actual source mail collection visible through105 continues normally. Backend migration is still pending, including external SMTP new-egress550; public forwarding does not move the database/worker authority.
- Evidence: local tmp/server105_restore_original_20261026/; target incoming_migration/frontdoor_activation.json,frontdoor_acceptance.json,frontdoor_final_state.json,original_web105.png and before_original_restore_20261026_163929. Existing preview-era freeze/sync scripts are superseded until adapted for stopped8082 backend/public8081 frontdoor and65 tests; see SESSION's next exact phase.

## I-054 - Song purchase execution offloaded to 243 (2026-10-22)

- Current v249 preflight passed for Song `tuy1120` / 172.17.30.15 and 243 at 1920x1080 / 100%; both had the exact v249 bundle. 243 already supports purchase tasks. API endpoints always selected the requesting PC, and one-click downstream output reused that same target, preventing separate execution/output placement.
- Song's most recent failed queue records are #267 (2026-10-20 11:19:44, job 1463c29f-e16c-47c9-90a7-c1de2c61a247) and #262 (2026-10-13 13:49:42, job 5f5c7485-2e26-409d-a155-cccda4261949). Both report ERP_SAVE_CONFIRM_REQUIRED after save-command/PDF output failure. Both are now completed by earlier intervening user actions; no Oct 22 purchase failure was found in the current records.
- Existing update_invoice_json/update_invoice_pdf_path erased last_error during document/analysis changes. v250 preserves save-confirmation errors, consults the current failed queue for older erased markers, and validates this before a new ERP queue is prepared.
- Added allowlisted routing, separate downstream output Agent/IP, and shared purchase runtime profile. Default local purchase and regular-auto profiles retain their values. v250 server bundle: `58aeebf421c6698cf5affab8d8cd1029fa81fc98a01d5ff1e4a6dfcb43d97d88`.
- Initial deployment gate stopped before any live changes because a 2026-08-26 queue for #209 remained claimed. Its invoice is already completed under a different ERP job. Updated the gate to compare current invoice status/job ownership; preserved the historical queue unchanged. No active invoice/job was displaced.
- Evidence: local `tmp/purchase_executor_20261022/`; server backup contains backup_manifest.json, deployment_250.json, routing_verification_250.json, before_deploy/, predeploy_db.sqlite. Server regression log: `C:/ERP_DB/incoming/purchase_shared_250/server_tests.txt`. All 55 focused tests passed on each of the three stages. Final production proof at 08:45:16: all four observed Agents are ready on the exact v250 hash; Song routes to 243, reum/hah4627 stay local, backend/watchdog are enabled, all 12 deployment hashes match, and all 159 invoice rows retain their original status/owner/processing/error fields. Actual GUI purchase save/print remains for the next new purchase.

## I-053 - Purchase expense-report false HTTP 408 and invalid displayed date (2026-10-21, fixed)

- Target #272, Compuzone/D1/193,100 KRW, operator/Agent 현시훈 at 172.16.10.18. At 13:14:17, ten recent expense_report jobs are done, eight older requests later log response timeout. Example `ba26a40c-0c4f-46f0-b464-cf3fb869799f`: created 13:09:36, completed 13:09:45, then false failure log 13:11:37. Latest inspected upload job is `941b2f47-2171-499c-a14b-9decd4ff4a6c`. Production health is v1.0.248.
- `app.py:api_generate_expense_report` checks top-level `refreshed.get('expense_report_pdf_path')`, while invoice_db._row_to_invoice exposes the stored path only under data/raw. Upload handler persists the nested metadata and completion endpoint marks the job done, but the waiting loop checks only job error; done never breaks the loop. After 120 seconds, it changes the expense document to failed, logs an error, and raises HTTP 408. An isolated AST/mock invocation using the real #272 invoice reproduces HTTP 408 at 120 virtual seconds even when the fake job is done and the nested path exists. No live POST was used.
- `output_set._display_date` uses `(20\d{2})\D*(0?[1-9]|1[0-2])\D*([0-3]?\d)` without calendar validation. The zero-length separators and short-month alternative split month 10 into month 1/day 0. Valid stored `2026-10-20` becomes `2026. 01. 00`; November and December similarly become January day 01/02. This is a different formatter from the ERP date parser corrected on Oct 12.
- Existing print-set PDF retrieved via GET `/api/agent/jobs/04058789-d775-414d-9ac3-4d95aa35603b/print-file/272/4`, text and complete page inspected. One portrait page 595.20x841.68 points, 44,421 bytes, SHA-256 `ec0d6a5202d51a0b12865d1a2e9433c6d1a822f7e0f9b7846742f213f48ecac3`; date visibly 2026.01.00, author 현시훈, amount 193,100. Untouched evidence copy `output/pdf/expense_report_272_observed_20261021.pdf`; working render/proof under `tmp/purchase_expense_20261021/`. The copy is the existing print-set output, not a new export of the latest server source.
- Separate purchase ERP job `8a7694f5-1c9e-4b58-8e47-d01d73953094` failed at 13:02 in row 3 가지급금(업체) vendor relationships before its save phase. A user attached a voucher at 13:05 and existing output job `04058789-d775-414d-9ac3-4d95aa35603b` submitted 4/4 documents at 13:06:36. This session performed only GETs, local source inspection/mocked reproduction, and evidence copies; no ERP/document/print/Agent mutation or runtime source edit.
- Initial evidence: `initial_status.json`, `invoice_272_details.json`, `final_read_only_status.json`, `read_only_reproduction.json` under the new investigation directory. The user then explicitly instructed implementation. Corrected the request's nested path lookup and required current done job/matching upload ID/file; validated the display formatter through the canonical date parser. Existing unrelated output_set.py changes were preserved.
- Local and clean focused-commit stages pass 28 tests; production staging passes 13 new handler/date tests; compilation passes. Graphify is current (1,569 nodes, 4,217 edges, 104 communities). Deployment package matched the exact live pre-edit source hashes before swapping files. Backup `C:\ERP_DB\deploy_backups\20261021_133152_v1.0.249_expense_report` contains sources, environment, SQLite snapshot/integrity check, #272 row, and original document copies. Health is v1.0.249 after deployment at 13:32:03; watchdog was restored.
- Access issue was the existing management SSH rule's remote address 172.17.30.13, while this work PC now uses 172.16.10.15. Read sshd_config through the user's RDP session (6389) and confirmed default port 22; appended only 172.16.10.15 to the existing management rule, after which SSH succeeded. Prior address remained allowed. Closed the RDP client PID 15060 as requested. The preferred Windows helper failed native-pipe initialization/retries; after the user insisted on direct inspection, fallback Windows control was used for this recovery. No terminal commands were entered through the RDP UI.
- Target Agent at 172.16.10.18 reports v1.0.249 and exact bundle `cff7bd992dece12c03cfcbe74f9daa42892cfa40fcd6f0b0aac52a02a694be3e`. One request to the real #272 expense-report endpoint completed HTTP 200 after 37.61 seconds; job eddcbb1e-442e-4e03-b819-2815d0f94801 is done. Verified unchanged invoice status/processed_at/ERP job. Original error belongs to ERP row 3 and was not cleared by this document repair.
- Corrected expense source and output-set copy match SHA-256 `3edf9964a11711b0964d4d9cb39c059395bd19fb555566d6834fcceb312a54e5`, 44,418 bytes, one portrait A4 page. Text and complete rendered-page QA confirm 2026.10.20, 193,100 KRW, author 현시훈, and no clipping. Deliverable `output/pdf/expense_report_272_corrected_20261021.pdf`. Server proof `invoice_272_expense_recovery.json`, copied locally as `recovery_verified.json`; no ERP replay, printing, or result email occurred during this repair.
- Next exact starting point: observe natural v1.0.249 report generation; do not re-run the completed #272 recovery. Keep its independent ERP vendor-entry error as a separate follow-up requiring voucher reconciliation.

## I-050 - Daou October date parser repaired (2026-10-12; live retry pending)

- Invoice #259: Daou/D1/3,652,000 KRW; received 10:32:33 KST; original one-page CSBill PDF shows 작성일자 2026 / 10 / 11 and approval number `2026101141000018da100001`. Local unchanged QA copy `tmp/pdfs/daou_259_source.pdf`; rendered page `tmp/pdfs/daou_259_page1.png` inspected in full.
- Production `erp_runner._extract_invoice_date_from_text()` reproduces `2026-01-00` on both PDF text extraction paths. Its labeled regex puts `(0?[1-9]|1[0-2])` before a zero-length separator `\D{0,8}` and accepts day `0`; it therefore matches the October digits as month 1/day 0. `_format()` does not validate the calendar, and `_extract_invoice_date()` subsequently trusts the first eight metadata digits without validation.
- DB/raw/nested `invoice_date` is `2026-01-00`. `_repair_regular_fields()` treats any nonempty date as present, so the malformed value remains. Due-monitor date parsing rejects it, and the filename contains only year/month, so #259 has no usable issue date and the 12:00 report wrongly classifies Daou's 2026-10-11 cycle as missing.
- Sole job `00b84823-36c7-48c0-847c-d2ebf42b8f92`/Agent `DESKTOP-55LQ6BN-TEST` ended at 10:34:08 KST with `회계일 검증 실패: expected=2026-01-00, actual=`. Terminal queue `C:\ERP_DB\erp_queue\regular_erp_00b84823-36c7-48c0-847c-d2ebf42b8f92.json` has `agent_status=error`. Full logs contain header actions only and no grid/save action; no ERP voucher/output was produced.
- A source-grounded `2026-10-11` correction applied only to a deep-copied invoice makes `_evaluate_rule()` return `수신완료/ok` and match #259. Production still has the original error/date. Recent regular #258 (KT), #256 (AhnLab), and #255 (SecurePoint) have valid persisted dates. No source/DB/ERP/mail change has been made during this diagnosis.
- Approved repair: v1.0.248 now parses complete month/day tokens with number boundaries and calendar validation, skips invalid metadata to examine the original PDF, and checks nonempty regular metadata before registration. All 12 regression tests passed locally and on the server. #259 raw/nested dates were repaired atomically from the PDF while still in its old pre-save error state; its generated payload date is 2026-10-11, and the current due report matches #259 as `수신완료/ok`.
- Source/database backups and proofs: `C:\ERP_DB\deploy_backups\20261012_143246_v1.0.248_invoice_date`. Initial deployed erp_runner SHA-256 `e0ff58820e0a59f35e9bcdc391e4493ae72e93cafa71f73c34ea2a2cc5cc740f`; invoice_db `a4bb9fec4c6d8dd146d5c80656984b8b38841d5a1cc97697b39d854e6cdd555a`. Health is 200/v1.0.248.
- The selected 243 Agent has no heartbeat after 10:34:13. A fresh-v1.0.248 wait timed out without submitting anything; saved RDP connection was attempted but did not establish a usable desktop/Agent session. After the user chose 243, one durable normal retry job `d91c7b9c-958f-4c17-8ff5-33e6fa4aeff1` was queued at 14:59 KST; audit `invoice_259_recovery_job.json` in the backup directory. It has not yet been confirmed as claimed/saved/printed.

## I-051 - Isolated Agent self-update still reset the Desktop repository (2026-10-12, fixed)

- Actual repeated source/test reverts came from `_run_self_update()` invoking packaged `setup.ps1` without an install-root override. That installer hard-coded the Desktop project path and recursively removed `web_v1` and `manager_server`, even when the initiating Agent ran from an isolated folder. This also recreated the old source-based launcher/startup.
- Self-update now passes `ACCOUNTING_WEB_INSTALL_ROOT=str(PROJECT_ROOT)` only in the child's environment. Installer uses that root, resolves it absolutely, and checks cleanup children; manual default is preserved. Three mock/native-PowerShell tests passed locally and on the server; full installer PowerShell syntax parsing passed.
- Final app source hash `be9f3732cfa4bd304e1ea99f8fa716e27f85c900a9a4db7de3aa31ab14e3769e`; Agent hash `3bac7d54c377b87203b892f8c53480aa26e1c20162454095361327a28a07c55f`; final bundle `124795088411410c8a3f5267ef6feef963d68542cf84123f3b30eca089a196e1`. Local runtime, current-user startup, URL protocol, and manual launcher are pinned to `%LOCALAPPDATA%\AccountingWebAgent\1.0.248`.
- Restored modified modules/tests from the verified stage and restored only the initially clean coordinate test the old updater deleted. Other pre-existing worktree changes/deletions were preserved. Final Graphify update succeeded with 1,541 nodes / 4,047 edges / 106 communities after one earlier smaller-graph overwrite refusal; no force update was used.

Updated: 2026-08-25

## I-001 — backend static frontend dependency was missing — resolved

- Symptom: tracked `web_v1/frontend/*` files were deleted in the worktree while `app.py` served that directory.
- Resolution: restored HEAD-identical static files, verified later `index.html` from fix210, and verified later `app.js` from fix214.
- Check: JavaScript syntax and DOM-reference audit passed; all required frontend files exist.

## I-002 — required setup EXE was missing — resolved

- Symptom: `AccountingWebRequiredSetup.cs/.exe` were deleted, causing the installer endpoint to return 404.
- Resolution: restored Git HEAD content; all audited preserved copies were byte-identical.
- Check: restored hashes match Git HEAD.

## I-003 — Zoom module was untracked — resolved

- Symptom: `mail_collector.py` imported `web_v1/backend/zoom_billing.py`, but the module was not tracked.
- Resolution: retained the current 10,279-byte file; SHA-256 `96945EDBEEA011150B7D9CAD32F75979B345E4D5BE55AC561F78C67E6D5A3397` matches recent preserved candidates.
- Check: Python compilation passed with the importing mail/backend modules.

## I-004 — Graphify corpus was polluted — resolved

- Symptom: the prior report analyzed 2,418 files, including historical `_codex_*` and release/stage/check copies.
- Resolution: added `.graphifyignore`, preserved the old graph under an ignored local backup directory, and regenerated the tracked outputs.
- Check: 64 files, 1,458 nodes, 4,187 edges, 32 communities, and zero historical source-path hits.

## I-005 — patch tool limitation — contained

- Symptom: the patch tool repeatedly hung while adding or updating Markdown in this Windows workspace.
- Workaround: after confirming repeated failure, state/documentation files were written with explicit UTF-8 paths through PowerShell. Runtime source code was not edited through this workaround.

## I-006 — deployment E2E boundary — partially resolved

- Live verified: FastAPI restart and `/health`, Agent bundle update, Agent claims, Excel report generation/upload, output-set creation, Pyeongtaek printing, and Windows spooler submission.
- Still not rerun: installer download and ERP GUI entry. ERP was intentionally excluded to avoid duplicating completed accounting work.
- Next safe check: installer response plus a controlled non-production ERP case.

## I-007 — origin/main advanced concurrently — isolated safely

- Symptom: push to main was rejected because the remote advanced from the local base to `c20a96c`.
- Remote scope: new `excel_voucher_web`, extensive manager-side fixes, and overlapping AGENTS/Graphify outputs.
- Containment: no force push, no automatic dirty-worktree rebase, and no user changes stashed or overwritten. The focused commit is published on `codex/reconcile-state-20260812`.
- Next check: compare product ownership and graph scope before cherry-picking or merging into main.

## I-008 — WEHAGO saved the surrounding web page — resolved

- Symptom: the operating server produced a 156,339-byte Chrome/Skia PDF containing WEHAGO status controls instead of the tax invoice alone.
- Expected reference: a 169,651-byte, one-page Developer Express PDF containing only the invoice.
- Resolution: browser-PDF fallback is rejected; only the Duzon native print path can become canonical.

## I-009 — WEHAGO native print/save timing and UI handling — resolved

- The print runtime was killed before its delayed preview appeared; retries now keep it alive and wait longer.
- Preview detection recursively scanned unrelated Chrome UI and missed the already-open title; detection is now title-only.
- The PDF button opens Save As directly on the installed runtime; the obsolete second print click is skipped when that dialog exists.
- Save As now receives the final path with synchronous `WM_SETTEXT` and confirms Save with synchronous `BM_CLICK`.
- Verification: 12 WEHAGO unit tests pass. Production retry job `0f382cd4-db29-4225-980f-0f0930c22aa0` finished with zero failures. The server-created PDF is 169,685 bytes, Developer Express v15.1.7, one page, and is visually equivalent to the manual normal PDF.

## I-010 — cash-disbursement author used Agent login fragment — resolved

- Symptom: `#206` and `#207` displayed `작성자 reum` instead of `작성자 구름`.
- Root cause: one-click frontend payload hard-coded `processor: "WEB v1.0"`; server fallback derived `reum` from Agent ID `reum-reum`, which does not match auth user ID `reum0009`.
- Operational repair: set both invoice processors/authors to `구름`, preserve prior PDFs as `pre_regen` backups, regenerate through the connected user-PC Agent, save individual PDFs, and print only the two corrected cash-disbursement documents.
- Verification: both PDFs are one-page A4, extracted text contains `작성자 구름` and no `reum`, visual renders are clean, and print job `3ef76859-c824-421d-96fa-4ecb493e6d3f` reports `2/2` Windows spooler submissions.
- Permanent resolution: authenticated WEB user identity is resolved to a canonical display name on the server; unique legacy prefixes remain supported, while Agent/machine IDs cannot become authors. The fix is deployed on 121 and the focused regression tests pass.

## I-011 — duplicate 12:00 regular-due status messages — guard deployed, observation pending

- Symptom: a correct `[정상]` message arrived around 12:00:10, followed by a stale `[누락]` message around 12:00:25 with old counts and a loopback history URL.
- Evidence: the valid sender reported the current `https://172.17.39.121:8080/regular-due-history` state from PID 11160 on `WIN-2H29RFPBUMN`; the stale copy used `http://127.0.0.1:8080/regular-due-history` and obsolete waiting/completion data.
- Fix deployed: regular-due alert sending requires explicit enablement and canonical hostname `WIN-2H29RFPBUMN`; wrong-host/default-disabled/enabled-host regression tests pass.
- Boundary: observe the next real 12:00 run and confirm exactly one message.

## I-012 — first corrected-source deployment reported a false test failure — resolved and deployed

- Symptom: 121 returned `ok=false` with `test_login_binds_user_to_agent (...) ... ok` as the error text.
- Root cause: Python `unittest -v` writes normal progress to stderr, and PowerShell with `ErrorActionPreference=Stop` converted that stream into a terminating native-command error.
- Resolution: compile/tests now run through `cmd.exe /d /c ... 2>&1`; `$LASTEXITCODE` is the only success criterion. The first attempt restored all five backed-up source files before touching the backend process.
- Final state: the corrected deploy completed at `2026-08-21T09:54:20`; six focused tests, import, database initialization, restart, and health all passed.

## I-013 — historical author variants on four rows — resolved

- Corrected: `#176=구름`, `#179=구름`, `#180=김기창`, and `#205=현시훈`; old reports were copied to `C:\ERP_DB\backups\document_actor_repair_20260821_095421`.
- `#205` retained its existing ERP error and ERP was not rerun. The repair print queue verified four submissions.
- Already-correct `#206` and `#207` remained `구름` and were excluded from duplicate repair printing.

## I-014 — cash-disbursement PDF was undersized; required direction clarified — resolved

- Symptom: the form was small because the Excel print area included unused rows 21–42. An interim correction changed the document to landscape, but the user clarified that the required physical direction is portrait.
- Root cause: `PrintArea = "$A$1:$R$42"` included 22 blank rows although the form ends at row 20. Landscape was an incorrect requirement assumption, not the desired final output.
- Resolution: restore portrait A4 (`1`), keep corrected print area `$A$1:$R$20`, deploy to 121, and let both generation Agents update.
- Verification: final `#176`, `#179`, and `#180` PDFs are each one `595.20 x 841.68` portrait page and preserve authors `구름`, `구름`, and `김기창` without Agent-ID text.
- The interim landscape output job `ab3d3fc6-8351-4586-9e91-2a0c9e206452` was superseded. Final portrait regeneration completed with `print_skipped=true`; no additional paper was submitted.

## I-015 — backend deployment process/health detection was too broad — resolved in deployment tooling

- A stale listener PID and loopback HTTPS health request caused false deployment failures even while Uvicorn was starting correctly.
- Deployment now targets only Python processes whose command line matches `-m web_v1.backend`, checks `https://172.17.39.121:8080/health`, and accepts the Uvicorn startup log only as a bounded fallback.
- The final portrait deployment restarted the backend to PID `7360` and returned healthy version `1.0.228`.

## I-016 - same-server orphan workers caused duplicate noon mail - resolved, observation pending

- Symptom: the stale 12:00 message continued after the canonical-host guard was deployed.
- Evidence: the message source identified sender PID `3836` on `WIN-2H29RFPBUMN` and a loopback history URL. The server had both `127.0.0.1:8080` and `0.0.0.0:8080` listeners.
- Root cause: old multiprocessing workers survived their parent backends and retained inherited listener handles. PID `3836` referenced dead parent `1696`; PID `3748` referenced dead parent `10128`. An obsolete Common Startup link targeted the system-profile project copy.
- Resolution: stop both orphan workers, move the obsolete link into a recoverable backup, create one canonical startup link, and require a cross-process file lock before the regular-due scheduler starts.
- Verification: final exact-source deployment `2026-08-24T08:47:59` passed six focused tests and import/health checks. Backend PID `9940` is the sole port-8080 listener, owns `C:\ERP_DB\regular_due_sender.lock`, and reports `scheduler_started=true` plus `process_lock_acquired=true`.
- Boundary: no test email was sent; the next real 12:00 delivery must contain exactly one message.

## I-017 - Zoom #212 repeatedly failed during Excel PDF export - resolved and live-verified

- Symptom: Zoom `#212` remained waiting while a new expense-report job failed about every minute; Etech `#213` had already completed independently.
- Root cause: the target PC's active Excel printer driver rejected `PageSetup.PaperSize = 9` with COM error `-2146827284`. The exception aborted export before the missing cash-disbursement PDF could be uploaded.
- Resolution: isolate page setup, tolerate the paper-size setter failure, preserve portrait/print-area/fit settings, normalize non-A4 output to exact portrait A4 with PyMuPDF, and throttle automatic retries to 600 seconds.
- Deployment: the first attempt safely rolled back because PowerShell treated normal `unittest -v` stderr as a terminating error. The corrected deployment passed all 11 tests, restarted the sole backend from PID `9940` to `7484`, retained the regular-due process lock, and updated Agent `DESKTOP-55LQ6BN-TEST` to bundle hash `5c25d508c1471269ad3230704e860a979ec2c89c897b2c94cca228ce26ffa536`.
- Verification: generation job `5064f4ad-67e8-48c3-82d3-9918e03c5f62` completed; the PDF is one exact `595.28 x 841.89` portrait-A4 page with clean rendering. Output job `2477e07e-9807-4464-b091-330910d4302c` submitted the billing PDF and report once each to the Pyeongtaek printer and returned `2/2` success with two spooler confirmations. Invoice `#212` is complete.

## I-018 - Gemini SDK failed TLS on the first production deployment - resolved

- Symptom: the first Gemini 3.7 deployment reached its SDK model check but failed with `CERTIFICATE_VERIFY_FAILED: unable to get local issuer certificate` on the operating server.
- Containment: the deployment script restored all changed source/environment files and restarted the prior healthy backend as PID `7740`; backup `C:\ERP_DB\backups\gemini37_20260824_114141` remains available.
- Root cause: the production network's certificate chain is trusted by Windows but was not available through the SDK's default Python CA path.
- Resolution: create a `truststore.SSLContext` and pass it as the `google-genai` client's HTTP verification context. Certificate verification remains enabled.
- Final verification: deployment backup `C:\ERP_DB\backups\gemini37_20260824_115520`; 13 tests passed; SDK lookup returned `models/gemini-3.7-flash`; live JSON generation succeeded; backend PID/listener `8568` passed HTTPS health and owns the regular-due process lock.
- Graph boundary: `graphify update .` was run after code changes, but Graphify refused the unexpectedly smaller regeneration. Do not force it; rebuild from a clean, reconciled source tree before replacing tracked graph outputs.

## I-019 - Korean PDF filenames blocked the new Gemini file upload - resolved and deployed

- Symptom: read-only comparison of invoices `#159`, `#207`, and `#208` failed before generation with `UnicodeEncodeError: 'ascii' codec can't encode characters` in the SDK/httpx multipart header builder.
- Root cause: `_ai_parse` passes the original Korean Windows path directly to `client.files.upload`; the maintained SDK uses that filename in an ASCII-constrained HTTP header.
- Fix: copy the unchanged PDF bytes to temporary `tax_invoice.pdf` and `quote.pdf` paths, upload those copies, and retain remote-file deletion plus client cleanup in `finally`.
- Regression coverage: success and forced-generation-failure tests verify ASCII upload names, exact copied bytes, local temporary-file cleanup, remote Gemini-file deletion, and client closure.
- Retry containment: SDK defaults could retry five times per call, and the first live verifier wrapped that with three more attempts. The production client now limits each request to 60 seconds and two total SDK attempts; the verifier uses the production function once.
- Comparison boundary: the new key received 404 for `gemini-2.5-flash` because it is unavailable to new users. Historical stored results are the only 2.5-era baseline; `#207` has subsequent manual edits.
- Deployment: backup `C:\ERP_DB\backups\gemini_filename_fix_20260824_135253`; 14 tests passed; Korean-named `#208` completed one read-only `_ai_parse` call through `gemini-3.7-flash`; temp cleanup passed; invoice state remained unchanged for status, processor, analysis source/model, and items; backend PID `6568` is healthy and owns the sole listener/scheduler lock.
- Final availability check: `https://172.17.39.121:8080/health` returned `ok=true` and the production UI rendered in Chrome. The same port intentionally closes plaintext HTTP requests because TLS is enabled.

## I-020 - PowerPoint COM could render but could not save a new presentation - contained

- Symptom: both the full draft and a one-slide blank test failed at `Presentation.SaveAs` and `SaveCopyAs` with the same generic PowerPoint save error, including when the destination was an ASCII path under `%TEMP%`.
- Isolation: the failure reproduced without screenshots, notes, Korean filenames, or project content, so it was not a deck-layout or source-data defect.
- Containment: generate the `.pptx` with installed `python-pptx 1.0.2`, reopen it programmatically, and use PowerPoint COM only to open the existing file and export every slide to PNG.
- Verification: final deck opens as 14 slides, all 14 speaker-note source blocks are present, PowerPoint exported 14 PNGs at 1600x900, and each slide was visually inspected. The skill-provided overflow test was unavailable because `numpy` is not installed; PowerPoint rendering and full-size inspection were used as the layout acceptance check.

## I-021 - executive PPT v0.1 reused browser chrome and overemphasized errors - resolved in v0.2

- Symptom: slide titles wrapped, reused screenshots exposed Chrome tabs/bookmarks, and error/retry material displaced the executive value story.
- Resolution: capture clean content-only mail/history/quote views, remove operational error slides, add actual ERP/output documents, and rebuild around business impact and simplified work.
- Layout acceptance: all 12 title boxes contain no newline and render on one line in PowerPoint at 1600x900. Every slide was checked full size and in `output/system_overview_ppt_v02/renders/montage.png`.
- Artifact acceptance: `python-pptx` reopened 12 slides, all notes contain `[Sources]`, the package is a valid PPTX ZIP, and PowerPoint reopened it with 12 slides.

## I-022 - v0.2 counted unattended automation time as operator labor - resolved in v0.3

- Symptom: post-adoption time used five minutes for regular and eight minutes for purchase, overstating operator occupancy and understating time saved.
- Correction: use one minute per case for click/result confirmation and exclude automation waiting time. Annual volume is regular 240 plus purchase 250.
- Result: 225.8 hours before, 8.2 hours after, 217.7 hours saved; 96.4% reduction. At the 2026 minimum wage of KRW 10,320/hour, direct labor is KRW 2,246,320/year.
- ROI correction: external rebuild and outsourced-maintenance ranges are no longer presented as actual system costs; they remain appendix references only.
- Verification: 13-slide PPTX reopened programmatically and in PowerPoint, all source notes are present, all title boxes contain no newline, and all 13 slides rendered at 1600x900 for visual QA.

## I-023 - v0.3 duplicated impact metrics and used sentence-length titles - resolved in v0.4

- Symptom: slide 3 repeated annual time and wage figures already explained later, while multiple slide titles read like full conclusions rather than section/function names.
- Resolution: merge the summary and system-flow slides into a metric-free `원클릭 회계처리` slide, shorten all titles, and reduce the deck from 13 to 12 slides.
- Verification: the final PPTX is a valid ZIP, contains 12 slides and 12 source-note blocks, every title has no newline, PowerPoint reopened all 12 slides, and the full deck rendered cleanly at 1600x900.

## I-024 - invoice #209 reports error after blind vendor selection and failed PDF output - diagnosed

- Scope: production was read only; no ERP retry, state mutation, or source-code change was performed.
- Data: invoice `#209` is a P3 Compuzone purchase for KRW 2,649,360. XML supplier business number is `106-81-83458`; the four-row ERP payload ends with `가지급금(업체)`.
- Management evidence: both runs used `106-81-83458`, but rows 3 and 4 logged `vendor popup already opened`, deliberately skipped reopening/refocusing the row relation field, and then ran a fixed `Tab 4 / Down 5 / Up 1 / Tab 3 / Enter 2` sequence. The function returns `True` and logs completion without reading the selected vendor back from ERP. This explains how the intended query can be correct while the visible management value is wrong.
- Misleading log: `3행 사업자번호` received `대승정밀(주)-김제P3`; this is the buyer-site query used by the VAT row, not the fourth-row Compuzone vendor value. The label makes the sequence easy to misread.
- Terminal failure: jobs `d9cc4929-8e37-420c-9f35-09991cd3e310` and `f5f0b54e-441f-48d7-91c2-2718ed102f4c` both sent Ctrl+S, timed out waiting for `rdviewer_u.exe`, timed out waiting for the print dialog, and then failed because the expected ERP PDF did not exist.
- Error propagation defect: the save/print helper treats viewer/dialog timeouts as non-fatal and logs coordinate-form completion; only the backend missing-file check later raises `ERP 전표 PDF 자동 저장 실패`.
- Duplicate risk: Ctrl+S was sent in both failed attempts, so one or two ERP vouchers may already exist even though the web job is marked error. Check K-System before any retry.
- Performance evidence: purchase tasks do not receive the regular-auto management timing profile, and full menu/header verification remains enabled. The flow spends time verifying menu/company/unit/date while the critical selected-vendor and print-output states are not verified at their source.

## I-025 - local Agent self-update reverted the in-progress #209 fix - contained

- Symptom: while the purchase ERP fix was being edited, the source files reverted exactly to their pre-change hashes and `web_v1/test_purchase_gemini_sdk.py` disappeared.
- Root cause: local PID `20356` was the live `pythonw.exe ... web_v1\agent\erp_agent.py --server https://172.17.39.121:8080 --insecure`; its self-updater downloaded the still-old production bundle over the shared worktree.
- Containment: verify the exact command line, stop only PID `20356`, reapply the patches, and restore the deleted Gemini test mechanically from `tmp/gemini_filename_fix_worktree`. Its restored SHA-256 is `8AD0F6A02CE08F2D1B382A8978A67DE85DC75C1EB88A6374D9145854D49EDFEE`.
- Boundary: do not restart this Agent against the old production bundle. Deploy `1.0.229` first, then restart it and verify the downloaded bundle hash.

## I-026 - #209 vendor and output defects corrected and deployed

- Vendor repair: stale popup reuse and the fixed `Tab 4 / Down 5 / Up 1 / Tab 3 / Enter 2` sequence were removed. Each row now opens its own popup and accepts only an exact 10-digit business-number result.
- Output repair: viewer, print-dialog, and PDF-save timeouts now fail immediately. Any failure after Ctrl+S carries `[ERP_SAVE_CONFIRM_REQUIRED]`, and the API returns HTTP 409 on direct retry until an explicit error-to-waiting transition clears the guard.
- Performance repair: purchase tasks receive a dedicated ordinary-PC fast profile; `regular_auto` and its 243-PC timing remain unchanged.
- Verification: all changed Python modules compile; `python -m unittest discover -s web_v1 -p 'test*.py' -v` passes 11 tests; Graphify rebuilt successfully to 1,405 nodes, 3,875 edges, and 48 communities.
- Deployment: operating-server backup `C:\ERP_DB\backups\erp_purchase_fix_20260826_110738`; backend PID/listener `3948`; version `1.0.229`; scheduler and process lock active. Local Agent PID `21168` reports ready and matches server bundle hash `df297cc0601d8b314205d8367bb7446d7f706eef19b7cd6a7975b690fd9084d7`.
- Remaining risk: static tests cannot prove how the live K-System popup exposes result cells through UI Automation. First safe new purchase use must be observed, and invoice #209 must not be retried until the earlier save attempts are checked inside K-System.

## I-027 - WinRM credential was stale during 1.0.229 deployment - RDP transport succeeded

- Symptom: port 5985 was reachable, but the password currently served by `http://172.17.39.121/pass.txt` was rejected by WinRM. External port 8080 also appeared unavailable before deployment.
- Recovery path: connect through the saved administrator RDP endpoint on port 6389, run a short typed PowerShell bootstrap, download hash-pinned payload files from the temporary development-PC transport, and execute the backup/rollback deployment script on the server.
- Verification: seven production targets matched their expected old hashes before replacement; 11 server tests passed; the backend moved from PID `6568` to `3948`; external HTTPS health/version, single listener, regular-due lock, Agent heartbeat, setup readiness, and exact server/local bundle-hash equality all passed.
- Cleanup: the temporary HTTP transport and RDP client were stopped after verification. No ERP job or invoice state was changed during deployment.

## I-028 - 1.0.229 purchase fast profile invalidated the K-System header/UIA flow - diagnosed

- Symptom: invoice `#209` job `0be1a41e-5d97-4950-8454-e69fc8947972` failed three seconds after the `회계일` coordinate click with COM/UIA error `-2147220991` (`이벤트에서 가입자를 불러낼 수 없습니다`). The operator reported that K-System itself closed during the date entry.
- Retry evidence: job `f7e66896-2ec1-4746-b7fc-c427b659637f` opened a new K-System PID and passed header/grid entry, but every later `main_win.rectangle()`/popup scan saw the same disconnected UIA state. Cached coordinates allowed the flow to continue until exact-vendor popup selection failed; Ctrl+S was not reached in either post-deployment job.
- Regression source: 1.0.229 adds the purchase-only `ERP_FAST_INPUT=1` and `ERP_FAST_FIELD_VERIFY=1` defaults. They set global PyAutoGUI pause to `0.01`, shorten paste waits, and skip verification for critical coordinate-entered fields including 회계일.
- Baseline: the pre-deployment `#208` job verified 전표관리단위 and 회계일 successfully with the conservative path. Earlier `#209` attempts also verified 회계일 before reaching management and Ctrl+S.
- Boundary: the development-PC Agent at `172.17.30.13` had no claimed ERP task; both failing jobs ran on `송명학-송명학` at `172.17.30.15`. Local Windows event logs therefore cannot identify the remote K-System crash process.
- Containment: do not retry #209. The older 08:39 attempt already issued Ctrl+S, so K-System must be checked for an existing voucher before any future run.

## I-029 - purchase header/UIA regression corrected and deployed in 1.0.230

- Root cause: the 1.0.229 purchase profile combined `ERP_FAST_INPUT=1` and `ERP_FAST_FIELD_VERIFY=1`, reducing global key pacing and removing read-back at the exact header transitions where K-System can recreate or disconnect its UIA provider.
- Repair: interactive purchase tasks now force stable input and mandatory critical-field verification. The automation reconnects to the active K-System process/window after header transitions; failure to reconnect or read back a required value stops before management-grid work and before Ctrl+S.
- Regression coverage: 10 purchase runtime-safety tests plus the three Gemini upload tests pass; changed Python files compile and `git diff --check` is clean.
- Deployment: production backup `C:\ERP_DB\backups\erp_header_stability_20260826_120208`; version `1.0.230`; backend/listener PID `8268`; scheduler and process lock active; exact bundle hash `5eae04b11a38dcdcdd5741d11c29f7d5df5f878508761d05fef657d9141fd1e2`.
- Live setup verification: local Agent PID `26008` is connected from `172.17.30.13`, reports current/latest `1.0.230`, and matches the production bundle hash. No ERP task was run as a deployment test.
- Remaining acceptance risk: #209 still requires a manual K-System saved-voucher check because an earlier pre-fix attempt sent Ctrl+S. The next genuinely safe new purchase case should be observed for live header read-back and exact vendor result exposure.

## I-030 - local Agent self-update overwrote the in-progress 1.0.230 worktree - contained

- Symptom: while 1.0.230 was being prepared, the local Agent noticed that production still served 1.0.229 and restored the shared Agent bundle, including deleting an unbundled test file.
- Containment: identify the exact `pythonw.exe ... web_v1\agent\erp_agent.py` command line, stop only that Agent, restore the test mechanically from the verified worktree backup, reapply the source patch, and rerun all checks.
- Prevention: keep the editable-worktree Agent stopped whenever local and production bundle hashes intentionally differ. Restart it only after deployment and confirm version/hash equality through `/api/setup/status`.

## I-031 - exact UIA vendor selection introduced in 1.0.229 cannot see K-System results - resolved in 1.0.231

- Symptom: #209 repeatedly opened the vendor popup but logged `정확히 일치하는 사업자번호 검색결과 없음`; the operator saw the management popup close without a usable value.
- Root cause: 1.0.229 replaced the established default-focus keyboard contract with `popup.set_focus()`, an inferred search-Edit click, and an exact UIA result scan. Live inspection showed the popup exposes search Edit `textBox1` and button `btnServerSearch`, but exposes no result grid rows/cells at all. Moving focus also prevents the business number from reaching the already-focused search box.
- Direct proof: manually entering `106-81-83458` displayed the single Compuzone row; copying the visible business-number cell returned the exact value, and double-clicking it populated `컴퓨존`. The failed code path still could not discover that visible row through UIA.
- Repair: remove all search-Edit click/filter/result-cell functions and restore the existing sequence `Ctrl+A`, business-number paste, `Tab 4`, `Down 5`, `Up 1`, `Tab 3`, `Enter 2`. Keep stale-popup closing, stable header read-back, UIA reconnection, and post-save retry guard. Remove purchase fast-management timings only; retain fast navigation.
- Safe direct verification: invoice #209 ran through the real ERP input function with `_save_and_open_print_dialog()` replaced in memory by a hard `[DIRECT_STOP_BEFORE_SAVE]` exception. Rows 1, 3, and 4 completed; row 4 visibly showed `컴퓨존`. No Ctrl+S was sent, and PID `27684` was closed unsaved.
- Deployment: first 1.0.231 attempt auto-rolled back because the cold regular-due status endpoint exceeded a 15-second verification timeout. A direct call completed normally in 11 seconds; the deployment check was raised to 60 seconds and the second attempt succeeded. Production backup `C:\ERP_DB\backups\erp_vendor_restore_20260826_133229`, backend/listener PID `6160`, server tests `13`, scheduler/lock healthy.
- Agent acceptance: local Agent PID `9688` reports current/server version 1.0.231, `ready=true`, and matching hash `1ce3dbf32a0e363016cf0be9a8a10ace243ef36594db215815568449ea4697e9`. The temporary direct-test UI dump was moved out of the hashed source tree and preserved under `tmp/`.

## I-032 - intermittent purchase vendor failures persisted after keys were restored - resolved in 1.0.232

- Evidence: the latest #209 job failed before save at the VAT-row popup-open step. The latest #211 job sent vendor sequences successfully but later reached Ctrl+S and failed output, so it remains a manual-confirmation case and was not replayed.
- Primary defect: `_input_vendor_by_business_no_keyboard` returned success after key transmission without checking the selected management value. The outer row retry covered `plan == ["vendor"]` only, so a VAT-row popup failure was immediately terminal.
- Timing/state defects: management double-clicks used a fixed 0.05 seconds, popup keys used 0.08 seconds, the form trusted the ambient clipboard after ERP startup, and a surviving unsaved ERP instance could be reused by a subsequent run.
- Repair: use configurable slower click/key intervals, retry vendor selection inside the shared function, wait for popup closure, and read the visible management Edit value through UIA without clicking it. Rebuild the grid clipboard from task rows, force a fresh purchase ERP session, and allow three seconds for the purchase entry screen.
- Live proof: two consecutive fresh-session #209 runs reported four clipboard rows and verified `컴퓨존` for rows 1, 3, and 4. The in-memory harness replaced the save call with `[DIRECT_STOP_BEFORE_SAVE]`; neither run sent Ctrl+S.
- Deployment: 13 server tests passed; production backup `C:\ERP_DB\backups\erp_vendor_state_20260826_141624`; backend/listener PID `3976`; version `1.0.232`; scheduler and lock healthy; server and local Agent hash `22cab9b29207b627bcd751e435e37fa1237ec52a64fe11e28a81918239685d4e`; local Agent PID `25036` is ready.
- Remaining safety boundary: inspect K-System before resetting #209 or #211 because older runs may have saved vouchers. Use the next new purchase case for full save/output acceptance.

## I-033 - 송명학 PC fixed coordinates differ despite equal resolution - resolved in 1.0.233

- Evidence: 송명학 Agent reports primary `DISPLAY1` at 1920x1080/125% and ERP `DISPLAY2` at 1920x1080/100% with virtual bounds `(-1920,-106)-(0,974)`. Previous #209 logs used maximized ERP bounds `(-1920,-106)-(0,926)` and absolute management clicks derived directly from that outer rectangle.
- Root cause: fixed points were anchored to the mutable outer window rectangle. Mixed-DPI extended desktops, taskbars, RDP reconnects, and DWM frame bounds can keep resolution constant while changing the physical screen origin by several pixels.
- Repair: re-enumerate the target monitor for each maximize phase, use its `rcWork` as the canonical canvas, record outer/client/work diagnostics, and calibrate form points from the live `cboAccUnit` center with a bounded 40-pixel correction.
- Verification/deployment: three geometry/wiring tests passed locally and on the server. Version 1.0.233 backup `C:\ERP_DB\backups\erp_coord_fix_20260826_153351`; exact bundle hash `50beb2aa9f3693a547556f7ea8c1fa480373a5119e186dbf62f84a29540b85a2`.

## I-034 - progress HTTP timeout blocked and failed ERP input - resolved in 1.0.234

- Evidence: prior #209 ended with `HTTPSConnectionPool(... Read timed out, read timeout=10)` propagated as `FORM-XY` failure. The 1.0.233 acceptance run stopped updating immediately after `PID 3180` and did not heartbeat again while the job remained ERP-running.
- Root cause: every logger message executed `_post(.../event)` synchronously on the same thread that drives K-System. A slow telemetry request therefore added up to ten seconds per log and its exception could escape into the ERP form logic.
- Repair: `_ProgressEventDispatcher` sends progress through a bounded daemon queue with a two-second network timeout. Submit is non-blocking, overflow keeps the newest event, network exceptions stay local, and queued progress is discarded before the authoritative completion/error POST.
- Regression coverage: slow HTTP, failed HTTP, late-progress rejection, two coordinate geometry cases, and runtime wiring all pass (6 tests). Production backup `C:\ERP_DB\backups\erp_coord_fix_20260826_154936`; version 1.0.234; backend PID `7508`; exact bundle hash `3fb9dfba25ec68add2c58ae5cbb39e5e398d1dc3739646ca5d715e51530bc71f`.
- Live containment: #209 remains `ERP대기` with no ERP voucher PDF. Its old 1.0.233 Agent task is still claimed and the remote PC exposes no management/RDP port. Do not enqueue another task until the old Agent/K-System process is ended and K-System is checked for an existing voucher.

## I-035 - 1.0.236 applied an account-unit displacement to every form click - rolled back

- Symptom: Song's #209 retry passed account-unit selection but clicked outside the accounting-date input and failed with `expected=2026-08-18, actual=회계일`.
- Root cause: calibration accepted an anonymous 166x28 ComboBox at X offset `-76` and assigned that value to `form_coord_offset_x`; `_form_point()` then added `-76` to every later coordinate. The date point moved from relative X `375` to `299`, which selected the static date label. Slip-unit success did not make the global-offset assumption valid because its input area was wider.
- Safety result: job `a45c2217-c7aa-4c78-91e9-57e915bc65e6` failed before grid entry and before Ctrl+S. No new ERP voucher PDF or output set was produced.
- Rollback: production and Song Agent are back on 1.0.235/hash `1900baa462be33af637905dec64e5c3d4ef64afa361f1d26532996b5f15e4674`; server tests `8/8`, health, single 8080 listener, and Agent readiness passed. Production backend PID is `7064`.
- Prevention boundary: do not reintroduce anonymous-anchor global calibration. The next repair must isolate live positioning to the account-unit selector, preserve all other coordinates, reject labels during value verification, and use moderate action/read-back pacing.

## I-036 - SmartBill PDFs looked like screen captures because portrait `print_page()` kept the preview whitespace - resolved

- Symptom: the saved PDF contained the correct invoice and extractable text, but the invoice occupied only roughly `y=55..350` on a portrait `612x792` page, leaving more than half the page blank.
- Root cause: SmartBill's official invoice is wide, while Selenium `driver.print_page()` emits portrait A4 by default. The crawler reached the correct `prt_prev.aspx` print view but did not normalize that layout.
- Repair: `_normalize_smartbill_pdf_layout()` unions visible text, drawing, and image bounds, adds six points of source padding, and places the clipped vector page into a landscape A4 target with a 24-point margin. Failure keeps the untouched source PDF.
- Verification: two unit tests passed; `#216/#217/#218` each became `842x595` with 132-134 extractable words. Visual QA showed only the electronic tax invoice, seals, table, and legal note—no browser chrome, ads, menus, or blank lower half.
- Deployment: source/download/output-set backups under `C:\ERP_DB\deploy_backups\20260831_smartbill_pdf_layout`; source hash `C556B4ADF9DE3408BA2E491755AD96B60677F1F002A0D490E76F3275FFD36207`; backend listener PID `5872`; HTTPS `200`.
- Graph maintenance: `graphify update .` refused a non-force overwrite at 1,430 new nodes versus 1,440 existing nodes. Preserve the current graph until missing chunks are recovered or an explicit force rebuild is approved.

## I-037 - SmartBill print-button check allowed unapproved invoices - resolved

- Symptom: invoices `#216/#217/#218` had valid-looking PDFs and completed ERP records, but the SmartBill document page still showed `수신 미승인`.
- Root cause: `_handle_approval()` returned success whenever an `인쇄` button was visible. SmartBill renders that button even with hidden `hdndtistatus=I`; its print JavaScript merely prompts for approval. The crawler's generic text/alert handling could dismiss that prompt and proceed to the print preview without committing receipt approval.
- DOM proof: the real controls are images `btnApprove02` and `btnApprove01`, both calling `fnApprove2_click('APPROVE')`. That opens `/xDti/common/popup/n_mem_Approve_layer.aspx`; the real confirmation button calls `fnConfirmClick('APPROVE')`, which invokes the synchronous status-change request and updates the parent status to `C`.
- Repair: select only those exact controls, process only the exact approval iframe action, require and re-check the canonical `I -> C` transition, close the success modal without its OK-button side effects, and independently block the PDF form POST for missing/`I` state.
- Production proof: live runs logged `수신 상태값: I` then `수신승인 완료 상태값: C` for all three invoice IDs. Their ERP rows stayed `처리완료`; no ERP retry occurred. Refreshed PDF sizes are `89,885`, `90,007`, and `90,859` bytes, with identical download/output-set hashes and clean landscape-A4 renders.
- Deployment: backup `C:\ERP_DB\deploy_backups\20260831_smartbill_receipt_approval`; source hash `71400F60D9605B98AD3A9FA9C71EE05234D04FEF797504CD59EC84464645B703`; five tests and compilation pass; Graphify rebuilt to 1,452 nodes/3,931 edges/75 communities; backend PID `5736`, HTTPS `200`.

## I-038 - SmartBill PDFs were incorrectly cropped and enlarged to landscape - resolved

- Symptom: production PDFs contained only the occupied invoice bounds enlarged across landscape A4. They did not match Chrome's original portrait print with full page whitespace and print header/footer.
- Root cause: `_normalize_smartbill_pdf_layout()` was added under the incorrect assumption that the blank lower area was unwanted. It unioned visible content bounds and replaced the original page with a clipped landscape page.
- Repair: the normalization hook is now a strict no-op. Final save uses CDP `Page.printToPDF` at `8.27 x 11.69` inches, portrait, with background graphics plus date/title and URL/page-number templates.
- Deployment-path containment: the server Desktop contains two similar project copies. Runtime evidence showed the one-off runner imports `C:\Users\Administrator\Desktop\전표 자동화 프로그램_WEB_Version`; the first attempted copy targeted the non-operating directory and was stopped after the first validation exposed the old log marker. The non-operating copy was restored and the operating path was then deployed explicitly.
- Production proof: `#216/#217/#218` are one-page `595.92 x 841.92` portrait PDFs with title, SmartBill URL, and `1/1`; sizes are `152,890`, `153,339`, and `153,857` bytes. Each DB download hash equals its `02_*.pdf` output-set hash, and each DB row remains `처리완료`.
- Verification/deployment: five tests and compilation pass; backup `C:\ERP_DB\deploy_backups\20260831_smartbill_portrait_restore`; source hash `A0422B70BBF573A969CCAE17B720565EBDA9CA8D2AEF7B5AD13F39C04E7E6A13`; Graphify `1,455/3,936/76`; backend PID `10568`, HTTPS `200`.

## I-039 - SmartBill physical print dispatch verification (2026-08-31)

- Target resolution: Windows registered `평택 프린터 (172.16.10.172)` as `Normal` on port `172.16.10.172`; `김제 프린터` remained the default but was not selected.
- Dispatch proof: PDF24 Reader `/printTo` returned `0` for `#216`, `#217`, and `#218`; final target queue count was zero.

## I-040 - One deferred SmartBill mail filled the recent failure list - resolved

- Symptom: the dashboard failure group shows many `done 100%` purchase-mail collection rows with `실패 메일 1건 자동 재시도 대기`.
- Evidence: every listed one-minute job has `failed_count=0` and `deferred_count=1`. State contains only one failure key: Gmail UID `1087`, message ID `<6a8f9de5.5e3d45fe.65b1b.cc86SMTPIN_ADDED_MISSING@mx.google.com>`, dated `2026-08-27 11:15 KST`.
- Actual failure: 11th attempt ended `2026-08-31 06:38 KST` with `'charmap' codec can't encode characters in position 16-17`; 12-hour backoff schedules the next real attempt for `18:38 KST`. The collector merely records cooldown checks once per minute until then.
- Scope check: invoice `#219` completed ERP and two-file Pyeongtaek output; `#216/#217/#218` are separate processed message IDs. No evidence indicates multiple current invoice failures.
- Repair: `BaseTaxInvoiceHandler.process()` makes legacy stdout/stderr Unicode-safe with `backslashreplace`. Deferred event and completion text no longer contains `실패`, so the existing frontend classifier does not group successful cooldown checks as failures.
- Safety: production source, state, and SQLite DB were backed up at `C:\ERP_DB\deploy_backups\20260831_mail_retry_fix`. UID `1087` was fetched read-only first and checked for both exact-path and semantic duplicates before insertion. State clearing and IMAP read marking occurred only after invoice lookup succeeded.
- Live result: a transient SmartBill print-window closure was retried by the existing bounded retry path; the second fresh browser session succeeded. The invoice was inserted once as `#220`, with no semantic duplicate found.
- End-to-end proof: `#220` completed ERP input at 14:42, verified vendor management value `대신아이씨티(DS163)`, stored the ERP voucher PDF, and completed Pyeongtaek output job `2754a858-49b5-4311-bc65-14e6c3ea8641` with `2/2` Windows spooler submissions. Parent job `b4991887-08aa-4cc6-bf93-ad23728bd908` finished and sent the result email.
- Post-restart proof: consecutive automatic collector jobs report zero unread/new/failed/deferred items and finish with `구매 메일 수집 완료: 신규 대상 없음`; HTTPS health is `200`, version `1.0.237`.

## I-041 - 8080 disappeared while the backend task remained Running - resolved in 1.0.238

- Symptom: SSH and the server host were reachable, `AccountingWeb-Backend` reported `Running`, and Python PID `9720` remained alive, but no process listened on TCP 8080.
- Root cause evidence: at `2026-09-07 17:03:33`, asyncio's Windows `IocpProactor.accept()` raised `OSError [WinError 64]` and logged `Accept failed on a socket`. Mail collection continued every minute, preventing the `Start-Process -Wait` wrapper from returning and hiding the dead web listener from Task Scheduler.
- Recovery: wait for the current automatic collector to finish, end the wrapper, terminate only backend PIDs `9720` and `9304`, and rerun `AccountingWeb-Backend` from the verified active production root.
- Verification: `https://172.17.39.121:8080/health` returned HTTP `200` with `ok=true`, version `1.0.237`, production environment, and agent ERP mode.
- Prevention deployed: `AccountingWeb-Backend-Watchdog` runs as SYSTEM every minute, requires two consecutive HTTPS health failures, stops only the named task and exact `-m web_v1.backend` Python processes, restarts, and verifies HTTP 200. The external runner now pins the verified production root.
- Production proof: manual healthy-path execution returned `0`; the scheduled task reports `Ready` and last result `0`; `/health` returns v1.0.238 and the active listener PID command line matches `-m web_v1.backend`.

## I-042 - Song management-row retries could click the row below - resolved in 1.0.238

- Symptom: on Song's PC the relation popup intermittently opened for `가지급금(업체)` while the automation was processing the VAT row. The later wrong management value prevented voucher completion.
- Root cause: equal monitor model, resolution, and scale did not remove per-session ERP work-area and control timing differences. More importantly, management-summary recovery deliberately retried Y offsets `0, +4, +8, -4, -8`; on the slower Song session a late retry could cross the row boundary. Earlier form calibration could also propagate a detected account-unit vertical displacement to unrelated fields.
- Repair: `_erp_form_applied_offsets()` accepts only a trusted bounded X offset and always returns Y `0`. `_erp_management_summary_click_candidates()` preserves the exact management-row Y and changes only X. Existing default-focus vendor entry and the slower field-specific verification path remain intact.
- Verification: 6 focused tests, compilation, and production source invariants pass. Song heartbeat at `172.17.30.15` reports v1.0.238, exact production hash, and preflight success. No ERP replay was performed.

## I-043 - Local Agent updater reverted source edits - contained with isolated runtime

- Symptom: code patches in the editable worktree reverted within seconds while the local v1.0.237 Agent compared that dirty tree with the newer production bundle.
- Root cause: the operator Agent was launched directly from the development repository, so normal self-update copied the production payload over source and unrelated local work.
- Containment: stop only that Agent, finish and deploy from preserved source, then launch the exact v1.0.238 production payload from `%LOCALAPPDATA%\AccountingWebAgent\1.0.238`. Update the current-user startup and `accountingweb://start` commands to that isolated runtime.
- Proof: local `172.17.30.13` heartbeat now reports v1.0.238, exact hash `306e8b91adae798a83d7e12b963cf817d0e6cdcfc38e486987f6645632993469`, successful preflight, and the editable worktree remains unchanged.

## I-044 - Two September 7 Compuzone messages are absent from the purchase list - explained

- Evidence: mail-collection history contains message IDs `<20260907060206.CDF842400707@mail.compuzone.co.kr>` and `<20260907060207.876B82400706@mail.compuzone.co.kr>`, both recorded at 15:02 KST as `no supported tax invoice target`.
- Raw-mail proof: the subjects are `컴퓨존, 결제확인 메일입니다`; the messages describe orders `28692792` (`1,220,000`) and `28682826` (`282,000`). Neither message contains `세금계산서`, an attachment, or a supported invoice portal URL.
- Scope proof: read-only IMAP search of Gmail All Mail for September 7-9 found exactly those two Compuzone messages and no official tax-invoice message. The messages were processed before the 8080 socket failure, so the outage did not cause this omission.
- Result: no DB row exists because no tax-invoice source document arrived. Do not synthesize or post an ERP tax voucher from these payment confirmations.

## I-045 - Purchase-page entry intermittently waits several seconds - resolved in 1.0.239

- Symptom: entering the purchase page shows a long/variable loading delay even though only 32 purchase rows are displayed.
- Server-side proof: repeated loopback calls made `/health` vary from `0.03-0.23s` to `2.12-2.25s`, proving the delay exists without browser or LAN latency. Direct `list_invoices(mode='purchase', limit=200)` took about `40ms`.
- Root cause: `C:\ERP_DB\erp_queue` has `3,615` JSON artifacts (`3,207 error`, `404 done`, `3 stale`, `1 claimed`). `_task_files()` sorts/stats all of them and `claim_next_erp_task()` reads/parses them all for an idle Agent. A read-only measurement took `1.75-1.99s` per scan.
- Amplifier: four Agents had heartbeats within eight seconds and poll every three seconds after preflight. `/api/agent/erp/next` is `async` but calls the synchronous full-file scan directly, blocking the single Uvicorn event loop while each scan runs.
- Frontend amplifier: initial application load awaits `/health`, `/api/jobs`, and `/api/invoices?limit=200` sequentially after setup status, so any blocked request delays the following list call.
- Repair: maintain a process-local actionable-task index keyed by queue filename. Keep only pending/retry files and claimed output jobs needing stale recovery in the hot set; retain all terminal files on disk. Every poll lists filenames so new tasks are detected immediately, but it never reparses known terminal JSON. Serialize claims with a process lock and execute discovery through `run_in_threadpool` so the async server loop remains responsive.
- Regression caught and removed an unsafe intermediate directory-mtime shortcut: Windows did not always refresh the directory timestamp immediately after a new JSON was created. Final discovery relies on the filename set, not directory mtime.
- Test proof: 3,615-file synthetic cold classification `2.194 s` once; subsequent idle claims `30.35-44.07 ms`; 3 focused queue-index tests pass.
- Production proof: final v1.0.239 deployment measured 40 loopback health samples at `59.4 ms` average, `342.9 ms` p95, and `453.2 ms` maximum with four Agents. Setup/jobs/mail/invoices returned in `46/42/26/90 ms`; mail collection remained successful.
- Release proof: all four active Agents report v1.0.239, successful preflight, and final hash `734abad61055e6d9ae2e3c7f7f7aa338b9a0bfc477f9cba73e8314e02c5a6d33`. The local Agent is pinned to `%LOCALAPPDATA%\AccountingWebAgent\1.0.239`, not the editable worktree.
- Graph note: the final `py -m graphify update .` completed with `1,484` nodes, `3,971` edges, and `88` communities after the regression test was restored.

## I-046 - 243 정기 #231/#232 관리항목 팝업 실패 - v1.0.247 해결

- 증상: 243에서 #231 에티버스와 #232 KT가 `2행 거래처 관계항목 입력 실패`로 ERP 저장 전에 중단했다. 두 건 모두 서버 전표 PDF가 없었다.
- 진단: #231 실패 화면은 `C:\ERP_DB\agent_diagnostics\f3f7e2ea-6d8c-4e58-b6ff-9e7d4e632966\231`에 보존했다. 초기 증빙 클릭 `(408,826)`은 243 화면에서 통화 칸이었고 통화 검색 팝업이 열렸다. 관리항목값 표는 x=831~1040인데 거래처 클릭은 x=1118이었다.
- 원인: 243의 회계단위 콤보/관리항목 표가 기준 폼보다 181px 왼쪽에 배치됐다. v1.0.243은 상단/그리드만 이동형으로 처리하고 관리항목 고정 좌표를 유지해 잘못 클릭했다.
- 수리: 검증된 원거리 콤보에서만 관리항목 표 X=-181px와 행 중앙 Y=기존+10px를 사용하고 증빙은 라벨-입력칸 관계로 찾는다. 거래처 선택값 검증을 통과해야 저장한다. 저장 전 실패 진단 화면 업로드도 추가했다.
- 검증: #231과 #232 모두 243 Agent v1.0.247에서 거래처 확인, ERP 전표 PDF 서버 보관, 평택 문서 2/2개 출력 완료. 정기 목록 90건 중 오류 0건. 정적 회귀 12건 통과, 서버/Agent 동일 해시 확인.
