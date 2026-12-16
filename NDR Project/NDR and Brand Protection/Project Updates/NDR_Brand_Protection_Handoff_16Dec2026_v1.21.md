# NDR and Brand Protection project handoff

**OIB Internal**
**Version** 1.21 | **Maintained** 16 December 2026, Asia/Muscat
**Project Manager** Jordan Arthur | **Project Sponsor** Mohammad Amir
**Technical Lead** Ahmed Al Ghamari | **Network Lead** Adil Al Sinawi [S24, S27, S49]
**Latest PSG** 9 December 2026, 3:30 pm, Marsa. Jordan Arthur presented v1.2 and the demonstration was well received. All members on the previous roster attended except Yafin Al Kharusi. Two-page draft minutes v0.1 are saved in Word and PDF. Circulation and acceptance of the minutes remain unconfirmed. [S49, S52, S55, S58–S59]
**Latest update** Jordan supplied the 9 December meeting decisions and attendance on 16 December and confirmed completed device configurations separately. The latest tracker is labelled 13 December. The OIB services acceptance is dated 9 December. December budget entries have no explicit settlement dates. Latest saved implementation email is dated 30 November. [S24, S50–S51, S53, S55, S58]

## Start the next session here

**Brand Protection is live. NDR device configurations are complete.** Jordan's confirmation governs the configuration status even where Excel still shows In Progress. The 9 December PSG deck also reports site validation closed. OIB accepted implementation services delivered to date and authorised KR to invoice. The acceptance explicitly leaves final project closure and outstanding obligations open. [S49–S52, S55]

**PSG decisions, 9 December.** Members approved moving the remaining NDR response activities to business as usual (BAU), allowing time for fine-tuning and a staged introduction of targeted response actions. The Sponsor, Mohammad Amir, proposed proceeding towards closure once Jordan Arthur submits the formal closure documents and presentation. Ahmed Al Harthy supported the proposal and advised that email circulation would suffice. Members approved this process. **Formal closure remains pending submission and PSG confirmation by email.** [S58–S59]

**Schedule.** The last approved closure baseline is **12 November 2026**. Schedule **Red** was agreed on 22 October. Scope and Cost were last reported **Green**. The 9 December presentation still shows **14 January 2027** as a proposal. Slide 15 targeted circulation of the closure presentation the following week. The agreed follow-up is the closure submission. No revised baseline, actual circulation or final closure date is evidenced. [S6–S7, S49, S52, S58]

### Next-session checklist

1. Use the **9 December minutes v0.1**, presented deck and Jordan’s account for the meeting outcome. The next PM action is to prepare the formal closure documentation and presentation for PSG review by email. Track submission and members’ confirmation separately. The 2 December rebaseline form is a historical draft. [S39, S49, S58–S59]
2. Use the confirmed device status. Treat the three calculated appliance flags and separate traffic rows as records to reconcile. Keep the original workbook figures distinct from delivery updates. [S49–S50, S54–S55]
3. Document BAU responsibility, dates, tuning and the phased introduction of targeted response actions. Track the FortiMail and Sangfor requests and the Sangfor discovery case with Ahmed Al Ghamari and LinkShadow. Confirm the scope and status of separate supplier commitments, testing and UAT. [S49–S51, S58]
4. Verify formal training, handover documents, knowledge transfer, access transition, support arrangements and final technical sign-off. Follow up Brand Protection administration and Compliance validation of the IBRR gap. [S12, S27, S50–S52, S56]
5. Use the December budget workbook. Confirm settlement, any carry-forward requirement and the difference from the approved budget with Finance. [S6–S7, S49, S51, S53]

## Current recorded position

