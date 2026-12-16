from pathlib import Path
from copy import deepcopy
from datetime import date
import re
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT=Path(r'D:\VS\NDR Project')
OUT=ROOT/'NDR and Brand Protection/MoM/PSG'
OUT.mkdir(exist_ok=True)
DEST=OUT/'NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.1.pptx'
prs=Presentation(ROOT/'Templates/Project_Steering_Group_Slides_Template_Jan2025.pptx')
NAVY='003C4C'; ORANGE='C85100'; TEAL='08ABC2'; GREY='EAF0F2'; INK='183D49'; WHITE='FFFFFF'; MUTED='526974'; RED='A72432'; AMBER='AD6C00'; GREEN='22714C'

def colour(v):return RGBColor.from_string(v)
def text(s,x,y,w,h,value,size=32,bold=False,color=INK,align=PP_ALIGN.LEFT):
    sh=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h))
    tf=sh.text_frame; tf.word_wrap=True
    tf.margin_left=tf.margin_right=Pt(0);tf.margin_top=tf.margin_bottom=Pt(0)
    for i,line in enumerate(value.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text=line;p.alignment=align
        p.space_after=Pt(9)
        for r in p.runs:r.font.name='Calibri';r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=colour(color)
    return sh
def box(s,x,y,w,h,fill,line=None):
    sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h));sh.fill.solid();sh.fill.fore_color.rgb=colour(fill)
    sh.line.fill.background() if line is None else None
    if line:sh.line.color.rgb=colour(line)
    return sh
def remove(sh):sh._element.getparent().remove(sh._element)
def prep(s,title,headline,sub=''):
    for sh in list(s.shapes):
        if sh.shape_type==13 and sh.width<Pt(500):continue
        remove(sh)
    text(s,590,95,1215,100,headline,50,True,NAVY)
    if sub:text(s,112,216,1690,66,sub,27,False,MUTED)
    text(s,900,967,990,85,title,48,True,ORANGE,PP_ALIGN.RIGHT)
    text(s,112,1014,700,38,'OIB Internal  |  PSG 2 December 2026  |  DRAFT v0.1',20,False,MUTED)
def note(s,content):text(s,112,868,1695,74,content,22,False,MUTED)
def notes(s,content):
    s.notes_slide.notes_text_frame.text='OIB Internal\n'+content
def table(s,headers,rows,widths,y=295,h=530,size=28):
    sh=s.shapes.add_table(len(rows)+1,len(headers),Pt(112),Pt(y),Pt(sum(widths)),Pt(h));t=sh.table
    for c,w in zip(t.columns,widths):c.width=Pt(w)
    t.rows[0].height=Pt(66)
    for ri,row in enumerate([headers]+rows):
        for ci,val in enumerate(row):
            c=t.cell(ri,ci);c.text=str(val);c.margin_left=c.margin_right=Pt(15);c.margin_top=c.margin_bottom=Pt(9);c.vertical_anchor=MSO_ANCHOR.MIDDLE
            c.fill.solid();c.fill.fore_color.rgb=colour(NAVY if ri==0 else (GREY if ri%2 else WHITE))
            for p in c.text_frame.paragraphs:
                p.space_after=Pt(0)
                for r in p.runs:r.font.name='Calibri';r.font.size=Pt(size if ri else size-1);r.font.bold=ri==0;r.font.color.rgb=colour(WHITE if ri==0 else INK)
    return t
def clone(src):
    dst=prs.slides.add_slide(src.slide_layout)
    for sh in list(dst.shapes):remove(sh)
    rmap={}
    for rel in src.part.rels.values():
        if rel.reltype.endswith(('/slideLayout','/notesSlide')):continue
        rmap[rel.rId]=dst.part.relate_to(rel.target_ref if rel.is_external else rel.target_part,rel.reltype,rel.is_external)
    for sh in src.shapes:
        el=deepcopy(sh.element)
        for node in el.iter():
            for attr,v in list(node.attrib.items()):
                if attr.startswith('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}') and v in rmap:node.set(attr,rmap[v])
        dst.shapes._spTree.insert_element_before(el,'p:extLst')
    dst.background.fill.background()
    return dst

