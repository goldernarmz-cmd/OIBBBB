# NDR and Brand Protection project handoff

**OIB Internal**  
**Version:** 1.14 | **Maintained:** 1 December 2026, Asia/Muscat  
**Project Manager:** Jordan Arthur | **Project Sponsor:** Mohammad Amir  
**Latest PSG meeting record:** 22 October 2026, 1:30 pm, Marsa; DRAFT v0.3 includes the omitted discussion Jordan supplied on 26 October [S13].  
**Next PSG:** 2 December 2026, requested by Jordan; meeting time/location and decisions not yet recorded.  
**Latest supporting evidence:** supplier tracker dated 1 December 2026 [S26]. **Latest saved email reviewed:** Jordan's 30 November 2026, 08:09 Muscat message and quoted implementation chain [S24]. The revised plan retains its 20 October v1.0 cover date; the rollback plan is dated 27 October. Review/maintenance dates do not change source dates. [S27–S28]

## Start the next session here

**Current position:** NDR implementation has advanced materially from October mobilisation into all-sensor/master integration and foundational platform functionality. The vendor reported all sensors integrated on **17 November**, with an explicit **BCP SPAN traffic exception**. The 1 December tracker reports **28 of 51 in-scope tasks Done (55%)**, 13 In Progress, 10 Not Started and 12 overdue. This is supplier task-count progress, not independently accepted completion of the overall two-workstream project. All four appliance deployment/validation rows and three traffic-validation rows remain In Progress. Final UAT, technical acceptance, full operational go-live, training completion and handover are not established. [S24, S26]

**Governing baseline:** approved closure remains **12 November 2026**; **Schedule Red** remains the PSG decision of 22 October. That PSG rejected the previous rebaseline in its current form, requiring an updated detailed plan and confirmed dates before resubmission. Receipt of the revised plan, tracker and rollback plan is progress, not formal plan or rebaseline approval. [S6–S7, S13, S26–S28]

**Delivery outlook and proposal:** the vendor plan/tracker target **10 December 2026** for handover/closure. Jordan requested a new rebaseline for mid-January 2027 on 1 December. The prepared pack proposes **14 January 2027** as bank project closure: **63 calendar days / nine weeks** after the current approved closure. PM-proposed bank gates are UAT **13–17 December**, conditional operational acceptance/go-live **17 December**, defect closure/stabilisation **20 December–7 January**, closure pack/governance review **10–12 January**, and formal closure **14 January**. These are proposals for review, not vendor commitments or approvals. Closure depends on accepted scope, testing and governance; the buffer does not guarantee delivery of uncommitted plugins. [S26–S27, S32–S34]

**Immediate priorities for the 2 December PSG:**

1. Review the prepared deck and schedule-only rebaseline request [S32–S33]; secure an executable plan, named technical owners and acceptance criteria. Record actual PSG decisions after the meeting; do not prefill approval dates or minutes.
2. Obtain LinkShadow's written integration capability/delivery matrix: supported detection, enrichment and response now; unsupported features; committed dates; tests and dependencies. **Sangfor EDR and FortiMail plugins were unavailable on 24 November with no feature-delivery date.** Syslog cannot supply the stated response actions. Jordan's 30 November direction retains SIEM as the central syslog source of truth and seeks meaningful NDR response value. No syslog-only substitution or scope reduction has been approved. [S24]
3. Prove full-site traffic coverage, throughput/DHCP/DNS visibility and sustained master/sensor stability, especially BCP SPAN and the previously intermittent DR connection. Obtain actual validation dates and the full tracker's Appliances, Setup and Checklists sheets; the PDF export omits them. Confirm the actual learning/restart window before post-baseline tuning/UAT. [S24, S26–S27]
4. Agree the PM-proposed December–January gates and resource/change support, then complete the required PSG/Sponsor/CMF rebaseline route. The vendor's 10 December target is distinct from proposed bank operational acceptance and formal closure. [S30–S33]
5. Obtain Compliance validation/formal closure of the Brand Protection IBRR gap, exact Brand Protection go-live day and administration-overview outcome; these remain unconfirmed. Reconcile committed/spent amounts and extension commercial coverage before closure/submission. [S13, S33]

## Current recorded position