| Area | Evidence and treatment |
| --- | --- |
| Workstreams | SOCRadar / DreamLab for Brand Protection and LinkShadow / Khimji Ramdas (KR) for NDR. Contracts reported signed at the 22 September PSG. Deception proposals are historical. [S1, S5] |
| Brand Protection | The PM confirmed go-live at the 22 October PSG. The Sponsor confirmed evidence went to Compliance. Exact go-live day, administration overview, final Compliance validation and IBRR gap closure remain unconfirmed. No separate MRCC decision inferred. [S52] |
| Deployment and traffic | DC master and HQ, DR and BCP sensors installed. The implementation sheet reports all sensors connected. The 9 December deck marks M3/M4 Done, site validation and traffic risk Closed, and effective learning complete. KR reports validated Sangfor HCI traffic, a Master patch and an adjustment to elevated threat scores. Jordan confirms device configuration complete, actual completion dates TBC. [S49–S51, S54–S55] |
| Identity, alerts and visibility | AD, SMTP, dashboards, Azure/Entra and SIEM reported Done. KR confirms FortiAnalyzer integration and log ingestion. SIEM rows 61–62 now show Done, but the earlier note against row 61 still says no alert forwarding. Retain the reported status and reconcile the note with the test record. [S24, S49–S51] |
| Integration capabilities | PSG approved transfer of the remaining response work to BAU. KR still lists FortiMail FR621 and Sangfor EDR FR622 awaiting OEM delivery dates. The tracker also includes FortiGate, Azure and ManageEngine. Rows 71–72 and 74–76 remain In Progress. Keep supplier commitments and evidence of tests distinct from the BAU decision and completed device configuration. [S49–S51, S55, S58] |
| Support and tuning | The Issues & Changes sheet lists Sangfor EDR asset discovery case LSSR4806, raised 15 November, In Progress with Asad Ali. This is distinct from FR622. Analyst/admin accounts and agreed whitelisting are Done. Tuning, initial anomaly investigation and enablement, and post-baseline review need follow-up. [S50–S51, S54] |
| Acceptance and training | OIB acceptance signed 9 December covers services to date and authorises implementation invoicing with a 10 December billing cut-off. The KR signature area is blank. The deck records partial readiness, UAT/acceptance In Progress and formal training pending. No signed final test result, completed handover or project closure found. [S12, S49–S51, S54, S56] |
| Budget | CMF approved **OMR 84,053.550** on 16 June (Capex 1,702.050 and Opex 82,351.500). December allocation, commitments and recorded invoices each total **OMR 82,890.300**. Brand Protection accounts for 23,265.000 and NDR for 59,625.300. Additional KR invoice 3070007306 for 11,924.850 brings the PO balance to zero. Workbook savings are zero. Reconcile the **OMR 1,163.250** gap to the approved total. Payment and the carry-forward treatment flagged on slide 14 remain unconfirmed. [S6–S7, S42, S49, S53] |

### Reading the supplier tracker

- **As saved** the 13 December workbook reports **33/53 Done (62% rounded), 12 In Progress, 8 Not Started, 0 Blocked and 20 flagged overdue**. Both SIEM rows moved from N/A to Done, explaining the change from the 31/51 (61%) shown to PSG. These figures count tasks. They do not measure accepted project scope. The overdue formula uses TODAY(). [S36, S49–S50]
- **Device configurations are Done** per Jordan. Tracker H36:H39 pulls protected formula results from Appliances Y6:Y9. All four Initial Configuration entries and SPAN configured/validated steps are Done. Only Q6:Q8 (Console & iDRAC Reachable for DC, HQ and DR) are blank, leaving three nodes at 11/12. BCP is already Done. Retain the PM update without supplying individual check results or dates that were not provided. [S50, S55]
- **Site traffic validation is closed** per the PSG deck even though Tracker rows 45–47 still show In Progress. Link the test records to the PM update. The Checklists completion fields are blank and Setup still assigns the PM to multiple technical roles. Follow the named leads above. [S27, S49–S50]
- **Remaining work** includes response tests (80) to follow under the agreed BAU approach, tuning and post-baseline review (85, 87), as-built documentation, guides, knowledge transfer, risk and deferred scope decisions, access transition and final sign-off (90–95). The tracker records all six handover tasks as Not Started despite handover preparation reported at PSG. The BAU decision applies specifically to response activities. [S49–S51, S58]

## Dates and acceptance gates