original=list(prs.slides)
progress=clone(original[3]);sites=clone(original[3]);closure=clone(original[3])
ordered=[original[0],original[1],original[2],progress,original[3],sites,closure,*original[4:]]
ids={s.slide_id:deepcopy(next(x for x in prs.slides._sldIdLst if x.id==s.slide_id)) for s in prs.slides}
ordered_ids=[ids[s.slide_id] for s in ordered]
for x in list(prs.slides._sldIdLst):prs.slides._sldIdLst.remove(x)
for el in ordered_ids:prs.slides._sldIdLst.append(el)

# Cover: retain the template's original OIB identity and artwork.
s=ordered[0]
for sh in list(s.shapes):
    if sh.has_text_frame and sh.text.startswith('General Instructions:'):remove(sh)
for sh in s.shapes:
    if sh.has_text_frame:
        if 'XXX Project' in sh.text:
            sh.text='NDR & Brand Protection\nProject Steering Group';sh.left=Pt(130);sh.top=Pt(625);sh.width=Pt(1030);sh.height=Pt(195)
            for p in sh.text_frame.paragraphs:
                p.alignment=PP_ALIGN.LEFT
                for r in p.runs:r.font.name='Calibri';r.font.size=Pt(64);r.font.color.rgb=colour(NAVY)
        elif 'Project Manager Name' in sh.text:
            sh.text='Jordan Arthur  |  2 December 2026\nStatus at 1 December 2026'
            sh.width=Pt(1050)
            for p in sh.text_frame.paragraphs:
                p.alignment=PP_ALIGN.LEFT
                for r in p.runs:r.font.name='Calibri';r.font.size=Pt(35);r.font.color.rgb=colour(NAVY)
text(s,130,460,1050,115,'Delivery foundations established\nA clear path through validation to closure',43,True,ORANGE)
text(s,130,1005,900,40,'OIB Internal  |  DRAFT v0.1  |  For PSG review',23,False,MUTED)
notes(s,'Prepared 1 December 2026 for the PSG meeting on 2 December. This is a progress and recovery update using the supplied January 2025 OIB PSG template, adapted from its closure labels. No project closure approval is being represented. Sources: 1 December tracker; revised vendor plan; implementation emails through 30 November; 22 October PSG record and June CMF approval.')

s=ordered[1]
for sh in list(s.shapes):
    if sh.has_text_frame:remove(sh)
text(s,1070,205,800,100,'Agenda',66,True,NAVY)
text(s,1070,335,790,600,'01  Project position and progress\n02  Milestones and site validation\n03  Route to January closure\n04  Actions, scope and integrations\n05  Changes, risks and issues\n06  Budget and PSG decisions',42,False,NAVY)
text(s,110,1005,950,40,'OIB Internal  |  DRAFT v0.1  |  Status at 1 December 2026',22,False,MUTED)
notes(s,'Meeting objective: acknowledge tangible progress, confirm an executable plan and owners, resolve remaining functional gaps, and consider the schedule rebaseline. A positive delivery outlook remains conditional on testing and formal approval.')

