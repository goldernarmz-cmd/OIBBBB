from pathlib import Path
from copy import deepcopy
import re, json
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN

ROOT=Path(r'D:\VS\NDR Project')
WORK=ROOT/'.codex-work/psg-02dec'
SOURCE=ROOT/'NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.3.pptx'
DEST=SOURCE.parent/'NDR_Brand_Protection_PSG_Update_02Dec2026_v1.0.pptx'
prs=Presentation(SOURCE)
assert len(prs.slides)==16
NAVY='003C4C';SAND='DFCCBC';PALE='EAF2F5';WHITE='FFFFFF';MUTED='4D626C'
def rgb(v):return RGBColor.from_string(v)
def remove(sh):sh.element.getparent().remove(sh.element)
def runtext(tf,txt):
    # Keep the reference run's font, colour, size and paragraph properties.
    p=tf.paragraphs[0]
    ppr=deepcopy(p._p.pPr) if p._p.pPr is not None else None
    rp=deepcopy(p.runs[0]._r.rPr) if p.runs and p.runs[0]._r.rPr is not None else None
    tf.clear();p=tf.paragraphs[0]
    if ppr is not None:
        if p._p.pPr is not None:p._p.remove(p._p.pPr)
        p._p.insert(0,ppr)
    r=p.add_run();r.text=txt
    if rp is not None:r._r.insert(0,rp)