Original request 25 November 2025. Initiation approval was reported for December 2025, exact start TBC. CMF changed the original 16 June 2026 closure to 12 November on 16 June. The bank PSG kick-off was 7 July, supplier kick-off activities 5 August, and vendor implementation start 7 October. The October plan and rollback documents have blank approval blocks. [S6–S7, S27–S30, S50]

| Activity | Current date treatment |
| --- | --- |
| Workshop and prerequisites | Workshop 7 October. Supplier records prerequisite exchange on 28 October and remaining access/connectivity steps by 19 November. The detailed change and test references still need reconciliation. [S50] |
| Deployment and learning | Deployment and traffic windows of 2–5 and 9–12 November were planned. Learning started 12 November per tracker, with a 19 November–3 December plan window. The deck reports completion. Exact actual dates and any restart date remain TBC. [S27, S49–S50] |
| Vendor handover | Tracker C10 retains the passed 10 December target. The 9 December service acceptance and 10 December billing cut-off do not establish final handover. [S50–S51] |
| UAT, tuning and tests | The 13–17 December UAT window and 17 December conditional acceptance were proposals. Slide 7 shows tuning through 20 December. Slide 10 replaces 9 December with 7 January for response testing. Slide 9 and tracker row 80 retain 9 December. PSG agreed to handle remaining response activities under BAU. Actual BAU timing and test results are TBC. [S49–S50, S58] |
| Stabilisation and closure | The earlier proposal allowed 20 December–7 January for stabilisation, 10–12 January for the pack and 14 January for closure. PSG approved the email route on 9 December, with the presentation targeted for the following week. Circulation and formal closure dates TBC. [S39, S49, S58] |

## Action register

These IDs preserve the earlier action history. Owner routes reflect the available evidence. Unconfirmed dates are TBC.

| ID | Action and owner route | Current position |
| --- | --- | --- |
| H01 | Sponsor escalation – Mohammad Amir | Prerequisite escalation evidenced on 22 October. [S15] |
| H02 | Prerequisites and access – Adil Al Sinawi, vendor and PM | Supplier reports Done by 19 November. Collect change and test references. [S20, S50] |
| H03 | Plan and tracker – vendor/KR | Received, including all five workbook tabs. Plan approval remains separate. [S27, S50] |
| H04 | Plan reconciliation – PM, technical and network leads, vendor | Open. Align milestone dates, effort, actual owners, integration scope and response testing. [S27–S28, S49–S50] |
| H05 | Brand Protection – Jordan Arthur | Live confirmed. Actual day and administration overview TBC. [S52] |
| H06 | Closure documentation and presentation – Jordan Arthur | PSG agreed the route on 9 December. Prepare both documents for email circulation. The deck targets the week after the meeting for the presentation. Exact submission date TBC. [S49, S58] |
| H07 | IBRR gap – PM with Compliance | Evidence submitted. Validation and formal gap closure unconfirmed. [S52] |
| H08 | Obtain and circulate detailed plan – Jordan Arthur | PSG presentation confirmed on 9 December. Updated workbook labelled 13 December available. Detailed plan circulation and PSG confirmation of dates remain unverified. [S49–S50, S52, S55] |
| H09 | Project closure by email – Jordan Arthur and PSG members | Approved process. PM to email both documents and members to review and confirm closure. Submission, decision and actual closure date remain pending. [S58–S59] |
| H10 | Conditional DC target | Superseded by confirmed device completion. Actual DC completion date TBC. [S52, S55] |
| H11 | Daily owner/date tracker – Jordan Arthur | Current workbook available. Daily circulation and corrections to technical owners unconfirmed. [S15, S50] |
| H12 | Dedicated Network support – Adil Al Sinawi, IT Security and vendor | Progress evidenced. Full 20-day coverage unconfirmed. [S15, S24] |
| H13 | Switch utilisation evidence – Network | Historical 30-day data and threshold decision remain undocumented. Site traffic validation is separately closed. [S16, S21, S49] |
| H14 | Site access – vendor/KR and PM | Follow-up sent 26 October. Access and installation have since progressed to all-site deployment. [S24–S25, S50, S54] |
| H15 | Network register – PM and service owners | Confirm supporting change/test references against S20 and the network task log. [S20, S50, S57] |
| H16 | Implementation methods – vendor, Network and PM | Revised plan and general rollback received. Site change, test and approval links remain to reconcile. [S27–S28] |
| H17 | PM change request – Jordan Arthur | General firewall approval recorded for 19 November. Link to the separate planned PM request unconfirmed. [S22, S50] |
| H18 | Deployment and site traffic – Network and LinkShadow with Ahmed Al Ghamari | Configuration complete. Site validation and traffic risk closed per PM. Reconcile workbook entries and actual evidence only. [S49–S51, S54–S55] |
| H19 | Response activities under BAU – owner and timing TBC | PSG approved the transfer and staged introduction of targeted actions, allowing time for fine-tuning. Actual handover, execution and test evidence still to confirm. Track FR621/FR622 and LSSR4806 with vendor, technical lead and PM. [S49–S51, S58] |
| H20 | Tuning, UAT and operational handover – IT Security with vendor support | In progress per PSG. Confirm anomaly review, testing, defect disposition, formal training and handover. KR invoicing acceptance is limited to delivered services. [S49–S51, S54, S56] |
| H21 | Financial close – PM, Finance, operational owners and Sponsor | All PO amounts recorded as invoiced. Confirm payment, treatment of the OMR 1,163.250 difference, tax and carry-forward. [S49, S51, S53] |

