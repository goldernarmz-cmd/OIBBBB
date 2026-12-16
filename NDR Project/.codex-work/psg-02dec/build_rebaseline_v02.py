from pathlib import Path
from copy import deepcopy
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r'D:\VS\NDR Project')
OUT = ROOT/'NDR and Brand Protection/CMF Documents/Rebaseline/NDR_Brand_Protection_Rebaseline_Request_02Dec2026_DRAFT_v0.2.docx'
TEMPLATE = ROOT/'Templates/Project_Rebaseline_Request_Form_2025.docx'
d = Document(TEMPLATE)
pars = list(d.paragraphs)

def setp(p, text, size=None, bold=None):
    # Retain original paragraph and leading run styling from the OIB form.
    runs=p.runs
    if runs:
        runs[0].text=text
        for r in runs[1:]: r.text=''
        r=runs[0]
    else: r=p.add_run(text)
    if size: r.font.size=Pt(size)
    if bold is not None:r.bold=bold
    return p

def cell(c,text,size=10):
    p=c.paragraphs[0]
    for extra in list(c.paragraphs[1:]): extra._p.getparent().remove(extra._p)
    setp(p,text,size)
    p.paragraph_format.space_after=Pt(4)
    p.paragraph_format.space_before=Pt(2)
    return c

def mark_heading(p):
    p.paragraph_format.keep_with_next=True
    p.paragraph_format.space_before=Pt(10)
    p.paragraph_format.space_after=Pt(5)

setp(pars[13], 'NDR & Brand Protection', 26)
setp(pars[23], 'Jordan Arthur', 12)
setp(pars[24], 'IT Security', 12)
setp(pars[15], 'OIB Internal | DRAFT v0.2\nPrepared 1 December 2026 for PSG review on 2 December 2026', 10)
setp(pars[16], 'SCHEDULE REBASELINE PROPOSAL\nProposed project closure: 14 January 2027\nPending PSG, Project Sponsor and CMF approval', 11, True)
pars[15].alignment=1;pars[16].alignment=1
pars[12].paragraph_format.space_before=Pt(150)
pars[23].paragraph_format.space_before=Pt(100)
pars[27].paragraph_format.page_break_before=True
setp(pars[36], 'Draft status: this document supports the 2 December PSG discussion. Approval has not been obtained. The updated detailed plan must first be confirmed; the request then requires formal PSG approval, Sponsor approval of this completed form and CMF approval before the baseline changes. The current approved closure remains 12 November 2026.',10,True)
setp(pars[41], 'The requestor is to fill in this section when requesting a scope re-baseline request. If a scope re-baseline is not being requested in this instance, please mark ‘Not Applicable’ in the first row.')

t=d.tables[0]
summary=d.tables[4]
t.cell(0,0).paragraphs[0].paragraph_format.page_break_before=True
facts={
1:'NDR & Brand Protection',
2:'Jordan Arthur',
3:'Mohammad Amir',
4:'7 July 2026 — evidenced PSG kick-off. Historical initiation is recorded as December 2025; initial request: 25 November 2025. An exact original approved commencement day is not established in the reviewed record and remains TBC.',
5:'Pending — proposed for PSG review on 2 December 2026. No approval date or decision is recorded in this draft.',
8:'Network detection and response, real-time traffic monitoring and analytics, threat hunting and response automation, LogRhythm SIEM integration, user training and knowledge transfer, and continuous threat intelligence; external attack surface management and Brand Protection monitoring. Delivery routes: LinkShadow / Khimji Ramdas and SOCRadar / DreamLab. No scope reduction is requested.',
9:'Approved Capex (OMR): 1,702.050',
10:'Approved Opex (OMR): 82,351.500. The June approval presents total Opex; no separate one-time / recurring split is established.',
11:'Approved Year 1 RTB Opex: N/A — June budget presented as Opex. Approved total: OMR 84,053.550.',
12:'Approved Closure Date: 12 November 2026 (CMF approval, 16 June 2026). Original closure: 16 June 2026. Proposed closure: 14 January 2027, an extension of 63 calendar days / nine weeks against the current approved date.',
13:'N/A — no later approved scope change evidenced.',
14:'16 June 2026',
15:'16 June 2026',
}
for ri,tx in facts.items():cell(t.cell(ri,1),tx)
for ci,tx in enumerate(['N','N','Y'],1):cell(t.cell(7,ci),tx,11)