def text(s,x,y,w,h,value,size=24,bold=False,color=NAVY):
    sh=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));tf=sh.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=Pt(0)
    for i,line in enumerate(value.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=line;p.space_after=Pt(8)
        for r in p.runs:r.font.name='Helvetica Neue';r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=rgb(color)
    return sh

# Use the user's cleaned slide7 footer as the exact formatting/geometry reference.
reference=next(sh for sh in prs.slides[6].shapes if sh.has_text_frame and sh.text.startswith('OIB Internal'))
footer_element=deepcopy(reference.element)
footer_geometry=[reference.left,reference.top,reference.width,reference.height]
for i,s in enumerate(prs.slides,1):
    s.element.set('show','1')
    for sh in list(s.shapes):
        if sh.has_text_frame and sh.text.startswith('OIB Internal'):remove(sh)
    el=deepcopy(footer_element)
    c=el.find('.//{http://schemas.openxmlformats.org/presentationml/2006/main}cNvPr')
    if c is not None:c.set('id',str(s.shapes._next_shape_id));c.set('name','OIB footer')
    s.shapes._spTree.insert_element_before(el,'p:extLst')
    f=s.shapes[-1]
    runtext(f.text_frame,f'OIB Internal  |  PSG 2 December 2026  |  {i}')
    assert [f.left,f.top,f.width,f.height]==footer_geometry

# Agenda now describes the selected slides; no removed material is reinserted.
agenda=next(sh for sh in prs.slides[1].shapes if sh.has_text_frame and sh.text.startswith('Agenda'))
tf=agenda.text_frame
heading_style=deepcopy(tf.paragraphs[0]._p)
item_style=deepcopy(tf.paragraphs[1]._p)
items=['Project Summary','Visual Update','Product Demonstrations','Project Schedule','Critical / Action Items','NDR Operational Transition','Change Request Log','Key Risks','Project Budget Summary','Recommendations and Approvals']
tf.clear()
tf._txBody.remove(tf.paragraphs[0]._p)
tf._txBody.append(heading_style)
for val in items:
    el=deepcopy(item_style)
    tf._txBody.append(el)
    p=tf.paragraphs[-1]
    runs=list(p.runs)
    if runs:
        runs[0].text=val
        for r in runs[1:]:r.text=''
    else:p.text=val

# Preserve the one approval request and remove the isolated punctuation.
approval=next(sh.table for sh in prs.slides[14].shapes if sh.has_table)
runtext(approval.cell(1,0).text_frame,'Approval is sought to rebaseline the project closure date to 14 January 2027 (schedule only).')

# Latest supplied October workbook: exact OMR figures, with the approved baseline separate.
s=prs.slides[13]
for sh in list(s.shapes):
    if sh.has_table:remove(sh)
text(s,112,265,1695,90,'Approved CMF baseline: OMR 84,053.550 (16 June 2026)',32,True)
headers=['Workstream / OMR','Allocated','Committed','Recorded spend\n(invoices)','Remaining\nagainst PO','Workbook\nsavings']
rows=[
 ['Brand Protection','23,265.000','23,265.000','23,265.000','0.000','0.000'],
 ['LinkShadow NDR','59,625.300','59,625.300','47,700.450','11,924.850','0.000'],
 ['Total (OMR)','82,890.300','82,890.300','70,965.450','11,924.850','0.000'],
]
sh=s.shapes.add_table(4,6,Pt(112),Pt(385),Pt(1695),Pt(330));table=sh.table
for c,w in zip(table.columns,[420,250,250,270,280,225]):c.width=Pt(w)
table.rows[0].height=Pt(95)
for ri,row in enumerate([headers]+rows):
    for ci,v in enumerate(row):
        c=table.cell(ri,ci);c.text=v;c.margin_left=c.margin_right=Pt(12);c.margin_top=c.margin_bottom=Pt(9);c.vertical_anchor=MSO_ANCHOR.MIDDLE
        c.fill.solid();c.fill.fore_color.rgb=rgb(NAVY if ri==0 else (SAND if ri==3 else (WHITE if ri==1 else PALE)))
        for p in c.text_frame.paragraphs:
            p.space_after=Pt(0);p.alignment=PP_ALIGN.LEFT if ci==0 else PP_ALIGN.CENTER
            for r in p.runs:r.font.name='Helvetica Neue';r.font.size=Pt(24);r.font.bold=ri in [0,3];r.font.color.rgb=rgb(SAND if ri==0 else NAVY)
text(s,112,762,1695,65,'OMR 1,163.250 difference between approved baseline and workbook allocation requires reconciliation; it is not confirmed savings.',24,color=MUTED)
text(s,112,850,1695,74,'Source: NDR and Brand Protection Budget Summary_Oct26.xlsx. Accounting cut-off not stated; spend represents invoices recorded.',24,color=MUTED)

# Remove all presentation-label references to draft while retaining pending-approval meaning.
for s in prs.slides:
    frames=[]
    for sh in s.shapes:
        if sh.has_text_frame:frames.append(sh.text_frame)
        if sh.has_table:frames.extend(c.text_frame for row in sh.table.rows for c in row.cells)
    for tf in frames:
        for p in tf.paragraphs:
            for r in p.runs:
                r.text=re.sub(r'(?<=\d),\s+(?=\d{3}(?:\.|,|\b))',',',r.text)
                r.text=re.sub(r'\bdraft\s+v?\d+(?:\.\d+)*\b','for PSG review',r.text,flags=re.I)
                r.text=re.sub(r'\bdrafts\b','documents for review',r.text,flags=re.I)
                r.text=re.sub(r'\bdraft\b','for review',r.text,flags=re.I)
    if s.has_notes_slide:
        nt=s.notes_slide.notes_text_frame.text
        nt=re.sub(r'\bDRAFT\s*v?\d+(?:\.\d+)*\b','for review',nt,flags=re.I)
        nt=nt.replace('DRAFT_','').replace('_DRAFT','')
        nt=re.sub(r'\bdrafts\b','documents for review',nt,flags=re.I)
        nt=re.sub(r'\bdraft\b','for review',nt,flags=re.I)
        s.notes_slide.notes_text_frame.text=nt

notes={
1:'OIB Internal. Current presentation follows Jordan Arthur\'s edited 16-slide selection supplied on 1 December 2026. Prior reference fonts and user-modified footer styling are preserved. Earlier versions and the user source are retained. This is version 1.0 of the meeting presentation; governance decisions remain as stated in the approval request.',
2:'OIB Internal. Agenda reconciled to the user-selected 16-slide presentation. Removed or repetitive categories have not been restored. Product Demonstrations is included as the new user-added holding slide.',
6:'OIB Internal. Product Demonstrations holding slide retained from the user revision. No demonstration result, test outcome, attendee or completion is recorded by this slide.',
7:'OIB Internal. Latest user-edited v0.3 presentation reports M3 appliance deployment, M4 traffic/discovery and AD/SMTP/SIEM milestones Done. Preserve these PM-reported updates. Exact actual completion dates and formal technical acceptance were not supplied. Supplier tracker v1.1 still records three deployment and three traffic tasks In Progress and SIEM rows N/A; reconcile task-level evidence without reversing the latest PM milestone report. Retained current task metric is 61% (31/51). Vendor target remains 10 December; proposed bank closure 14 January is pending the required approvals.',
8:'OIB Internal. User-selected plan-to-closure chain retained. Dates after vendor delivery are proposed bank gates: UAT 13–17 December, conditional acceptance 17 December, stabilisation 20 December–7 January, closure pack 10–12 January and formal closure 14 January. No approval is inferred from presentation-label cleanup.',
9:'OIB Internal. Latest user capability checkpoint is 3 December, owner route LinkShadow/Ahmed. Other retained proposed dates are the 2 December PSG/initial review and the 6 December risk-resolution checkpoint. Confirm the detailed deliverable/owner dates at PSG; none is recorded as a newly accepted commitment. Site assurance and operational tests remain alongside PM-reported milestone completion.',
10:'OIB Internal. User-selected operational action table retained. The 2 December integration item is an initial review checkpoint; the dependency slide records 3 December capability-matrix review and the risk slide records 6 December mitigation follow-up. Confirm precise dates and owners through the detailed tracker. Formal training date remains TBC.',
12:'OIB Internal. Baseline history retained: CMF approved cost and schedule on 16 June 2026; approved closure remains 12 November. The 22 October PSG rejected the previous request in its current form. The current schedule-only request seeks 14 January 2027 and remains pending approval. Presentation version 1.0 is a document version, not a governance approval. Technical change references remain TBC.',
13:'OIB Internal. Latest user-edited risk mitigation checkpoint is 6 December. Risk ratings are PM assessments for PSG review. Vendor response-plugin capability had no committed release in the 24 November email; a status label or proposed date does not establish a feature release or accepted exception.',
14:'OIB Internal. Source: NDR and Brand Protection/Budget/NDR and Brand Protection Budget Summary_Oct26.xlsx, worksheet Project Budget Sheet. It is the later transaction position: Brand Protection recorded spend 23,265.000; NDR 47,700.450; total 70,965.450. Allocation/commitment total 82,890.300; remaining against PO 11,924.850; workbook savings 0.000. No accounting cut-off or bank-payment dates are provided. The June-approved baseline stays 84,053.550; the 1,163.250 difference requires reconciliation, not a certified saving or new budget approval. Both original workbooks are preserved. No Capex/Opex split is supplied by the workbook.',
15:'OIB Internal. User narrowed the requested decision to the schedule-only rebaseline of project closure to 14 January 2027. This is approval sought, not approval obtained. The updated plan must be confirmed and the applicable PSG, Sponsor and CMF route completed. No cost or scope rebaseline is requested.',
16:'OIB Internal. User-edited 16-slide presentation reviewed and cleaned for the 2 December 2026 PSG meeting. Footers follow the user-modified reference, with sequential pages. Original user version and earlier files are preserved. No external research, upload or email sending.'
}
for i,nt in notes.items():prs.slides[i-1].notes_slide.notes_text_frame.text=nt
for sh in prs.slides[11].shapes:
    if sh.has_table:
        t=sh.table
        # Presentation version is separate from approval status.
        for row in t.rows:
            if row.cells[0].text=='Current schedule request':runtext(row.cells[len(row.cells)-1].text_frame,'For PSG approval')

prs.core_properties.title='NDR & Brand Protection — PSG Meeting, 2 December 2026'
prs.core_properties.subject='OIB Internal — project update and schedule rebaseline request'
prs.core_properties.keywords='OIB Internal; PSG; 2 December 2026; version 1.0'
prs.core_properties.author='Jordan Arthur'
prs.core_properties.version='1.0'
prs.save(DEST)
print(DEST)