s=ordered[2];prep(s,'Project Summary','Delivery has moved into validation','Two workstreams: Brand Protection is live; NDR is progressing through integration, traffic validation and tuning.')
table(s,['Project / leadership','Current position','Governance / dates'],[
 ['NDR & Brand Protection\nSponsor: Mohammad Amir\nPM: Jordan Arthur','Brand Protection confirmed live\nNDR: 55% supplier task completion','Original initiation: Dec 2025*\nBank PSG kick-off: 7 Jul 2026'],
 ['Technical Lead: Ahmed Al Ghamari\nNetwork: Adil Al Sinawi','NDR: LinkShadow / Khimji Ramdas\nBrand Protection: SOCRadar / DreamLab','Approved closure: 12 Nov 2026\nVendor target: 10 Dec 2026'],
 ['Cost: Green (last confirmed)\nScope: Green (last confirmed)','Schedule: Red (22 Oct decision)\nResponse capability requires resolution','Proposed closure: 14 Jan 2027\nSubject to PSG / CMF approval'],
], [550,600,545],h=520,size=29)
note(s,'*Exact initial start day is not established in the reviewed records. Vendor implementation start is 7 October 2026; it is a separate date.')
notes(s,'Sources: June approved rebaseline and original initiation records for bank chronology; 7 July PSG kick-off; 22 October PSG for Brand Protection live and Schedule Red; revised vendor plan pp5,16–17; 30 November email and 1 December tracker. Scope/Cost Green are the last confirmed historical ratings, not new PSG decisions. Highlight integration capability risk for PSG challenge. Formal closure baseline remains 12 November pending a new approval.')

s=progress;prep(s,'Delivery Progress','The delivery foundations are in place','Supplier-reported task progress at 1 December: a clear improvement in delivery maturity, with acceptance still ahead.')
for x,val,label,col in [(112,'55%','Tasks complete',TEAL),(550,'28 / 51','Done / in scope',GREEN),(988,'13','In progress',ORANGE),(1426,'12','Overdue tasks',RED)]:
    box(s,x,300,395,170,GREY);text(s,x+20,315,355,85,val,67,True,col);text(s,x+20,409,355,50,label,28,False,NAVY)
table(s,['Delivered / reported progress','Remaining focus'],[
 ['Prerequisites recorded complete by 19 Nov','Validate all four appliances and end-to-end traffic'],
 ['All sensors integrated with master: 17 Nov email','Resolve BCP SPAN visibility; prove sustained stability'],
 ['AD / Azure: 12 Nov; SMTP: 3 Nov; dashboards by 22 Nov','Complete response integrations, tuning, UAT and handover'],
], [847,848],y=510,h=322,size=29)
note(s,'55% = 28 of 51 tasks; 13 in progress and 10 not started. Two SIEM rows are N/A. Zero “blocked” in the tracker does not resolve the open issues.')
notes(s,'Source: LinkShadow NDR Project Tracker_1Dec26.pdf pp1–3: 28 Done,13 In Progress,10 Not Started,51 in scope,12 overdue. Percentage is task count, not weighted project completion or accepted scope delivery. All sensor integration is vendor report 17 November, explicitly with no BCP SPAN then. Tracker still marks four deployment/validation rows In Progress with no actual finish. No signed UAT or handover found. Azure, AD and dashboards are supplier tracker/email progress, not final technical acceptance.')

s=original[3];prep(s,'Milestone Schedule','Vendor plan: dated route to 10 December','Dates below follow the 1 December tracker phase windows. A target date is not an actual completion or approval.')
table(s,['Milestone / phase exit','Plan window / target','Evidence / position at 1 Dec'],[
 ['M1  Workshop and planning','7 Oct; tracker shared 14 Oct','Phase 1 marked Done'],
 ['M2  Prerequisites and access','27–28 Oct','Marked Done; latest actual 19 Nov'],
 ['M3  Four appliances validated','2–5 Nov','In Progress; sensors linked 17 Nov'],
 ['M4  Traffic and discovery accepted','9–12 Nov','SPAN / throughput / DHCP-DNS validation In Progress'],
 ['M5  Integrations live and validated','19 Nov–9 Dec response tests','Azure Done; other integrations In Progress'],
 ['Tuning and post-baseline review','6–8 Dec','Tuning In Progress; other tasks Not Started'],
 ['M6  Documentation, KT and handover','9–10 Dec','Not Started; supplier target, not bank closure approval'],
], [585,420,690],y=287,h=552,size=26)
note(s,'Supporting plan: learning period 19 Nov–3 Dec. Earlier milestone summary dates require alignment with phase finishes and response tests.')
notes(s,'Source: tracker pp1–3 (authoritative current task windows for this presentation), revised plan pp10–11. Revised plan target/Phase10/M6 all 10 December. Plan summary M2/M3/M4 dates precede respective phase finishes; M5 19 November precedes response tests ending9 December. Use phase-end exit dates and reconcile with vendor at PSG. Tracker tuning starts6 December, while revised plan phase tuning7–8 December. Learning window19 November–3 December is plan proposal; tracker baseline start actual12 November. Confirm effective baseline coverage per site before accepting tuning. Do not imply all milestones achieved because their planned dates passed.')