scope=[
'Not Applicable — no scope rebaseline is requested. This submission requests a schedule extension only.',
'The existing scope remains required. No reduction in functional capability, integration or acceptance criteria is authorised through this request.',
'No additional scope-driven delivery effort is requested. Remaining implementation, integration, response validation, testing, training and handover effort belongs to the existing delivery scope.',
'No scope baseline amendment is proposed. The schedule extension allows outstanding scope and acceptance work to be completed and evidenced.',
'No scope-driven budget change is requested. Any proposed new functionality, substitution or deferral must be assessed and approved separately.'
]
for ri,tx in enumerate(scope,1):cell(d.tables[1].cell(ri,1),tx)
setp(pars[43], 'Sangfor EDR and FortiMail response plugins were reported unavailable on 24 November, with no committed release date. Syslog collection does not provide quarantine or email-blocking response. This draft does not accept syslog-only substitution, waive response functionality, approve deferred scope or guarantee delivery by January.',10)

cost=[
'Not Applicable — no cost rebaseline or additional budget is requested. The approved budget remains OMR 84,053.550.',
'No new cost overrun is evidenced in the reviewed plan and correspondence. Extension-related commercial or internal resource impacts require confirmation; absence of a new quotation is not proof of zero exposure.',
'The proposal is to deliver within the current approved budget. Any additional commercial demand must be assessed and escalated before commitment; this form does not approve additional spend.',
'Not Applicable to this schedule-only request. Confirm in writing that vendor support through the proposed acceptance and closure period is covered by the existing commercial arrangements; escalate any cost impact separately.',
'No cost-driven schedule change is requested. The schedule revision is driven by outstanding technical delivery, acceptance and controlled transition requirements.',
'No cost-driven scope amendment is requested. The approved functional scope and required acceptance evidence remain the basis for delivery.'
]
for ri,tx in enumerate(cost,1):cell(d.tables[2].cell(ri,1),tx)
setp(pars[53], 'Budget commitments, invoices paid and remaining balance have not been established by this review. The approved total must not be presented as spend or as an available uncommitted balance. No additional budget authority is created by this request.',10)