## Decisions and dated changes

| Event or source date | Position and effect |
| --- | --- |
| 25 November 2025 to 7 July 2026 | Original request, December initiation and 26 January hold/RFP direction preceded the 16 June CMF cost and schedule approval and 7 July kick-off. [S6–S7, S29] |
| 31 August to 22 September | August Scope/Cost Green, Schedule Amber. Both contracts subsequently reported signed at September PSG. [S1, S5] |
| 22–27 October | PSG rejected the prior rebaseline pending a confirmed detailed plan, agreed Schedule Red and recorded Brand Protection live. Sponsor directed daily tracking and dedicated support. Network coordination, register, site follow-up and rollback work followed. [S13, S15–S25, S28, S52] |
| 11–30 November | Sensor integration progressed with earlier traffic exceptions. PM identified Ahmed as technical lead and required SIEM-centred logging and meaningful response. Supplier reported two plugin limitations. Later site validation updates supersede the historical traffic concerns. [S24, S49–S51] |
| 1–3 December | Tracker v1.1 reported 61%. Jordan selected 16 slides, reported M3/M4 and AD/SMTP/SIEM Done and requested the January schedule proposal. The demonstration images were added. The planned 2 December meeting was postponed. [S36, S39–S48] |
| 9 December PSG, details supplied 16 December | At Marsa, 3:30 pm, Jordan presented v1.2 and demonstrated the solutions. Members received the demonstration well. PSG approved transfer of response activities to BAU and staged targeted actions, and accepted the Sponsor’s proposal for the PM to submit formal closure documents and a presentation. Ahmed Al Harthy supported email circulation. Final closure pending. [S49, S55, S58] |
| 9 December services acceptance | Jordan signed for services delivered to date and authorised invoicing. Remaining OEM commitments and final closure are separate. [S51] |
| December budget sheet, reviewed 16 December | The additional KR invoice raised recorded spend from OMR 70,965.450 to OMR 82,890.300 and reduced the PO balance to zero. Exact invoice and settlement dates TBC. [S42, S53] |
| 13 December tracker label | Full workbook available. Both SIEM tasks now Done, changing the reported count to 33/53. Outstanding formula flags and handover status require reconciliation. [S50] |
| 16 December PM confirmation | Jordan explicitly confirmed device configurations are complete despite the Excel flags. Exact completion dates were not supplied. [S55] |
| 16 December minutes | Prepared the 9 December minutes in the October format using Jordan’s account, the prior attendance roster and the presented deck. The draft records meeting-day facts only. The later tracker and subsequent device confirmation remain separate. [S13, S49–S50, S52, S55, S58–S59] |