s=sites;prep(s,'Site Validation','Complete the final visibility checks','The 17 November email reports all sensors connected to the DC master. Final validation remains open in the tracker.')
table(s,['Site / role','Latest evidence','Acceptance gate / owner route'],[
 ['DC — master','Master operational in reported sensor integration;\nvalidation row remains In Progress','LinkShadow + Ahmed Al Ghamari:\nvalidate health, throughput and discovery'],
 ['New HO — sensor','16 Nov: SPAN reaches sensor;\n17 Nov: all sensors integrated','LinkShadow + Adil Al Sinawi:\nprove traffic visible at master'],
 ['DR — sensor','16 Nov: intermittent connection;\n17 Nov: integration reported','LinkShadow + Network / Infrastructure:\nconfirm sustained connectivity'],
 ['BCP — sensor','11 Nov: powered / cabled; 16 Nov: licensed;\n17 Nov: no SPAN traffic observed','LinkShadow + Adil Al Sinawi:\nrestore and validate BCP feed'],
], [295,750,650],h=530,size=28)
note(s,'Proposed recovery checkpoint: confirm named owners, latest evidence and dated site-validation tasks at PSG on 2 December. Target closure of validation by 6 December, subject to vendor confirmation.')
notes(s,'Evidence: implementation email chain11,16,17 November; tracker1 December four appliance validation and three SPAN validation tasks remain In Progress. Site facts are latest available dated reports, not necessarily continuing faults. Proposed6 December checkpoint is PM recovery planning, not a vendor commitment. Avoid reusing superseded October installation bookings or old IP allocations. All technical acceptance remains IT Security1LoD with Network/vendor input.')

s=closure;prep(s,'Route to Closure','Proposed bank closure: 14 January 2027','Retain the vendor’s December targets and allow a controlled period for UAT, stabilisation and governance.')
table(s,['Gate','Date / period','Required outcome'],[
 ['Plan and capability confirmation','2 Dec 2026 — PSG','Confirm executable dates, owners and integration acceptance criteria'],
 ['Vendor delivery / handover target','6–10 Dec 2026','Site validation; response tests by9Dec; tuning6–8Dec; handover9–10Dec'],
 ['Functional testing / UAT*','13–17 Dec 2026','Prove coverage / response; conditional operational acceptance / go-live 17 Dec'],
 ['Defects and stabilisation*','20 Dec 2026–7 Jan 2027','Resolve material defects; demonstrate stable feeds and operational readiness'],
 ['Closure pack and recommendations*','10–12 Jan 2027','Signed technical acceptance, training, as-builts, support and financial position'],
 ['Formal project closure*','14 Jan 2027 — Thursday','PSG / CMF governance complete; no unresolved critical scope gap'],
], [530,465,700],h=540,size=27)
note(s,'*PM-proposed dates for review, not supplier commitments. Extension: 63 calendar days beyond 12 November. Missing plugin release dates remain uncommitted.')
notes(s,'Proposal authorised by Jordan1 December to seek mid-January2027 closure. Selected14 January (Thursday) as a practical mid-January working-day target; approved baseline12 November remains unchanged until approval. Vendor target10 December is separate from proposed bank closure. Post10December dates are PM proposals and must be agreed with operational owners and PSG. This buffer does not guarantee Sangfor/FortiMail response functionality becomes available. If a critical gap cannot be resolved, escalate a documented change/risk decision and revise the plan; no automatic deferral or scope waiver. Rebaseline form draft uses identical dates.')