| Area | Latest evidenced position | Treatment |
| --- | --- | --- |
| Workstreams/contracts | Brand Protection and NDR contracts reported signed at 22 September PSG. Current routes: SOCRadar/DreamLab for Brand Protection; LinkShadow/Khimji Ramdas for NDR. [S1, S5] | Two active workstreams: external brand/threat monitoring and internal network detection/response, including integration, training and operational transition. Historical deception proposals do not add a third workstream. |
| Brand Protection | PM confirmed live at 22 October PSG; Sponsor confirmed evidence shared with Compliance for validation/IBRR gap closure. [S13] | Live is confirmed. Exact actual day, administration overview, Compliance validation and formal gap closure remain **Not confirmed**. No separate MRCC approval is inferred. |
| NDR physical/platform deployment | KR reported BCP powered/cabled on 11 November. PM reported BCP reachable/licensed on 16 November. Vendor reported all sensors integrated with master on 17 November, while no BCP SPAN traffic was observed. [S24] | Substantial reported implementation progress supersedes October's blanket absence of installation evidence. Full validation/acceptance remains open; all four tracker deployment rows are In Progress with blank actual finish dates. [S26] |
| Foundations | Tracker records AD integration/users/groups 12 November, AD console authentication and SMTP/test email 3 November, Azure/Entra ID 12 November; dashboards completed with latest actual 22 November. Vendor email on 16 November reports Azure/Identity/Asset dashboard verification. [S24, S26] | Supplier-reported completed activities, not signed bank UAT or full-scope acceptance. |
| Prerequisites/access | Tracker records issue/return of prerequisites 28 October; firewall approval/connectivity, access, zone/asset data and security inventory Done 19 November. [S26] | Do not retain October's claim that all prerequisites are uncompleted. Obtain change references, tests and exact site/flow evidence before closing the detailed register/actions. |
| Traffic/stability | Tracker SPAN setup, throughput validation and DHCP/DNS-in-feed checks remain In Progress. Zones imported 22 November, asset/subnet visibility and baseline start recorded Done 12 November. DR intermittent connectivity was reported on 16 November; all-sensor integration followed on 17 November. [S24, S26] | BCP coverage and sustained DR stability remain unproven. Asset discovery Done does not establish complete all-site traffic acceptance. |
| Integrations | Azure/Entra Done; FortiGate, FortiMail, Sangfor EDR and ManageEngine plus credentials remain In Progress; response testing Not Started, end 9 December. ManageEngine HTTPS prerequisite reported allowed by Ahmed on 24 November. [S24, S26] | Connectivity is progress, not completed plugin/response validation. Sangfor/FortiMail availability and capability must be resolved against agreed scope. No guarantee of feature release by January. |
| SIEM | Revised plan includes SIEM forwarding; tracker marks forwarding/receipt N/A with a customer-preference note. PM's 30 November email retains SIEM as central source of truth and requests response-capable NDR integrations. [S24, S26–S27] | Reconcile explicit LogRhythm/SIEM scope and agreed architecture. N/A rows do not approve scope removal or contradict the PM's latest direction by inference. |
| Plan/rollback | Revised plan and 27 October rollback plan are locally available; their approval blocks are blank. Revised plan resolves earlier December finish/learning-date errors. [S27–S28] | Submitted working references, not approved baselines. Remaining milestone/resource/scope/contact conflicts are below. |
| Owners | Ahmed Al Ghamari explicitly named Technical Lead by PM on 19 November; revised plan names him Technical/Security/Identity Lead and Adil Al Sinawi Network Lead. [S24, S27] | Correct tracker/rollback fields that still repeat Jordan across technical roles. This does not retrospectively identify the person or exact dates of October's two-week absence. Infrastructure contact in October correspondence: Mohamed Amor Al Harthi. [S23] |
| Schedule/RAG | Schedule Red agreed 22 October; current approved closure 12 November has passed. Scope/Cost Green remain the last confirmed historical ratings (August), with no later formal changes evidenced. [S5–S7, S13] | A positive recovery outlook does not itself change RAG or approve a new baseline. Current functional-scope risk requires explicit PSG challenge/disposition. |
| Budget | Approved total **OMR 84,053.550**: Capex **OMR 1,702.050**, Opex **OMR 82,351.500**. Year-1 RTB Opex was N/A in the approved request. [S6–S7] | No additional budget requested in the new schedule draft. Additional extension charges are not certified absent; confirm coverage. Committed, spent and remaining budget remain TBC; do not derive these from LPO totals. |