schedule=[
'The approved 12 November 2026 project closure has been missed. The 1 December supplier tracker reports 61% complete (31 of 51 in-scope tasks); 12 are In Progress, eight Not Started, none Blocked and 11 overdue. This is supplier task progress, not accepted project completion.\n\nPrerequisites planned for 27–28 October: documents returned 28 October; firewall changes, connectivity, access and inventory are marked Done on 19 November — 22 calendar days after the planned end. Of four appliance deployment/validation rows planned 2–5 November, three remain In Progress. One unnamed sensor, planned for 5 November, is now marked Done with its actual completion date blank; its site is unconfirmed. All sensors were reported integrated with the master on 17 November, with no BCP SPAN traffic observed at that point.\n\nAnalyst / administrator accounts and anomaly whitelisting are now marked Done, also without actual dates. Traffic validation planned 9–12 November and security integrations planned 19 November remain partly outstanding. Final actual durations are TBC because those activities are unfinished. Response testing is planned through 9 December; vendor tuning is 6–8 December and handover is 9–10 December. Supplier target completion is now 10 December. The proposed project closure is 14 January 2027, 63 calendar days after the current approved date.',
'Delivery has required continued coordination of Network prerequisites, access, multi-site connectivity and SPAN traffic validation. The revised tracker records prerequisite completion later than planned and appliance validation still open. November correspondence records BCP traffic and intermittent DR connectivity issues; sustained resolution requires evidence.\n\nIntegration capability is also unresolved: on 24 November LinkShadow reported Sangfor EDR and FortiMail response plugins unavailable, with a feature request but no delivery date. On 30 November the PM requested a clear distinction between currently supported response and future development, and a refreshed owner/date plan. SIEM rows marked N/A in the tracker require reconciliation with the approved LogRhythm scope. These are outstanding acceptance dependencies, not approved scope changes.',
'Proposed controls, subject to PSG agreement: (1) confirm the detailed integrated plan and acceptance criteria on 2 December, including Network / IT Security / vendor owners rather than treating generic tracker assignments as accepted; (2) obtain a written capability and delivery position for every in-scope integration, including Sangfor EDR, FortiMail, FortiGate, Azure / Entra, ManageEngine and LogRhythm; (3) evidence per-site SPAN, licensed throughput, service reachability and stability before closing deployment; (4) maintain the Sponsor-directed daily owner/date tracker, with prompt escalation of missed dates and any scope/cost impact; (5) use witnessed UAT, a defect register and agreed exit criteria before operational acceptance; and (6) retain the proposed December–January stabilisation and closure gates below.\n\nThe 14 January proposal depends on timely integration resolution, technical resource availability, approved changes and satisfactory acceptance. If a critical capability cannot be delivered in time, escalate a revised forecast and a separate scope or schedule decision; do not declare completion against an unapproved exception.',
'No additional budget is requested. The approved Capex / Opex total remains OMR 84,053.550. The PM must obtain confirmation that the vendor support and remaining work through the proposed closure are covered by existing arrangements. Additional charges, if any, require separate impact assessment and approval before commitment.',
'No scope reduction is requested. The extension is intended to complete and validate the approved scope. Sangfor EDR / FortiMail response capability and the tracker’s N/A SIEM entries require explicit reconciliation. Any proposed substitution or post-closure delivery must follow the applicable scope/change approval process and be recorded; this schedule request does not authorise it.'
]
for ri,tx in enumerate(schedule,1):cell(d.tables[3].cell(ri,1),tx)
setp(pars[59], 'The revised vendor plan and 1 December tracker target 10 December 2026 for handover / closure. A separate rollback plan is available; approval and change-authority details must be confirmed. The dates after 10 December below are PM-proposed project governance allowances, not vendor commitments or approved baseline dates. Brand Protection is confirmed live from the 22 October PSG record; its exact actual go-live day, administration overview, Compliance validation and related IBRR gap closure remain unconfirmed.',10)

# Insert an editable recovery-gates table into the Schedule Additional Notes area.
gate_rows=[
('Vendor remaining delivery', 'By 10 Dec 2026', 'Supplier target; response testing through 9 Dec, tuning 6–8 Dec, handover 9–10 Dec. Prior deployment / traffic and integration tasks remain open. LinkShadow / KR with OIB workstream owners; confirmation required.'),
('Functional UAT and operational acceptance', '13–17 Dec 2026', 'PM proposal. IT Security / Ahmed Al Ghamari with vendor and Network support; named test owners and dates to be agreed. Conditional on complete in-scope capability and satisfactory evidence.'),
('Defect closure and stabilisation', '20 Dec 2026–7 Jan 2027', 'PM proposal. Resolve noncritical accepted defects and prove stable operation. Critical scope, site-readiness or integration failures prevent operational acceptance. Individual commitments and resource cover TBC.'),
('Closure pack and governance review', '10–12 Jan 2027', 'PM proposal. Jordan Arthur coordinates acceptance, handover, training evidence, residual risks, financial reconciliation, Brand Protection evidence and Sponsor / PSG closure material.'),
('Proposed formal project closure', '14 Jan 2027', 'PM proposal, subject to satisfactory gates and required PSG / CMF approvals. Formal meeting / decision dates are TBC; this is not an approval already obtained.'),
]
gt=d.add_table(rows=1, cols=3)
gt.style=d.tables[3].style
gt.autofit=False
for i,tx in enumerate(['Milestone / gate','Date / window','Status, owner route and exit condition']): cell(gt.rows[0].cells[i],tx,10)
for row in gate_rows:
    rc=gt.add_row().cells
    for i,tx in enumerate(row):cell(rc[i],tx,9.5)