s=original[4];prep(s,'Action Register','Owners and dates for the final delivery gates','Proposed recovery actions for confirmation on 2 December; existing commitments are identified in the notes.')
table(s,['Action','Responsible route','Target / status'],[
 ['Confirm full tracker, phase exits and capability matrix','Jordan Arthur / LinkShadow PM','2 Dec — proposed; awaiting confirmation'],
 ['Resolve site traffic / stability and validation evidence','Adil Al Sinawi / LinkShadow; Ahmed Al Ghamari','6 Dec — proposed; In Progress'],
 ['Prove agreed response actions and reconcile SIEM scope','LinkShadow / Ahmed Al Ghamari','9 Dec — tracker response-test target'],
 ['Tuning, guides, knowledge transfer and credentials','LinkShadow / IT Security','6–10 Dec — vendor plan'],
 ['UAT, defect closure and technical acceptance','Ahmed Al Ghamari / IT Security','13 Dec–7 Jan — proposed'],
 ['Brand Protection Compliance / IBRR outcome; closure pack','Jordan Arthur / Compliance; Finance inputs','12 Jan — proposed; outcomes TBC'],
 ['Rebaseline: plan endorsement, Sponsor and CMF route','Jordan Arthur / Mohammad Amir','PSG2Dec; submission date TBC'],
], [735,520,440],h=550,size=26)
note(s,'Jordan to continue the Sponsor-directed daily owner/date tracker until closure. Individual implementation assignments and availability require confirmation.')
notes(s,'Existing actions from22October PSG: Jordan obtain/circulate detailed plan and tracker for PSG confirmation, then resubmit rebaseline. Existing22October Sponsor email directs daily tracker. New proposed recovery targets are2December and6December site/capability checkpoints,13December–7JanuaryUAT/stabilisation,12Januaryclosure pack. Functional acceptance is IT Security1LoD; Information Security2LoD provides independent challenge/assurance, not substitute implementation ownership. Compliance IBRR closure is not evidenced. Finance spend/commitment reconciliation not evidenced.')

s=original[5];prep(s,'Scope and Integrations','Protect the intended detection and response value','Foundations are progressing; acceptance must demonstrate agreed capabilities and maintain the SIEM as the central log platform.')
table(s,['Deliverable / integration','Current evidence','Next gate'],[
 ['Brand Protection','Live confirmed22Oct; Compliance outcome TBC','Record administration / IBRR validation outcome'],
 ['NDR visibility, AD, dashboards, Azure / Entra','AD / dashboards / Azure marked Done','Validate against UAT cases and coverage'],
 ['FortiGate; ManageEngine ServiceDesk','In Progress; ServiceDesk connectivity allowed24Nov','Prove supported API / workflow actions'],
 ['Sangfor EDR; FortiMail','24Nov: plugins unavailable; no delivery date','Vendor capability matrix; agreed response outcome required'],
 ['SIEM / Sangfor firewall scope alignment','Two SIEM rows N/A; plan still includes SIEM / Sangfor firewall','Reconcile with agreed scope; record any approved change'],
 ['Knowledge transfer, as-builts, guides and credentials','9–10Dec planned; formal training date TBC','Document KT / training attendance and signed acceptance'],
], [490,620,585],h=545,size=27)
note(s,'Syslog collection alone cannot perform host quarantine or email blocking. No scope reduction or acceptance of duplicate log-only integration is assumed.')
notes(s,'Sources: revised vendor plan3.1/3.4 pp5–6; tracker phases5–10; 24November vendor email and30NovemberPM direction. Plan has FortiGate,Sangfor firewall,FortiMail,SangforEDR,TBD while tracker lists FortiGate,Azure,FortiMail,SangforEDR,ManageEngine and SIEMN/A. These are unresolved alignment items, not approved scope changes. Vendor confirms no response through syslog for SangforEDR/FortiMail and no committed plugin dates. Request supported-now versus future capability matrix, action permissions, test cases, security/change approvals and dates. Do not imply a new plugin delivery commitment or all product action examples are contractually guaranteed without reconciliation.')