## Dates and acceptance gates

**Historical start and approval chronology:** original initiation request dated **25 November 2025**, initial approval described as **December 2025**, original planned closure **16 June 2026**. Exact initial approved commencement day is not established; retain **TBC**, rather than inventing a start day or using QCR dates as CMF initiation. June CMF approved schedule/cost rebaseline on **16 June 2026**, establishing closure **12 November 2026**. The evidenced formal PSG kick-off is **7 July 2026**. Vendor implementation start **7 October 2026** is separate; tracker kickoff rows dated 5 August are vendor activity records, not the original bank start. [S6–S7, S29–S30]

| Activity/gate | Supplier plan/tracker dates | Evidence/remaining work at 1 December |
| --- | --- | --- |
| Workshop / M1 | 7 October | Supplier Done; bilateral written workshop outcome/full tracker still needed. |
| Prerequisites/access | 27–28 October | Supplier Done by 19 November; collect underlying change/test evidence. |
| Four appliances | 2–5 November | All four validation rows In Progress; sensors/master integration reported 17 November. |
| Traffic ingestion/discovery | 9–12 November | Partly complete; SPAN, throughput, DHCP/DNS checks open. |
| AD / alerting / dashboards | 16 / 17 / 18 November | Reported actuals are earlier/later as above; SIEM treatment unresolved. |
| Security integrations | 19 November; response tests through **9 December** | Azure done; other integrations/credentials open; response tests Not Started. |
| Behavioural learning | **19 November–3 December**, 14 days in revised plan | Tracker actual baseline start is 12 November. Confirm restart, complete coverage and sufficiency before tuning; date expiry is not proof of completion. |
| Tuning/optimisation | Revised plan 7–8 December; tracker tuning session **6–8 December** | Preliminary tuning In Progress; accounts, whitelisting and post-baseline review Not Started. |
| Vendor handover/closure target | **9–10 December** | Six handover/acceptance tasks Not Started. This vendor target is not bank closure approval. |
| Bank UAT / conditional operational acceptance | **13–17 December; 17 December 2026** | PM proposal for endorsement; complete scope and satisfactory IT Security UAT required. |
| Defect closure/stabilisation | **20 December 2026–7 January 2027** | PM proposal; prove stable feeds and resolve material defects. |
| Bank closure pack/governance review | **10–12 January 2027** | PM proposal; signed acceptance, training/as-builts/support, residual risks, finance and Brand Protection evidence. |
| Formal bank project closure | **14 January 2027** | PM proposal; required approvals and closure gates pending. |

The current vendor plan consistently uses 10 December for summary/M6/Phase 10, replacing the earlier 1/8 December conflict. Its learning window is now 19 November–3 December, replacing the erroneous 17 November–30 December entry. However, M2/M3/M4 remain dated **27 October / 2 November / 9 November**, at phase starts despite completion descriptions; full phase ends are 28 October / 5 November / 12 November. M5 remains 19 November while tracker response tests extend to 9 December. Obtain corrected milestone/actual acceptance dates rather than silently treating passed targets as achieved. [S3–S4, S26–S27]

**Other unresolved plan points:** revised plan lists FortiGate firewall, Sangfor firewall, FortiMail, Sangfor EDR and TBD; tracker instead includes Azure/Entra and ManageEngine without an explicit Sangfor-firewall row. Reconcile the agreed integration matrix, SIEM architecture and response capabilities. Four site rows total eight engineer-days but the plan subtotal remains six (component subtotals also disagree). Confirm effort/resources, recurring progress cadence and full technical owner assignments. The rollback plan provides useful general restoration steps but retains Jordan as every technical contact and blank approvals; site-specific approved changes, authority, backups and test evidence remain to be linked. [S26–S28]

**Closure requires evidence:** full appliance/traffic validation; agreed integrations with recorded functional/response tests; witnessed IT Security UAT and defect disposition; tuning/post-baseline review; as-builts/guides; knowledge transfer with attendance; customer-owned credentials and removal of implementation credentials; support/reaccess arrangements; accepted residual risks/deferred scope; signed technical acceptance and applicable PSG/CMF closure decisions. An unsupported feature must be delivered or receive an explicit governed disposition; the schedule extension does not waive scope. [S27, S30–S33]

