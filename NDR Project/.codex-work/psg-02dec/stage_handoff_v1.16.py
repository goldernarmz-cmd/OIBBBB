from pathlib import Path
p=Path(r'D:\VS\NDR Project\PROJECT-HANDOFF.md')
s=p.read_text(encoding='utf-8-sig')
s=s.replace('**Version:** 1.15','**Version:** 1.16',1)
a=s.index('**Latest supporting evidence:**')
b=s.index('\n\n## Start the next session here',a)
s=s[:a]+'''**Latest supporting evidence:** Jordan's edited presentation supplied/reviewed on 1 December [S40–S41] reports milestone-level completion of appliances, traffic and AD/SMTP/SIEM; actual completion dates and formal acceptance are not supplied. Supplier task evidence remains the 1 December v1.1 tracker [S36]. Latest supplied financial record is the October-named budget workbook, reviewed 1 December; its accounting cut-off is unstated [S42]. **Latest saved email reviewed:** Jordan's 30 November 08:09 Muscat message/quoted chain [S24]. Revised plan retains 20 October v1.0 cover; rollback is dated 27 October. These dates remain separate from maintenance/review dates. [S27–S28]'''+s[b:]
a=s.index('**Current position:**')
b=s.index('\n\n**Governing baseline:**',a)
s=s[:a]+'''**Current position:** Jordan's latest edited PSG presentation marks **M3 appliances, M4 traffic/discovery and AD/SMTP/SIEM Done**. Treat these as **PM-reported milestone updates supplied 1 December**, preserving the user changes. No exact actual completion dates, signed technical acceptance or full project closure are established. The retained supplier metric remains **61%: 31/51 tasks Done, 12 In Progress, 8 Not Started, 0 Blocked, 11 overdue**. Its three appliance rows and three traffic rows still In Progress, and two SIEM rows N/A, require reconciliation with the newer PM status; do not silently change either source or derive a new percentage. One unnamed sensor, accounts and whitelisting were newly Done in that tracker with actual dates blank. UAT, final tuning/response validation, training and handover remain acceptance gates. [S36, S40–S41]'''+s[b:]
s=s.replace('The prepared pack proposes','The current presentation and retained rebaseline request propose',1)
s=s.replace('[S27, S34, S36, S38–S39]','[S27, S34, S36, S39, S44]',1)
a=s.index('**Immediate priorities for the 2 December PSG:**')
b=s.index('\n\n## Current recorded position',a)
s=s[:a]+'''**Immediate priorities for the 2 December PSG:**

1. Review the cleaned **16-slide v1.0 presentation** [S44], preserving Jordan's selected slides and latest milestone updates. Draft labels are removed and the modified footer is standardised/pages renumbered 1–16; local QA is being finalised. The single requested PSG decision is **schedule-only rebaseline/closure on 14 January 2027**; it is not approval already obtained. Do not restore deleted slides or the previous broader decision list. [S40–S41]
2. Use **2 December** for initial PSG/plan-capability confirmation, **3 December** for the written integration capability matrix (LinkShadow/Ahmed), and **6 December** for the risk-resolution checkpoint. These are proposed gates, not proven vendor commitments. Sangfor EDR/FortiMail plugins were unavailable on 24 November with no release date; obtain supported detection/enrichment/response, dates and tests. Jordan's 30 November SIEM-centred direction remains relevant. [S24, S41, S44]
3. Reconcile PM-reported M3/M4/AD/SMTP/SIEM Done with the supplier task tracker; obtain actual dates, per-site/test evidence and full Appliances/Setup/Checklists sheets. Earlier BCP SPAN/DR concerns must be reconciled against the later PM completion update, rather than repeated as unchanged current status. Confirm the actual learning/restart window before final tuning/UAT. [S24, S36, S41]
4. Follow the PSG/Sponsor/CMF schedule-rebaseline route. **The Word rebaseline remains v0.2 and was not updated in this turn**: refresh its financial and latest PM-status references before CMF submission as needed. The vendor 10 December target remains separate from proposed bank operational acceptance/closure. [S30–S31, S39]
5. Reconcile the October workbook totals to the June approved budget, supporting invoices/payment position and tax treatment; its **OMR 1,163.250 difference is not certified savings**. Obtain Brand Protection Compliance/IBRR closure, actual go-live day and administration-overview evidence; these remain unconfirmed. [S13, S42–S43]
'''+s[b:]
# Replace current table rows directly, keeping dated source distinctions.
lines=s.splitlines()
repl={
'| NDR physical/platform deployment |': '| NDR physical/platform deployment | Latest PM presentation marks M3 appliances **Done**, supplied 1 December; actual completion dates not given. Earlier supplier email reported all sensors integrated 17 November, with BCP SPAN exception. [S24, S41] | Supplier tracker still has three deployment rows In Progress and one unnamed sensor Done (actual blank). Reconcile task/site records and acceptance evidence; preserve PM status without inventing completion dates. [S36] |',
'| Foundations |': '| Foundations | PM presentation marks AD/SMTP/SIEM **Done**. Tracker separately records AD/users/groups 12 November, AD console/SMTP 3 November, Azure/Entra 12 November and dashboards through 22 November. Accounts/whitelisting are Done with actual dates blank. [S36, S41] | PM milestone completion and supplier dated tasks are separate evidence. Signed UAT/full-scope acceptance remain unconfirmed. |',
'| Traffic/stability |': '| Traffic/stability | Latest PM presentation marks M4 traffic/discovery **Done**, without actual date/test record. [S41] | Tracker still marks SPAN, throughput and DHCP/DNS checks In Progress. Reconcile later PM completion with earlier BCP absence/DR instability and obtain sustained coverage/test evidence; do not reverse the PM update. [S24, S36] |',
'| SIEM |': '| SIEM | Latest PM presentation includes SIEM in the completed AD/SMTP/SIEM milestone. [S41] | Revised plan includes SIEM forwarding, supplier tracker marks two rows N/A, and PM 30 November keeps SIEM central for syslog/response value. Reconcile architecture/test/actual records against the later PM completion statement; no automatic scope removal or formal acceptance inferred. [S24, S27, S36] |',
'| Budget |': '| Budget | June approved baseline remains **OMR 84,053.550** (Capex **1,702.050**, Opex **82,351.500**, Year-1 RTB N/A). Latest October-named workbook records allocation/commitments **82,890.300**, invoice-record spend **70,965.450**, PO balance **11,924.850**, workbook savings **0.000**. [S6–S7, S42] | Workbook accounting cut-off/payment dates are unstated. **OMR 1,163.250** below formal approval requires reconciliation, not certified savings or a new cost baseline. No additional budget requested; extension coverage and actual clearance/settlement remain to confirm. |',
'| Four appliances |': '| Four appliances / M3 | 2–5 November | PM reports Done in latest presentation, actual dates TBC. Supplier tracker retains 3 In Progress / 1 unnamed Done; reconcile. |',
'| Traffic ingestion/discovery |': '| Traffic ingestion/discovery / M4 | 9–12 November | PM reports Done, actual date TBC; supplier SPAN/throughput/DHCP/DNS rows still In Progress. |',
'| AD / alerting / dashboards |': '| AD / alerting / dashboards | 16 / 17 / 18 November | Latest PM presentation reports AD/SMTP/SIEM Done; supplier SIEM N/A treatment and actual evidence need reconciliation. |',
'| H06 |': '| H06 | Reconcile forecast/closure impact — Jordan. | **Schedule-only 14 January request retained**. Current Word v0.2 unchanged this turn; refresh latest PM status/finance references before submission. Formal route H09. [S39–S41] |',
'| H07 |': '| H07 | Brand Protection Compliance validation/IBRR closure — PM coordinates Compliance. | **Open**: evidence submission confirmed, validation/gap closure not. Proposed closure-pack follow-up by 12 January; not a Compliance commitment. [S13, S44] |',
'| H08 |': '| H08 | Obtain updated plan/tracker and circulate to PSG — Jordan, 22 October PSG action. | **Partially progressed**: current tracker and cleaned user-selected 16-slide v1.0 presentation available/being finalised. Actual circulation, PSG confirmation and full tracker receipt not established. [S27, S36, S44] |',
'| H09 |': '| H09 | Resubmit rebaseline after plan confirmation — Jordan. | **Pending approval/submission**. Current presentation requests only schedule rebaseline/14 January closure. PSG planned 2 December; Sponsor approval of completed/refreshed form and CMF decision remain separate. Submission date TBC. [S30–S31, S39–S41, S44] |',
'| H18 |': '| H18 | Reconcile site traffic/stability and acceptance evidence — Network/LinkShadow with Ahmed technical acceptance. | **PM reports M3/M4 Done** in latest presentation; actual dates/test records not supplied. Reconcile 3 supplier appliance/3 traffic rows still In Progress and earlier BCP/DR evidence. Risk checkpoint 6 December remains proposed. [S24, S36, S41] |',
'| H19 |': '| H19 | Confirm integration capabilities/scope and prove response — vendor with Ahmed/PM. | **Open**. Initial PSG/capability confirmation 2 December; matrix 3 December (LinkShadow/Ahmed); integration-risk checkpoint 6 December — proposed gates. Response-test target 9 December unchanged; feature releases uncommitted. [S24, S36, S41, S44] |',
'| H21 |': '| H21 | Closure evidence and commercial/financial reconciliation — Jordan, Finance, operational owners/Sponsor. | **Partly evidenced**: October workbook records OMR 82,890.300 commitments / 70,965.450 invoice spend / 11,924.850 PO balance / 0.000 savings. Reconcile OMR 1,163.250 to approved 84,053.550, invoices/tax/payment clearance and extension coverage; accounting cut-off TBC. Pack 10–12 January/closure 14 January remain proposed. Update retained Word request before CMF submission. [S39, S42–S44] |'
}
for k,v in repl.items():
 hits=[i for i,l in enumerate(lines) if l.startswith(k)]
 assert len(hits)==1,(k,len(hits))
 lines[hits[0]]=v