s=original[6];prep(s,'Change Control','A schedule request supported by delivery gates','Baseline history and the current request remain distinct from supplier forecasts and technical change records.')
table(s,['Change / event','Position','Schedule / cost impact'],[
 ['16 Jun2026 — CMF rebaseline','Approved','Closure16Jun →12Nov2026;\napproved budget OMR84,053.550'],
 ['22 Oct2026 — request to PSG','Rejected in its current form','Updated detailed plan / dates required before resubmission'],
 ['1 Dec2026 review — tracker / revised plan','Current vendor forecast; no approval evidenced','Supplier target10Dec2026; review phase / scope alignment'],
 ['2 Dec2026 — current rebaseline request','DRAFT for PSG review and onward approval','Proposed closure14Jan2027; +63calendar days;\nno additional budget requested'],
 ['Technical changes / scope reconciliation','References and complete register TBC','No approved reduction / deferral inferred'],
], [565,520,610],h=535,size=28)
note(s,'This is the evidenced baseline history for the update, not a certified complete technical CR register. PSG confirmation, Sponsor endorsement and CMF approval remain to be recorded.')
notes(s,'Sources: CMF_ReBaseline_Feedback_Sheet_NDR.pdf16June, paired June request;22OctoberPSG draft minutes; revised plan blank approval block; current user instruction and1Decembertracker. No later approved closure or cost change found. Proposed extension12November–14January is63calendar days. Original closure16June is historical, not the current baseline. Template requires PSG approval/minutes or Sponsor written approval of rebaseline changes before CMF submission, plus Sponsor approval of filled form. Record actual outcome after2December meeting; do not prefill approval/signatures. Obtain complete technical CR register before closure.')

s=original[7];prep(s,'Key Risks','Manage the remaining delivery risk explicitly','Positive outlook depends on closing functional and operational gates, with early escalation where dates are uncommitted.')
table(s,['Risk / impact','Mitigation / next evidence','Owner route / target'],[
 ['Response plugins have no committed release\nHigh scope / schedule exposure','Obtain capability matrix and supported alternative;\nretain scope until an approved decision','LinkShadow / PM / IT Security\n2Dec checkpoint proposed'],
 ['Incomplete feeds or unstable connectivity\nCoverage and learning-period risk','Validate all sites; agree effective learning baseline;\nretain health / throughput evidence','Network / LinkShadow\n6Dec proposed'],
 ['Late defects / limited delivery cover\nJanuary closure may be challenged','Confirm resources; track defects daily;\nprotect UAT and stabilisation gates','PM / technical leads\n2Dec through7Jan proposed'],
 ['Handover without complete evidence\nOperational and governance exposure','Require as-builts, KT, access ownership,\nacceptance and residual-risk decisions','IT Security / PM\n10–12Jan proposed'],
], [550,700,445],h=535,size=28)
note(s,'Risks remain open. A mid-January allowance improves the recovery path; it does not replace a committed solution to the outstanding functional gap.')
notes(s,'Current risks developed from24Novemberplugin limitations,1Decemberoverdue/in-progress tasks and plan handover gates. Proposed owners are routes for confirmation, not newly evidenced individual commitments. Information Security2LoD independently challenges residual risk; appropriate governance approves any scope/risk treatment. No external research or new policy assumptions used.')