## Action register

IDs are continuity references, not newly approved assignments. **Proposed dates below require agreement**; TBC means no supported commitment/actual exists.

| ID | Action / supported route | Latest status and date |
| --- | --- | --- |
| H01 | Sponsor escalation of Network prerequisites — Mohammad Amir. | **Escalation evidenced 22 October**; later implementation progressed. Does not prove all dependencies resolved or September escalation completed. [S15, S24] |
| H02 | Reconcile prerequisites/design/access — Network/Adil, vendor, PM. | **Supplier reports prerequisites Done 19 November**; technical acceptance, detailed field closure and evidence links pending. [S20, S26] |
| H03 | Provide documented plan/tracker — vendor/KR. | **Artifacts received**: revised plan and 1 December tracker now reviewed. Approval/circulation/complete workbook remain H08/H04. [S26–S27] |
| H04 | Review plan and settle technical/date/scope conflicts — PM, Ahmed, Network, vendor. | **Open**. Proposed PSG review 2 December; corrected milestones, integration capabilities, operational owners and effort required. [S24, S26–S27] |
| H05 | Brand Protection go-live/admin overview — Jordan. | **Partially complete**: live confirmed 22 October; actual day and overview outcome TBC. [S13] |
| H06 | Reconcile forecast/closure impact — Jordan. | **New draft prepared 1 December** for proposed 14 January closure; approved baseline unchanged. Formal route H09. [S33–S34] |
| H07 | Brand Protection Compliance validation/IBRR closure — PM coordinates Compliance. | **Open**: evidence submission confirmed, validation/gap closure not. Proposed closure-pack follow-up by 12 January; not a Compliance commitment. [S13, S32] |
| H08 | Obtain updated plan/tracker and circulate to PSG — Jordan, 22 October PSG action. | **Partially progressed**: updated artifacts available and PSG pack prepared. Actual circulation, PSG confirmation and full tracker receipt not established. [S26–S27, S32] |
| H09 | Resubmit rebaseline after plan confirmation — Jordan. | **Draft ready for review**, approvals/submission pending. PSG meeting planned 2 December; Sponsor approval of filled form and CMF approval remain separate. Submission date TBC. [S30–S34] |
| H10 | Conditional DC-by-12-November target/resource cover. | **Past target superseded for forward planning** by current supplier schedule; exact DC implementation/acceptance date remains unconfirmed. Technical Lead now named Ahmed, but October absence identity/dates remain TBC. Current validation H18. [S13, S24, S26] |
| H11 | Sponsor-directed daily owner/date tracker — Jordan. | **Open**: updated 1 December artifact exists; daily provision across the period not evidenced. Maintain through closure and correct role-owner fields. [S15, S26] |
| H12 | Dedicated Network support — Adil, with IT Security/vendor. | **Implementation support/progress evidenced**, not proof of every day of the 20-day direction or closure of all technical work. Remaining support/resources to confirm. [S15, S24] |
| H13 | Switch CPU/interface utilisation baselines and thresholds — Network. | **Open / receipt not found** in reviewed new evidence. 30-day data previously promised; 60% threshold acceptance not evidenced. Do not infer capacity/undersizing from design rates alone. [S16, S21] |
| H14 | Site details/IDs/access — vendor/KR and Jordan. | **Follow-up sent 26 October** [S25], superseding draft-only status for that email. Later IDs/access coordinated and BCP physical deployment reported; no blanket all-site visit/test acceptance. Original 27/28-October proposals are historical. [S24] |
| H15 | Complete Network Register C01–C12/F01–F14 and actual evidence — PM coordinates service owners. | **Partly progressed** through supplier prerequisites/AD/connectivity reports; row-level change/test/approval reconciliation remains open. Use S20 allocations, not older email addresses. [S20, S24, S26] |
| H16 | Detailed SPAN/firewall methods/timed tracker — vendor/Network, PM coordinates. | **Partial documentation now available**: revised plan and general rollback. Full site-specific methods, stages, approved change links and test evidence still need reconciliation; do not assert no detailed output was ever produced. [S23, S27–S28] |
| H17 | PM change request from Network/vendor prerequisites — Jordan. | Original reply/CR creation was **planned**, not evidenced sent/created. Tracker reports general firewall change requests approved 19 November but provides no reference tying them to this specific PM CR. Obtain references before closing H17. [S22, S26] |
| H18 | Complete site traffic/stability validation — Adil/LinkShadow with Ahmed technical acceptance. | **Open**. Proposed 6 December recovery gate; no supported new owner commitment. BCP SPAN, DR stability, throughput and DHCP/DNS evidence required. [S24, S26, S32] |
| H19 | Confirm integration capabilities/scope and prove response — vendor with Ahmed/PM. | **Open**. Matrix requested 30 November; proposed confirmation at 2 December PSG. Tracker response-test end 9 December; feature releases remain uncommitted. [S24, S26] |
| H20 | UAT, defects, tuning and operational acceptance — IT Security/Ahmed, vendor/Network support. | **Proposed** UAT 13–17 December, conditional acceptance 17 December, stabilisation to 7 January. Test plan, owners/resources and evidence pending. [S32–S33] |
| H21 | Closure evidence and commercial/financial reconciliation — Jordan, Finance, operational owners/Sponsor. | **Proposed** pack 10–12 January and formal closure 14 January. Extension coverage, committed/spent budget, support/training/credentials and governance outcomes pending. [S32–S33] |