gate_widths=[1.7,1.1,3.7]
for col,w in zip(gt.columns,gate_widths):col.width=Inches(w)
for row in gt.rows:
    for c,w in zip(row.cells,gate_widths):c.width=Inches(w)
for c in gt.rows[0].cells:
    shd=OxmlElement('w:shd');shd.set(qn('w:fill'),'95B3D7');c._tc.get_or_add_tcPr().append(shd)
gt.cell(0,0).paragraphs[0].paragraph_format.page_break_before=True
pars[59]._p.addnext(gt._tbl)

cell(summary.cell(1,1),'No scope rebaseline requested. Retain the approved NDR & Brand Protection scope, including agreed integrations and response functionality. No syslog-only substitution, scope waiver or deferral is approved by this schedule request.')
cell(summary.cell(2,1),'Proposed NDR operational acceptance / go-live: 17 December 2026, conditional on successful IT Security UAT, complete in-scope integration capability and site readiness. This is a PM proposal, not a confirmed cutover or vendor guarantee. Only noncritical accepted defects may pass into stabilisation.\nBrand Protection: confirmed live; exact actual day TBC.\nProposed Closure Date: 14 January 2027, subject to required approvals and completion of the recovery gates.\nCurrent approved closure: 12 November 2026; extension requested: 63 calendar days (nine weeks). Original closure: 16 June 2026. Evidenced PSG kick-off: 7 July 2026; original exact commencement day TBC.')
cell(summary.cell(3,1),'Proposed Capex: OMR 1,702.050 (unchanged).\nProposed Opex: OMR 82,351.500 (unchanged; approved total Opex, separate one-time / recurring split not established).\nProposed Year 1 RTB Opex: N/A — approved budget presented as Opex.\nProposed Total: OMR 84,053.550.\nAdditional budget requested: Nil. Extension-related commercial coverage to be confirmed before submission.')

setp(pars[75], 'Draft acknowledgement: the statements below are the template’s submission commitments. They take effect only when the completed form is formally submitted after the required PSG and Project Sponsor approvals. This draft does not affirm that those approvals, final impact confirmations or CMF approval have already occurred.',10,True)

# Preserve all form headings and prompts, but replace unused instructional Notes text.
for i in [40,50,56,63,74]:mark_heading(pars[i])
for i in [42,52,58]:mark_heading(pars[i])
for i in [40,50,56,63,74]:pars[i].paragraph_format.page_break_before=True
for i in [39,44,45,46,47,48,49,54,55,60,61,62,65,66,67,68,69,70,71,72,73]:
    p=pars[i]
    if not p.text:
        p.paragraph_format.space_after=Pt(0);p.paragraph_format.space_before=Pt(0)
        for r in p.runs:r.font.size=Pt(1)
        p.paragraph_format.line_spacing=Pt(1)

# Native table headings and OIB table geometry remain from the supplied template.
for table in d.tables:
    for ri,row in enumerate(table.rows):
        row.height=None
        trPr=row._tr.get_or_add_trPr()
        if trPr.find(qn('w:cantSplit')) is None:trPr.append(OxmlElement('w:cantSplit'))
        for c in row.cells:
            c.vertical_alignment=0
            for p in c.paragraphs:
                p.paragraph_format.keep_with_next=False
                p.paragraph_format.widow_control=True
                if ri==0:
                    for r in p.runs:r.bold=True
        if ri==0:
            trPr=row._tr.get_or_add_trPr()
            if trPr.find(qn('w:tblHeader')) is None:trPr.append(OxmlElement('w:tblHeader'))

# OIB Internal and draft status on every page; preserve original header artwork.
for section in d.sections:
    fp=section.footer.paragraphs[0]
    setp(fp,'OIB Internal | NDR & Brand Protection | DRAFT v0.2 | 1 Dec 2026    Page ',8)
    fld=OxmlElement('w:fldSimple');fld.set(qn('w:instr'),'PAGE');fp._p.append(fld)
    fp.paragraph_format.space_before=Pt(2)