s=original[8];prep(s,'Key Issues','Resolve four issues to unlock the next stage','Keep each issue tied to evidence, a resolution route and an acceptance condition.')
table(s,['Issue / evidence date','Handling plan','Status / target'],[
 ['Approved12Nov closure has passed\nTracker target10Dec; rebaseline pending','Confirm detailed plan, then endorse14Jan request\nand follow Sponsor / CMF approval route','Open — PSG2Dec'],
 ['BCP no SPAN reported17Nov\nAppliance / feed validation still In Progress1Dec','Confirm current position and traffic tests;\nrevalidate DR / NewHO stability and master visibility','Open —6Dec proposed'],
 ['SangforEDR / FortiMail plugins unavailable24Nov\nNo committed dates; syslog lacks response','Vendor to document supported actions / gaps;\nresolve acceptance against agreed scope','Open —2Dec capability checkpoint'],
 ['Plan / tracker scope and exit dates differ\nMilestone summaries precede phase finishes','Use phase exits; reconcile SIEMN/A and integrations;\nconfirm owners and any approved changes','Open —2Dec review'],
], [650,645,400],h=535,size=28)
note(s,'The tracker reports zero blocked tasks. The issues above still require resolution; a tracker status is not evidence of functional acceptance.')
notes(s,'ScheduleRed is last agreed22OctoberPSG; do not automatically reset rating after a proposed rebaseline. Latest supporting sources:1Decembertracker; revised plan;17/24/30Novemberemails. Issue dates are source/report dates; detailed issue-log IDs and technical CR references remainTBC.')

s=original[9];prep(s,'Lessons and Controls','Apply the delivery lessons before closure','Practical controls for the remaining work, drawn from the implementation record.')
table(s,['Observed challenge','Control for the remaining delivery','Expected benefit'],[
 ['Milestones and prerequisites did not align','Use exit evidence and phase-end dates;\nname a delivery owner and dependency for each task','Reliable progress reporting and escalation'],
 ['Physical connectivity differed from traffic visibility','Validate from mirror source through sensor to master;\ninclude throughput, discovery and stability tests','Demonstrable monitoring coverage'],
 ['Log collection was proposed where response is needed','Confirm product capability and acceptance cases\nbefore marking integration complete','Protect intended security value'],
 ['Dates moved ahead of acceptance evidence','Retain UAT, stabilisation and credential-transfer gates;\nmake approval decisions explicit','Sustainable handover and credible closure'],
], [530,715,450],h=525,size=29)
note(s,'These are PM-proposed delivery controls for confirmation; final lessons will be captured in the closure pack.')
notes(s,'Lessons reflect locally evidenced plan-date conflicts,16–17Novemberconnectivity/traffic reports,24Novemberintegration limitation and repeated schedule movement. Do not attribute motive or fault. Controls are recommendations, not assertions that final lessons or PWG sign-off already occurred.')

s=original[10];prep(s,'Budget Status','Approved funding is unchanged','The current request seeks schedule relief. Financial reconciliation remains part of the closure requirements.')
table(s,['Budget position (OMR)','Capex','Opex','Total'],[
 ['CMF-approved allocation','1,702.050','82,351.500','84,053.550'],
 ['Committed','TBC','TBC','TBC'],
 ['Spent / paid','TBC','TBC','TBC'],
 ['Balance / savings','TBC','TBC','TBC'],
 ['Additional budget requested','0.000','0.000','0.000'],
], [640,350,350,355],h=495,size=31)
note(s,'Source: June2026CMF approval. No later approved cost change found. “No additional budget requested” does not confirm zero financial exposure or savings.')
notes(s,'Approved costOMR84,053.550=Capex1,702.050+Opex82,351.500 under Juneapproval. Finance commitments/paid/savings not established; do not derive remaining budget from LPO working totals. Confirm any support, licensing or resourcing impact before submission and reconcile Finance records before closure. CostGreen remains last confirmed rating, not a fresh independent financial assessment.')