## Decisions and dated changes

| Event/source date | Material position/change | Classification |
| --- | --- | --- |
| 25 November–December 2025; 26 January 2026 | Original request 25 November; June source describes December initiation approval and 26 January hold/RFP direction. Exact initial start day TBC. | Historical source chronology, not newly inferred start. [S7, S29] |
| 16 June / 7 July 2026 | CMF approved schedule/cost rebaseline 16 June; evidenced PSG kick-off 7 July. Original closure 16 June became 12 November; approved total OMR 84,053.550. | Formal approval plus actual kick-off; separate dates. [S6–S7, S29] |
| 31 August / 20–22 September | August Scope/Cost Green, Schedule Amber and unsigned NDR position retained historically; September PSG confirmed both contracts signed. | Later reported execution supersedes unsigned status, without backdating. [S1, S5] |
| 22 October PSG; omitted detail supplied 26 October | Previous rebaseline rejected pending confirmed detailed plan; Schedule Red. Brand Protection live and Compliance evidence submitted. PM's DC-by-12-November assessment was conditional and challenged by two-week Technical Lead absence. | Current last PSG decisions/record; no December/January approval. [S13] |
| 22 October emails | Sponsor directs 20 days of dedicated Network delivery and daily owner/date tracker; Adil supports proceeding with conditions/apology. | Sponsor directions and Network inputs, not baseline/scope approval. Source now S15 `_1.msg`. |
| 25–27 October | Optics/cable provision clarified by suppliers; sent site follow-up 26 October; management register supplied/created 26 October; general rollback plan dated 27 October. | Logistics/documentation progress. Sent email does not prove visits/configuration; register addresses supersede earlier emails. [S18–S20, S24–S25, S28] |
| 26 October user clarification | Use collaborative reply, measure switch utilisation before thresholds/reducing SPAN, retain PM/IT Security response authority, prioritise installation then technical follow-up. | Working preference retained. Separate supportive/CR reply remains drafted; site follow-up sending now proven. [S16, S22, S25] |
| 11–17 November | BCP powered/cabled 11 November, reachable/licensed per PM 16 November; foundational dashboards/integration progress; all sensors integrated per vendor 17 November, BCP SPAN absent. | Reported progress, not full acceptance. DR sustained stability not established. [S24] |
| 19–24 November | Ahmed explicitly Technical Lead; supplier's 30 November closure target later passed. ManageEngine connectivity allowed 24 November; Sangfor EDR/FortiMail plugins unavailable, no delivery date. | Named lead and dependency progress, plus unresolved capability limitation. [S24] |
| 30 November | Jordan requires SIEM central for syslog, meaningful response integrations and updated owner/date plan. | Latest PM direction; no duplicate log-only substitution approved. [S24] |
| 1 December | Reviewed new emails, revised plan, rollback, current 55% tracker and governing start/cost/governance sources; prepared 2 December PSG pack and schedule-only request for 14 January. | Maintained-date checkpoint; forecasts/proposals remain separate from approval. Handoff v1.14; prior snapshots/sources preserved. [S26–S34] |

