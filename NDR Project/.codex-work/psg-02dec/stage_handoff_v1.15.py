from pathlib import Path
p=Path(r'D:\VS\NDR Project\PROJECT-HANDOFF.md')
s=p.read_text(encoding='utf-8-sig')
head,history=s.split('## Decisions and dated changes',1)
# These references in the current-position/action sections must point to current v0.2 artifacts and v1.1 tracker.
head=head.replace('**Version:** 1.14','**Version:** 1.15',1)
head=head.replace('**Latest supporting evidence:** supplier tracker dated 1 December 2026 [S26].','**Latest supporting evidence:** updated supplier tracker dated 1 December 2026, filename v1.1 [S36]; the earlier 55% export [S26] is preserved as the prior checkpoint.')
head=head.replace('The 1 December tracker reports **28 of 51 in-scope tasks Done (55%)**, 13 In Progress, 10 Not Started and 12 overdue. This is supplier task-count progress, not independently accepted completion of the overall two-workstream project. All four appliance deployment/validation rows and three traffic-validation rows remain In Progress.','The updated 1 December tracker reports **31 of 51 in-scope tasks Done (61%)**, 12 In Progress, 8 Not Started, 0 Blocked and 11 overdue. This is supplier task-count progress, not independently accepted completion of the overall two-workstream project. Three appliance deployment/validation rows and three traffic-validation rows remain In Progress. One **unnamed sensor** row (planned 5 November), analyst/administrator accounts and agreed anomaly whitelisting are newly Done; **all three actual completion dates are blank**. Do not assign the sensor to a site or treat its planned date as actual completion. No target dates changed.')
head=head.replace('[S24, S26]','[S24, S36]')
head=head.replace('[S6–S7, S13, S26–S28]','[S6–S7, S13, S27–S28, S36]')
head=head.replace('[S26–S27, S32–S34]','[S27, S34, S36, S38–S39]')
head=head.replace('Review the prepared deck and schedule-only rebaseline request [S32–S33]','Review the revised v0.2 deck and schedule-only rebaseline request [S38–S39]')
head=head.replace('[S24, S26–S27]','[S24, S27, S36]')
head=head.replace('[S30–S33]','[S30–S31, S38–S39]')
head=head.replace('[S13, S33]','[S13, S39]')
head=head.replace('Full validation/acceptance remains open; all four tracker deployment rows are In Progress with blank actual finish dates. [S26]','Full validation/acceptance remains open: three rows remain In Progress; the unnamed Sensor row planned 5 November is now Done with actual finish blank. Obtain site mapping and acceptance evidence. [S36]')
head=head.replace('| Foundations | Tracker records AD integration/users/groups','| Foundations | Tracker records AD integration/users/groups')
# Add explicit newly completed tuning foundations without altering original reported actuals.
head=head.replace('Supplier-reported completed activities, not signed bank UAT or full-scope acceptance. |','Supplier-reported completed activities, not signed bank UAT or full-scope acceptance. The updated tracker additionally marks analyst/administrator accounts and agreed whitelisting Done; actual dates TBC. [S36] |',1)
head=head.replace('[S26]','[S36]')
head=head.replace('[S24, S26–S27]','[S24, S27, S36]')
head=head.replace('| Four appliances | 2–5 November | All four validation rows In Progress; sensors/master integration reported 17 November. |','| Four appliances | 2–5 November | Three validation rows In Progress; unnamed Sensor row planned 5 November Done, actual date blank. Sensors/master integration reported 17 November. |')
head=head.replace('Preliminary tuning In Progress; accounts, whitelisting and post-baseline review Not Started.','Accounts and agreed whitelisting now supplier-reported Done, actual dates TBC. Preliminary tuning In Progress; post-baseline detection review Not Started.')
head=head.replace('[S3–S4, S26–S27]','[S3–S4, S27, S36]')
head=head.replace('[S26–S28]','[S27–S28, S36]')
head=head.replace('[S27, S30–S33]','[S27, S30–S31, S38–S39]')
head=head.replace('[S20, S26]','[S20, S36]')
head=head.replace('[S26–S27]','[S27, S36]')
head=head.replace('[S33–S34]','[S34, S39]')
head=head.replace('[S13, S32]','[S13, S38]')
head=head.replace('[S26–S27, S32]','[S27, S36, S38]')
head=head.replace('[S30–S34]','[S30–S31, S34, S38–S39]')
head=head.replace('[S13, S24, S26]','[S13, S24, S36]')
head=head.replace('[S15, S26]','[S15, S36]')
head=head.replace('[S20, S24, S26]','[S20, S24, S36]')
head=head.replace('[S22, S26]','[S22, S36]')
head=head.replace('[S24, S26, S32]','[S24, S36, S38]')
head=head.replace('[S32–S33]','[S38–S39]')
head=head.replace('**Proposed** UAT 13–17 December, conditional acceptance 17 December, stabilisation to 7 January. Test plan, owners/resources and evidence pending.','**Proposed** UAT 13–17 December, conditional acceptance 17 December, stabilisation to 7 January. Accounts/whitelisting now supplier-reported Done (actual dates TBC); tuning/post-baseline review, test plan, resources and acceptance evidence remain pending.')
# Updated checklist incorporates the presentation correction and the missing actual completion dates.
head=head.replace('1. Review the revised v0.2 deck and schedule-only rebaseline request [S38–S39]; secure an executable plan, named technical owners and acceptance criteria.','1. Review the revised v0.2 deck and schedule-only rebaseline request [S38–S39]. The deck follows the corrected Waterfront PSG presentation template [S35, S37], preserving its 25-slide sequence/titles and typography; do not revert to the January closure template. Secure an executable plan, named technical owners and acceptance criteria.')
head=head.replace('Obtain actual validation dates and the full tracker\'s Appliances, Setup and Checklists sheets;','Obtain missing actual dates for the newly Done sensor/accounts/whitelisting, the sensor site mapping, actual validation dates and the full tracker\'s Appliances, Setup and Checklists sheets;')
s=head+'## Decisions and dated changes'+history
# Preserve the earlier 55% history row; append a separate correction/checkpoint.
needle='| 1 December | Reviewed new emails, revised plan, rollback, current 55% tracker and governing start/cost/governance sources; prepared 2 December PSG pack and schedule-only request for 14 January. | Maintained-date checkpoint; forecasts/proposals remain separate from approval. Handoff v1.14; prior snapshots/sources preserved. [S26–S34] |'
assert needle in s
s=s.replace(needle,needle+'\n| 1 December, later user correction | Jordan supplied an updated tracker and corrected the PSG presentation reference to the Waterfront 14 July deck, asking for the same 25-slide titles/order and font sizes. Updated tracker reports 61% / 31 Done / 12 In Progress / 8 Not Started / 0 Blocked / 11 overdue. The unnamed Sensor row planned 5 November, accounts and whitelisting are newly Done, with actual dates blank; all targets unchanged. | Handoff v1.15; revised deck and rebaseline v0.2 being finalised, v0.1 and prior 55% source retained. No approval or acceptance inferred. [S35–S39] |')
s=s.replace('Older extended session history and October technical discussion remain in the v1.13 snapshot','The earlier 1 December 55%/v0.1 checkpoint remains in the v1.14 snapshot. Older extended session history and October technical discussion remain in the v1.13 snapshot')
s=s.replace('`NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26.pdf` — current 3-page supplier task/status export.','`NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26.pdf` — earlier 1 December 55% / 28-of-51 export, superseded for current status by S36; preserved.')
s=s.replace('— requested OIB presentation/form and prerequisite approvals.','— initial requested presentation now superseded by S37; Word rebaseline form and prerequisite approvals remain current.')
s=s.replace('16 slides rendered in local PowerPoint and visually reviewed; editable PPTX and matching PDF checked. Not a meeting/approval/circulation record.','16 slides rendered in local PowerPoint and visually reviewed; editable PPTX and matching PDF checked. Superseded for current use by v0.2 S38; preserved. Not a meeting/approval/circulation record.')
s=s.replace('Pending PSG/Sponsor/CMF approvals. |\n| S34','Superseded for current use by v0.2 S39; preserved. Pending PSG/Sponsor/CMF approvals. |\n| S34')
needle='| S34 | Jordan\'s 1 December 2026 request in this conversation — review current plan/new local emails; positive dated 2 December PSG update; new rebaseline for mid-January. Exact 14 January and intermediate gates are PM planning proposals selected for review. |'
assert needle in s
s=s.replace(needle,needle+'''
| S35 | Jordan's later 1 December 2026 correction in this conversation — updated tracker; use Waterfront PSG presentation with the exact 25-slide titles/order and template fonts/sizes. Applies to PSG presentations; accepted minutes preference unchanged. |
| S36 | `NDR and Brand Protection/Project Plan/LinkShadow NDR Project Tracker_1Dec26_v1.1.pdf` — current 3-page supplier export: 61%, 31/51 Done, 12 In Progress, 8 Not Started, 0 Blocked, 11 overdue. Verified visually because direct PDF text encoding is corrupted. |
| S37 | `Templates/Waterfront Project PSG Meeting_14_07_26.pptx` — corrected preferred PSG **presentation** reference; 25-slide sequence/titles and typography. Source's Waterfront facts are not NDR facts. |
| S38 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.2.pptx` and same-name PDF — revised 25-slide draft using S37 and S36, prepared for forthcoming 2 December PSG; rendering/visual and font/content checks being finalised. v0.1 preserved. |
| S39 | `NDR and Brand Protection/CMF Documents/Rebaseline/NDR_Brand_Protection_Rebaseline_Request_02Dec2026_DRAFT_v0.2.docx` and same-name PDF — updated current-tracker references/counts; schedule-only 14 January proposal and conditional 17 December operational acceptance unchanged. Rendering/visual checks being finalised. Pending PSG/Sponsor/CMF approvals; v0.1 preserved. |''')
s=s.replace('(`email_evidence.txt`, `plan_evidence.txt`, `baseline_evidence.txt`)','(`email_evidence.txt`, `plan_evidence.txt`, `baseline_evidence.txt`, `tracker_update_evidence.txt`)')
# Presentation-specific preference is separate from the accepted Word minutes preference.
needle='- The positive PSG tone requested 1 December must remain evidence-based, with dated progress and a credible gated path. Do not convert proposals into commitments or conceal the integration capability issue.'
assert needle in s
s=s.replace(needle,'''- Preferred PSG **presentation** reference, corrected 1 December: `Templates/Waterfront Project PSG Meeting_14_07_26.pptx` [S35, S37]. Preserve its 25-slide titles/order and template styling, adapting meeting/project content without carrying Waterfront facts into NDR. Calibri: section headings 72 pt, cover 80 pt, agenda heading/items 66/28 pt. Helvetica Neue: body 32/36 pt, tables 24/32 pt, issues table 18 pt. Keep editable native tables/text. This preference applies to presentations only; the accepted 22 September Word minutes reference above is unchanged.
- The 25 source slide slots are: 1 project cover; 2 Agenda; 3 Project Summary; 4–5 Visual Update; 6–8 Project Schedule; 9 Shipment Schedule; 10 Movement Readiness; 11–12 IT Migration; 13–16 Movement Plan; 17 Key Action Items; 18 Change Request Log; 19–20 Key Risks; 21 Key Issues; 22 Project Budget Summary; 23 Recommendation; 24 Recommendations and Approvals; 25 Thank you. Preserve titles/order as instructed; use NDR content and clear applicability in the inherited sections.
'''+needle)
start=s.index('**Latest checkpoint:**')
s=s[:start]+'''**Latest checkpoint:** v1.15 reconciles the later 1 December tracker correction and presentation-template instruction. Current supplier task progress is 61% (31/51), with three newly Done tasks and missing actual dates; three appliance rows and traffic/integration/response/acceptance gates remain open. Revised v0.2 deck uses the 25-slide Waterfront presentation reference; matching v0.2 schedule-only rebaseline request and PDFs are being finalised and reviewed, while v0.1 and prior sources remain preserved. Latest PSG remains 22 October; latest email 30 November; current tracker is the 1 December v1.1 export. Approved closure 12 November and Schedule Red remain unchanged; proposed operational acceptance 17 December and formal closure 14 January remain conditional. Next: finish v0.2 QA, then record PSG plan/rebaseline decisions and technical commitments and follow Sponsor/CMF route. Snapshot intended after review: `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_01Dec2026_v1.15.md`.
'''
out=Path(r'D:\VS\NDR Project\.codex-work\psg-02dec\PROJECT-HANDOFF-v1.15-next.md')
out.write_text(s,encoding='utf-8')
print('Saved',out,'words',len(s.split()))