s=original[11];prep(s,'PSG Decisions Requested','Confirm the plan, then approve the recovery route','For the PSG meeting on2December2026. Decisions below are requested; outcomes are not pre-recorded.')
table(s,['Decision requested','What the decision enables'],[
 ['1  Confirm the reviewed detailed plan and named owners','A reconciled tracker, site-validation evidence and achievable phase exits'],
 ['2  Resolve the integration capability / acceptance approach','Response-capable outcomes; explicit handling of gaps without assumed scope waiver'],
 ['3  Endorse the proposed14January2027 closure rebaseline','Sponsor-approved request for onward CMF approval; no additional budget requested'],
 ['4  Confirm UAT, stabilisation and closure responsibilities','IT Security acceptance; independent assurance / Compliance outcomes; operational handover'],
], [830,865],h=535,size=30)
note(s,'Schedule remains Red against the approved12November2026baseline. Record PSG decisions in the minutes and complete the formal approval route before changing the baseline.')
notes(s,'No approval implied.22OctoberPSG required updated plan review/confirmation before rebaseline resubmission; confirm plan before schedule decision. Rebaseline template: Sponsor approval of completed form plus PSG approval/minutes or Sponsor written approval for changes prior to CMF. SponsorMohammadAmir, PMJordanArthur. Proposed formal closure14Januarysubject scope delivery,test/defect outcomes,readiness and governance. Meeting time/location not supplied and therefore omitted.')

s=original[12];text(s,165,250,1400,170,'Delivery is progressing.\nThe next step is to prove readiness and secure closure.',55,True,NAVY)
text(s,165,490,1250,150,'Vendor handover target:10December2026\nProposed project closure:14January2027',41,False,ORANGE)
text(s,165,1015,900,40,'OIB Internal  |  DRAFT v0.1  |  For PSG review',22,False,MUTED)
notes(s,'Thank you. Return to the decisions slide to record owners, dates, conditions and formal approvals. This presentation does not close the project or change the approved baseline.')

# Insert readable spaces around compact dates/product names without changing meaning.
replacements={'by9Dec':'by 9 Dec','tuning6–8Dec':'tuning 6–8 Dec','handover9–10Dec':'handover 9–10 Dec','PSG2Dec':'PSG 2 Dec','OMR84':'OMR 84','calendar days':'calendar days','12November':'12 November','14January':'14 January','10December':'10 December','2December':'2 December','10Dec':'10 Dec','2Dec':'2 Dec','6Dec':'6 Dec','7Jan':'7 Jan','12Jan':'12 Jan','9Dec':'9 Dec','22Oct':'22 Oct','16Jun':'16 Jun','12Nov':'12 Nov','1Dec':'1 Dec','17Nov':'17 Nov','24Nov':'24 Nov','SangforEDR':'Sangfor EDR','SIEMN/A':'SIEM N/A','NewHO':'New HO','63calendar':'63 calendar','Jun2026':'Jun 2026','Oct2026':'Oct 2026','Dec2026':'Dec 2026','Jan2027':'Jan 2027','November2026':'November 2026','January2027':'January 2027','December2026':'December 2026'}
for s in prs.slides:
    for sh in s.shapes:
        frames=[sh.text_frame] if sh.has_text_frame else ([c.text_frame for row in sh.table.rows for c in row.cells] if sh.has_table else [])
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    for a,b in replacements.items():r.text=r.text.replace(a,b)
                    r.text=re.sub(r'(?<=[A-Za-z:])(?=\d{1,2}\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))',' ',r.text)
                    r.text=re.sub(r'(\d)(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?![a-z])',r'\1 \2',r.text)
                    r.text=r.text.replace('→',' → ')
                    r.text=re.sub(r'(?<=[A-Za-z])(?=20\d{2})',' ',r.text)
                    r.text=re.sub(r'(?<=20\d{2})(?=[A-Za-z])',' ',r.text)
    text(s,1810,1020,70,30,str(prs.slides.index(s)+1) if hasattr(prs.slides,'index') else str(ordered.index(s)+1),19,False,MUTED,PP_ALIGN.RIGHT)

prs.core_properties.title='NDR & Brand Protection — PSG Update, 2 December 2026'
prs.core_properties.subject='OIB Internal — delivery progress, milestones and proposed schedule rebaseline'
prs.core_properties.author='Jordan Arthur'
prs.core_properties.keywords='OIB Internal; DRAFT v0.1; 2 December 2026'
prs.save(DEST)
print(DEST)