Older extended session history and October technical discussion remain in the v1.13 snapshot and source records; no prior source is overwritten by this concise reconciliation.

## Source index and deliverables

All paths are relative to `D:\VS\NDR Project`. A label such as FINAL, an approval folder, modification date or passed target does not prove execution/approval.

| Ref | Local source / use |
| --- | --- |
| S1 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Sep26.docx` — contracts, previous actions and accepted formatting reference. |
| S2 | `NDR and Brand Protection/Email Correspondence/RE OIB  LinkShadow NDR Implementation.msg` — 7–21 October chain, latest 21 October 17:46. |
| S3 | `NDR and Brand Protection/Project Plan/LinkShadow OIB - Project Plan .pdf` — earlier 20 October v1.0 plan, preserved historical proposal. |
| S4 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker - OIB.pdf` — earlier 15%, eight-of-52 tracker. |
| S5 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_31Aug2026_Evidence_Log.md` — historical audit; companion deck/PDF remain August drafts. |
| S6 | `NDR and Brand Protection/CMF Documents/CMF_ReBaseline_Feedback_Sheet_NDR.pdf` — 16 June approval p1; erroneous Sponsor field does not override Mohammad Amir. |
| S7 | `NDR and Brand Protection/CMF Documents/QC Files/NDR Project Rebaseline Request Form_June26_v1.1.pdf` — approved paired request; history p2, cost p4/p6, closure p6. |
| S8 | `NDR and Brand Protection/Email Correspondence/RE_ NDR & Brand Protection - PWG.pdf` and companion MSG — September prerequisite exchange. |
| S9 | `NDR and Brand Protection/tECH dOCS/Network Team Questions_27_09_26.docx` — vendor responses/design dependencies. |
| S10 | `NDR-Brand-Protection-Codex-Takeover-Prompt.md` — operating principles and dated August history; first assignment is historical. |
| S11 | `AGENTS.md` — read-first/update protocol and accepted minutes preferences. |
| S12 | `NDR and Brand Protection/Training/LinkShadow Admin Training Agenda 2026.pdf` — agenda, not attendance/completion. |
| S13 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Oct26_DRAFT_v0.3.docx` — latest meeting record, updated 26 October; circulation/sign-off not recorded. |
| S14 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Oct26.docx` — unversioned source for v0.3, preserved. |
| S15 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation_1.msg` — Adil 22 October 20:49 plus Sponsor directions. **Locator corrected 1 December:** the unsuffixed filename now holds S24. |
| S16 | Jordan's 26 October instructions/correction and supportive reply drafted in chat — measurement-first collaborative direction, PM response authority; sending not established. |
| S17 | Jordan's 25 October 17:22 email/site-details context supplied 26 October — IDs/access request; later follow-up sending evidenced in S25. |
| S18 | Jordan's 26 October allocations/inventory/zones/rules and explicit range corrections — current user-supplied addressing source. |
| S19 | `NDR and Brand Protection/NDR/Tech Docs/Linkshadow NDR installation prerequisites.pdf` pp5–7 — vendor fields/matrix. |
| S20 | `NDR and Brand Protection/tECH dOCS/NDR_Consolidated_Network_Register_26Oct2026_DRAFT_v0.1.docx` and PDF — working allocations/14 flows/C01–C12; not implemented-rule proof. |
| S21 | Network reply pasted 26 October, original timestamp absent — installation support, thresholds/baselines, methods, Adil/Infrastructure route. |
| S22 | `NDR and Brand Protection/Project Plan/NDR_Network_Tasks_26Oct2026_v1.0.xlsx` and user request — 29-task editable log, blank completion fields; separate CR reply planned only. |
| S23 | Adil 26 October 13:28 pasted email — methods request, Mohamed Amor Al Harthi full name. |
| S24 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation.msg` — Jordan 30 November 08:09 plus quoted October–November chronology. |
| S25 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation_2.msg` — Jordan's **sent** site-information follow-up 26 October 10:39. Earlier allocations in it are superseded by S20. |
| S26 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26.pdf` — current 3-page supplier task/status export. |
| S27 | `NDR and Brand Protection/Project Plan/LinkShadow OIB - Project Plan_V1OIB.pdf` — revised content; cover still 20 October v1.0, blank approval. |
| S28 | `NDR and Brand Protection/Project Plan/LinkShadow_OIB_Rollback_Plan.pdf` — 27 October v1.0, unsigned general rollback. |
| S29 | `NDR and Brand Protection/CMF Documents/QC Files/NDR Project_Initiation_Request_Form_CMF.pdf` pp2–3; `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_7July26.docx` — original request/closure and evidenced PSG kick-off. |
| S30 | `Project Governance Docs/Project_Mgmt_Induction_2025_V2.0.pdf` pp6–7/10 — baseline, RAG, rebaseline and PSG/CMF roles. |
| S31 | `Templates/Project_Steering_Group_Slides_Template_Jan2025.pptx`; `Templates/Project_Rebaseline_Request_Form_2025.docx` — requested OIB presentation/form and prerequisite approvals. |
| S32 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.1.pptx` and same-name PDF — prepared 1 December for forthcoming PSG; 16 slides rendered in local PowerPoint and visually reviewed; editable PPTX and matching PDF checked. Not a meeting/approval/circulation record. |
| S33 | `NDR and Brand Protection/CMF Documents/Rebaseline/NDR_Brand_Protection_Rebaseline_Request_02Dec2026_DRAFT_v0.1.docx` and same-name PDF — 11-page editable form and matching local Word-exported PDF, visually reviewed; schedule-only draft, 14 January proposal and conditional 17 December operational acceptance. Pending PSG/Sponsor/CMF approvals. |
| S34 | Jordan's 1 December 2026 request in this conversation — review current plan/new local emails; positive dated 2 December PSG update; new rebaseline for mid-January. Exact 14 January and intermediate gates are PM planning proposals selected for review. |