For extended history, see the preserved v1.13, v1.14 and v1.19 snapshots in `NDR and Brand Protection/Project Updates`.

## Source index and deliverables

Paths are relative to the folder containing this handoff. References S1–S48 retain the numbering used in v1.19. Historical working files are preserved.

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
| S13 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Oct26_DRAFT_v0.3.docx` — October working minutes. See S52 for the v1.1 PDF. |
| S14 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Oct26.docx` — unversioned source for v0.3, preserved. |
| S15 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation_1.msg` — Adil 22 October 20:49 plus Sponsor directions. **Locator corrected 1 December:** the unsuffixed filename now holds S24. |
| S16 | Jordan's 26 October instructions/correction and supportive reply drafted in chat — measurement-first collaborative direction, PM response authority; sending not established. |
| S17 | Jordan's 25 October 17:22 email/site-details context supplied 26 October — IDs/access request; later follow-up sending evidenced in S25. |
| S18 | Jordan's 26 October allocations/inventory/zones/rules and explicit range corrections — current user-supplied addressing source. |
| S19 | `NDR and Brand Protection/NDR/Tech Docs/Linkshadow NDR installation prerequisites.pdf` pp5–7 — vendor fields/matrix. |
| S20 | `NDR and Brand Protection/tECH dOCS/NDR_Consolidated_Network_Register_26Oct2026_DRAFT_v0.1.docx` and PDF — working allocations/14 flows/C01–C12; not implemented-rule proof. |
| S21 | Network reply pasted 26 October, original timestamp absent — installation support, thresholds/baselines, methods, Adil/Infrastructure route. |
| S22 | `NDR and Brand Protection/Project Plan/NDR Network Tasks 26Oct2026v1.0.xlsx` and user request — 29-task editable log, blank completion fields; separate CR reply planned only. |
| S23 | Adil 26 October 13:28 pasted email — methods request, Mohamed Amor Al Harthi full name. |
| S24 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation.msg` — Jordan 30 November 08:09 plus quoted October–November chronology. |
| S25 | `NDR and Brand Protection/Email Correspondence/RE_ OIB – LinkShadow NDR Implementation_2.msg` — Jordan's **sent** site-information follow-up 26 October 10:39. Earlier allocations in it are superseded by S20. |
| S26 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26.pdf` — earlier 1 December 55% / 28-of-51 export, superseded for current status by S36; preserved. |
| S27 | `NDR and Brand Protection/Project Plan/LinkShadow OIB - Project Plan_V1OIB.pdf` — revised content; cover still 20 October v1.0, blank approval. |
| S28 | `NDR and Brand Protection/Project Plan/LinkShadow_OIB_Rollback_Plan.pdf` — 27 October v1.0, unsigned general rollback. |
| S29 | `NDR and Brand Protection/CMF Documents/QC Files/NDR Project_Initiation_Request_Form_CMF.pdf` pp2–3; `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_7July26.docx` — original request/closure and evidenced PSG kick-off. |
| S30 | `Project Governance Docs/Project_Mgmt_Induction_2025_V2.0.pdf` pp6–7/10 — baseline, RAG, rebaseline and PSG/CMF roles. |
| S31 | `Templates/Project_Steering_Group_Slides_Template_Jan2025.pptx`; `Templates/Project_Rebaseline_Request_Form_2025.docx` — initial requested presentation now superseded by S37; Word rebaseline form and prerequisite approvals remain current. |
| S32 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.1.pptx` and PDF — earlier 16-slide January-template draft, locally rendered/reviewed; superseded, preserved. |
| S33 | `NDR and Brand Protection/CMF Documents/Rebaseline/NDR_Brand_Protection_Rebaseline_Request_02Dec2026_DRAFT_v0.1.docx` and PDF — earlier 11-page schedule draft, locally rendered/reviewed; superseded by S39, preserved. |
| S34 | Jordan's 1 December 2026 request in this conversation — review current plan/new local emails; positive dated 2 December PSG update; new rebaseline for mid-January. Exact 14 January and intermediate gates are PM planning proposals selected for review. |
| S35 | Jordan's earlier 1 December correction — updated tracker and Waterfront presentation fonts/titles. v0.2 retained all 25 slots; later user selection S40–S41 supersedes that selection. Minutes preference unchanged. |
| S36 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26_v1.1.pdf` — Earlier 1 December export used in the PSG deck. Now superseded by S50. |
| S37 | `Templates/Waterfront Project PSG Meeting_14_07_26.pptx` — corrected preferred PSG **presentation** reference; 25-slide sequence/titles and typography. Do not import Waterfront facts. |
| S38 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.2.pptx` and PDF — previous 25-slide Waterfront-based deck, locally rendered/reviewed for titles/fonts/overflow; superseded by selected 16-slide S44, preserved. |
| S39 | `NDR and Brand Protection/CMF Documents/Rebaseline/NDR_Brand_Protection_Rebaseline_Request_02Dec2026_DRAFT_v0.2.docx` and PDF — Pre-meeting schedule draft and PDF. No decision inferred. |
| S40 | Jordan's 1 December instruction — preserve his reduced deck; remove Draft references; match modified footer and actual page count; use new Budget folder record. Request at that point was schedule-only 14 January rebaseline/closure. |
| S41 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.3.pptx` — Jordan’s reduced 16-slide source. |
| S42 | `NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Oct26.xlsx` — later supplied transaction position; October-named file with no explicit accounting cut-off. Totals allocation/commitments 82,890.300; recorded invoice spend 70,965.450; PO balance 11,924.850; savings 0.000. Not formal budget reapproval. |
| S43 | `NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Sep26.xlsx` — comparison: commitments 82,890.300; recorded spend 13,959.000; PO balance 68,931.300. No payment dates/cut-off established. |
| S44 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_v1.0.pptx` and same-name PDF — Cleaned presentation and PDF before dashboard images. |
| S45 | Jordan’s 1 December request in this conversation — add both Meeting Docs images, nicely centred, to the existing Product Demonstrations slide. |
| S46 | `NDR and Brand Protection/Meeting Docs/Brand Protection Proof.png` and `NDR and Brand Protection/Meeting Docs/NDR Proof.png` — user-supplied SOCRadar and LinkShadow dashboard screenshots; original files preserved. No new formal acceptance or event date inferred. |
| S47 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_v1.1.pptx` and same-name PDF — Earlier presentation and PDF with demonstration images. S49 is the presented version. |
| S48 | Jordan’s 3 December 2026 reply in the earlier project conversation — planned 2 December PSG postponed to next week because of PSG member availability; exact new meeting date/time/location TBC. No rebaseline approval reported. COO update prepared in chat using the supplied prior-month style; sending is not evidenced. |
| S49 | `NDR and Brand Protection/MoM/PSG/NDR & Brand Protection PSG_09Dec26_v1.2.pptx` — presented deck, slides 3–4 and 6–15. Slide 16 and some notes retain 2 December content. Read the strike-through edits on slides 10 and 15. |
| S50 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_13Dec26.xlsx` — Tracker J5:J10, 35–50, 61–62, 71–95, Appliances L6:Y9, Checklists, Issues & Changes row 6 and Setup rows 8–45. |
| S51 | `NDR and Brand Protection/OIB_Implementation_Services_Acceptance.pdf` — 9 December, pp. 2–3, delivery summary, feature requests, billing scope and OIB signature. |
| S52 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_22Oct26v1.1.pdf` — October decisions and actions, pp. 1–2. |
| S53 | `NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Dec26.xlsx` — Project Budget Sheet, rows 3, 10–13 and 21. A1 retains a Waterfront heading. NDR and Brand Protection line items match the prior workbook. |
| S54 | `NDR and Brand Protection/tECH dOCS/Testting Strategy_NDR.xlsx` — Implementation Progress B2:D13, 11 activities Implemented and detection fine-tuning Ongoing. No dated UAT results or sign-off. |
| S55 | Jordan Arthur’s 16 December 2026 update in this workspace — 9 December presentation, well-received demonstration, updated tracker and completed device configurations. |
| S56 | `NDR and Brand Protection/Contract/NDR/Service Agreement - NDR FINAL.pdf` p. 21 and `NDR and Brand Protection/Contract/NDR/Licensing Agreement - NDR FINAL V2.pdf` p. 25 — operational delivery, documentation, training and final testing criteria. |
| S57 | `NDR and Brand Protection/Project Plan/NDR Network Tasks 26Oct2026_v1.1.xlsx` — earlier network actions, completion fields blank. |
| S58 | Jordan Arthur’s 16 December 2026 meeting notes and clarification in this conversation — 9 December, Marsa at 3:30 pm, Yafin Al Kharusi the only absentee, decisions on BAU and the closure submission by email, including the Sponsor’s proposal and Ahmed Al Harthy’s support. |
| S59 | `NDR and Brand Protection/MoM/PSG/MOM - NDR & Brand Protection Project_09Dec26_DRAFT_v0.1.docx` and same-name PDF — two-page draft in the S13/S52 style, checked visually with the original branding and the standard two-working-day review notice. BAU owner and timing TBC. |

Local working extracts/audits are under `.codex-work/psg-02dec/` (`email_evidence.txt`, `plan_evidence.txt`, `baseline_evidence.txt`, `tracker_update_evidence.txt`, `user_v03_change_review.txt`, `budget_evidence_latest.txt`). They aid traceability; original documents/emails govern. Raw email extracts must remain internal. No project material was externally researched/uploaded; no assistant messages were sent externally.

## Working rules and preferences

- Read this live file in full first on each project turn, including recovery/compaction; then inspect task-specific sources. This applies within this workspace, not unrelated chats.
- Update after material sessions or “update handoff”; increment version, reconcile actions/history/source dates together and save a new dated snapshot under `NDR and Brand Protection/Project Updates`, preserving earlier files.
- Distinguish Confirmed, supplier-reported, In progress, Pending approval, Proposed, Not confirmed and Superseded. A plan target, meeting invitation, sent email or receipt is not actual acceptance/approval.
- Keep concise; use dated snapshots for extended history and preserve original sources.
- Use British English, full names and “Cybersecurity”. IT Security owns 1LoD implementation, functional testing/UAT and technical acceptance; Information Security owns 2LoD governance/challenge/independent assurance. Penetration testing remains 2LoD.
- Preferred PSG minutes quality reference remains the accepted 22 September DRAFT v0.1 named by Jordan. The shorter S1 filename was found; rename/sign-off history is unknown. Preserve S1 and original 7 July source; use OIB branding/navy tables, editable Word, clear developed discussion, supported owners/dates or TBC, clean pagination and visual review.
- PSG presentation styling reference remains `Templates/Waterfront Project PSG Meeting_14_07_26.pptx` [S37]. **Jordan's 16-slide selection [S41, S49] overrides the earlier all-25 implementation for this deliverable**: preserve trimmed order, removed category labels and Product Demonstrations slide with both images; do not reinsert deleted sections. Align agenda/notes to selected content, and do not fabricate demonstration outcomes.
- Retain Calibri headings/cover/agenda **72/80/66/28 pt** and Helvetica Neue body **32/36 pt**, tables **24/32 pt** (issues 18 pt). Current modified footer: **Helvetica Neue 18 pt**, x **112**, y **1015**, width **1070**, height **21.81** points; remove Draft references and use actual pages **1–16** consistently. Removing Draft labels does not establish approval. Check all selected slides visible and PDF page count. Accepted 22 September Word minutes reference remains unchanged.
- The positive PSG tone requested 1 December must remain evidence-based, with dated progress and a credible gated path. Do not convert proposals into commitments or conceal the integration capability issue.
- OIB Internal: use local sources; no external research/upload of project information without explicit authorisation. Do not infer approvals, spend, action closure or actual dates from labels/elapsed time.

**Latest checkpoint** v1.21 records the 9 December attendance, BAU decision, agreed closure process and completed draft minutes in Word and PDF. Jordan Arthur’s closure submission and PSG email confirmation remain pending. Snapshot saved at `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_16Dec2026_v1.21.md`.