s='\n'.join(lines)+'\n'
# Update current closure/action references to final presentation; historical source rows remain unaltered.
a,b=s.split('## Decisions and dated changes',1)
a=a.replace('[S38–S39]','[S39, S44]').replace('[S27, S30–S31, S38–S39]','[S27, S30–S31, S39, S44]')
s=a+'## Decisions and dated changes'+b
# Keep brief dated history instead of accumulating full presentation edit history.
a=s.index('| 1 December | Reviewed new emails')
b=s.index('\n\nEarlier 1 December',a)
s=s[:a]+'''| 1 December, earlier checkpoints | Reviewed emails/plan/governance; initial tracker 55%, then updated v1.1 61%. Produced v0.1 then Waterfront-based 25-slide v0.2 and matching Word rebaseline v0.2. | Prior v1.14/v1.15 handoffs preserve those checkpoints/sources. No approval inferred. [S26–S39] |
| 1 December, latest user edit | Jordan reduced the deck to 16 selected slides with a Product Demonstrations holding slide; marked M3/M4/AD/SMTP/SIEM Done without actual dates; narrowed PSG request to schedule-only 14 January closure; asked removal of Draft labels and uniform modified footer/page numbers. | Latest PM report/presentation preference supersedes earlier 25-slide selection for this deliverable. Vendor 61% task metric remains separately unchanged. Clean v1.0 and matching PDF being finalised; source v0.3 preserved. [S40–S41, S44] |
| 1 December budget review | October-named workbook adds Brand Protection 40% invoice and KR invoice versus September: recorded spend now OMR 70,965.450; commitments 82,890.300; PO balance 11,924.850; workbook savings 0.000. | Financial record progression, accounting cut-off unstated. Difference to June approved total OMR 1,163.250 remains unreconciled, not savings. No transaction dates backdated from file labels. [S42–S43] |'''+s[b:]
s=s.replace('The implementation retains the reference?s','The implementation retained the reference’s')
# Source descriptions clarify current versus historical deliverables.
s=s.replace('v0.1 preserved. |\n| S39','v0.1 preserved. Later user-selected 16-slide version/current S44 supersedes this selection. |\n| S39')
s=s.replace('Pending PSG/Sponsor/CMF approvals; v0.1 preserved. |','Pending PSG/Sponsor/CMF approvals; v0.1 preserved. This Word request was not changed during the later user-slide cleanup/finance review; refresh before submission. |')
needle='| S39 |'
i=s.index(needle)
j=s.index('\n',i)
s=s[:j]+'''
| S40 | Jordan's latest 1 December instruction in this conversation — preserve his reduced deck; remove Draft references; match modified footer and actual page count; use new Budget folder record. Latest request is schedule-only 14 January rebaseline/closure. |
| S41 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.3.pptx` — user-edited 16-slide source, all visible; latest PM milestone/selection/date/approval-request changes, preserved unchanged. |
| S42 | `NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Oct26.xlsx` — later supplied transaction position; October-named file with no explicit accounting cut-off. Totals allocation/commitments 82,890.300; recorded invoice spend 70,965.450; PO balance 11,924.850; savings 0.000. Not formal budget reapproval. |
| S43 | `NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Sep26.xlsx` — comparison: commitments 82,890.300; recorded spend 13,959.000; PO balance 68,931.300. No payment dates/cut-off established. |
| S44 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_v1.0.pptx` and same-name PDF — cleaned user-selected 16-slide presentation, no Draft filename/visible labels, consistent modified footer/pages 1–16, latest workbook budget and PM status retained. Local rendering, visual and content QA being finalised. No formal PSG/CMF approval or technical acceptance implied by version/name. |'''+s[j:]
s=s.replace('`tracker_update_evidence.txt`)','`tracker_update_evidence.txt`, `user_v03_change_review.txt`, `budget_evidence_latest.txt`)')
# Replace superseded blanket all-25 preference with the actual latest selection and footer.
a=s.index('- Preferred PSG **presentation** reference, corrected 1 December:')
b=s.index('- The positive PSG tone',a)
s=s[:a]+'''- PSG presentation styling reference remains `Templates/Waterfront Project PSG Meeting_14_07_26.pptx` [S37]. **Jordan's latest 16-slide selection [S41] overrides the earlier all-25 implementation for this deliverable**: preserve trimmed order, removed category labels and new Product Demonstrations holding slide; do not reinsert deleted sections. Align agenda/notes to selected content, and do not fabricate demonstration outcomes.
- Retain Calibri heading/cover/agenda and Helvetica Neue body/table styling from the accepted reference. Current modified footer: **Helvetica Neue 18 pt**, x **112**, y **1015**, width **1070**, height **21.81** points; remove Draft references and use actual pages **1–16** consistently. Removing Draft labels does not establish approval. Check all selected slides visible and PDF page count. Accepted 22 September Word minutes reference remains unchanged.
'''+s[b:]
a=s.index('**Latest checkpoint:**')
s=s[:a]+'''**Latest checkpoint:** v1.16 records Jordan's selected 16-slide deck and PM-reported M3/M4/AD/SMTP/SIEM completion, kept distinct from the unchanged 61% supplier task tracker and missing actual/acceptance evidence. Clean presentation v1.0/PDF, consistent no-Draft footer/pages and latest October-workbook budget are being finalised and checked; user v0.3 and earlier versions remain preserved. Workbook commitments OMR 82,890.300, recorded invoice spend 70,965.450, PO balance 11,924.850 and savings 0.000 do not replace June approval 84,053.550; difference 1,163.250 requires reconciliation. Latest PSG remains 22 October; latest email 30 November. Schedule Red and approved 12 November closure unchanged; schedule-only 14 January request/other recovery gates remain pending. Word rebaseline v0.2 was not updated this turn: refresh finance/latest PM-status references before CMF submission as needed. Next: finish presentation QA, record PSG outcome and evidence/date reconciliation, then Sponsor/CMF route. Snapshot intended after review: `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_01Dec2026_v1.16.md`.
'''
out=Path(r'D:\VS\NDR Project\.codex-work\psg-02dec\PROJECT-HANDOFF-v1.16-next.md')
out.write_text(s,encoding='utf-8')
print('Saved',out,'words',len(s.split()))