Local working extracts/audits are under `.codex-work/psg-02dec/` (`email_evidence.txt`, `plan_evidence.txt`, `baseline_evidence.txt`). They aid traceability; original documents/emails govern. Raw email extracts include internal technical data and must remain internal. No project material was externally researched/uploaded and no messages were sent by the assistant in this session.

## Working rules and preferences

- Read this live file in full first on each project turn, including recovery/compaction; then inspect task-specific sources. This applies within this workspace, not unrelated chats.
- Update after material sessions or “update handoff”; increment version, reconcile actions/history/source dates together and save a new dated snapshot under `NDR and Brand Protection/Project Updates`, preserving earlier files.
- Distinguish Confirmed, supplier-reported, In progress, Pending approval, Proposed, Not confirmed and Superseded. A plan target, meeting invitation, sent email or receipt is not actual acceptance/approval.
- Keep the main record concise; retain dated source references and use older snapshots for extended history. Preserve original project sources.
- Use British English, full names and “Cybersecurity”. IT Security owns 1LoD implementation, functional testing/UAT and technical acceptance; Information Security owns 2LoD governance/challenge/independent assurance. Penetration testing remains 2LoD.
- Preferred PSG minutes quality reference remains the accepted 22 September DRAFT v0.1 named by Jordan. The shorter S1 filename was found; rename/sign-off history is unknown. Preserve S1 and original 7 July source; use OIB branding/navy tables, editable Word, clear developed discussion, supported owners/dates or TBC, clean pagination and visual review.
- The positive PSG tone requested 1 December must remain evidence-based, with dated progress and a credible gated path. Do not convert proposals into commitments or conceal the integration capability issue.
- OIB Internal: use local sources; no external research/upload of project information without explicit authorisation. Do not infer approvals, spend, action closure or actual dates from labels/elapsed time.

**Latest checkpoint:** v1.14 reconciles November implementation progress, unavailable integration capabilities, 1 December tracker, original start/closure history and the 2 December draft PSG/rebaseline pack. Latest PSG remains 22 October; approved closure 12 November and Schedule Red remain unchanged. New proposal is conditional 17 December operational acceptance and 14 January formal closure. Pack review is complete: the 16-slide PowerPoint and 11-page Word form were locally rendered and visually inspected, with matching PDFs and factual cross-checks. Next: record PSG plan/rebaseline decisions and integration/site-validation commitments, then follow Sponsor/CMF route. Live handoff and immutable snapshot saved; snapshot: `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_01Dec2026_v1.14.md`.