# Supporting references remain in the document for audit and review.
ref=d.add_paragraph()
ref.paragraph_format.page_break_before=True
setp(ref,'Supporting evidence and approval status',14,True)
refs=[
'1. CMF_ReBaseline_Feedback_Sheet_NDR.pdf, p1 — CMF schedule / cost approval and circulation on 16 June 2026; paired approved June rebaseline request, pp2–3 and p6 — historical initiation, original closure, approved revised closure and budget.',
'2. NDR Project_Initiation_Request_Form_CMF.pdf, pp2–3 — request dated 25 November 2025, QCR dates and original 16 June 2026 closure. QCR review is not used as the exact CMF initiation/start day.',
'3. MOM - NDR & Brand Protection Project_7July26.docx — evidenced formal PSG initiation / kick-off and noted milestones. MOM - NDR & Brand Protection Project_22Oct26_DRAFT_v0.3.docx — Schedule Red, Brand Protection live, previous rebaseline rejected pending a confirmed detailed plan.',
'4. LinkShadow NDR Project Tracker_1Dec26_v1.1.pdf, pp1–3 — supplier-reported 61%, 31/51 tasks Done, 12 In Progress, eight Not Started, zero Blocked and 11 overdue; vendor target 10 December; actual prerequisite dates and remaining deployment, traffic, integration, tuning and handover tasks. The tracker’s Project Start 7 October 2026 is its workstream planning date, not the original project start.',
'5. RE_ OIB – LinkShadow NDR Implementation.msg — 30 November 2026 PM message with quoted 11–24 November progress / capability correspondence. 17 November: all sensors integrated with master, BCP SPAN exception. 24 November: Sangfor EDR / FortiMail plugins unavailable with no committed release. 30 November: PM asks for meaningful response integration and refreshed detailed plan.',
'6. Project_Mgmt_Induction_2025_V2.0.pdf, pp6–7,10 — baseline definitions; PSG review and approval before CMF submission; CMF approves / rejects rebaseline return to Green. Supplied Project_Rebaseline_Request_Form_2025.docx — governing form and submission prerequisites.',
'7. LinkShadow OIB - Project Plan_V1OIB.pdf, pp5,10–11,17 — revised vendor delivery windows and 10 December target; the approval block is uncompleted. Its cover retains 20 October 2026 / v1.0; review on 1 December does not establish a new issue date or formal approval.',
'8. LinkShadow_OIB_Rollback_Plan.pdf, cover dated 27 October 2026 / v1.0, pp4–7 — rollback criteria, prerequisites, isolation / recovery, validation and responsibilities. Approval block is uncompleted; document availability is not proof of an approved change window, tested rollback or implemented configuration.',
'Approval record: PSG plan confirmation — pending; formal PSG rebaseline decision — pending; Project Sponsor approval of completed form — pending; CMF approval / revised baseline effective date — pending. Approval dates, references and signatures are intentionally uncompleted in this pre-meeting draft.',
'Proposed dates after the supplier’s 10 December target are PM planning allowances prepared on 1 December 2026 for review on 2 December. Their feasibility depends on unresolved integration capability, resources, change windows and acceptance evidence. They do not amend the approved baseline or authorise incomplete scope.'
]
for tx in refs:
    p=d.add_paragraph();setp(p,tx,10);p.paragraph_format.space_after=Pt(7)
setp(pars[86],'')
p=d.add_paragraph();setp(p,'— End of Document —',10);p.alignment=1

OUT.parent.mkdir(parents=True,exist_ok=True)
for p in pars:
    if not p.text.strip() and not p._p.xpath('.//w:drawing') and not p._p.xpath('./w:pPr/w:sectPr'):
        parent=p._p.getparent()
        if parent is not None:parent.remove(p._p)
d.save(OUT)
print(OUT)
