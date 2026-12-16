from pathlib import Path
from copy import deepcopy
import re, json
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT=Path(r'D:\VS\NDR Project')
WORK=ROOT/'.codex-work/psg-02dec'
REF=ROOT/'Templates/Waterfront Project PSG Meeting_14_07_26.pptx'
DEST=ROOT/'NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_DRAFT_v0.2.pptx'
prs=Presentation(REF)
NAVY='003C4C';ORANGE='C85100';TEAL='00B6CD';SAND='DFCCBC';PALE='EAF2F5';WHITE='FFFFFF';MUTED='4D626C';GREEN='22804F';RED='AC2532';LIGHTGREEN='E2F3DE'
BODY='Helvetica Neue';HEAD='Calibri'
def col(c):return RGBColor.from_string(c)
def rm(sh):sh.element.getparent().remove(sh.element)
def textbox(s,x,y,w,h,txt,size=32,font=BODY,bold=False,color=NAVY,align=PP_ALIGN.LEFT):
    sh=s.shapes.add_textbox(Pt(x),Pt(y),Pt(w),Pt(h));tf=sh.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=Pt(0);tf.margin_top=tf.margin_bottom=Pt(0)
    for i,line in enumerate(txt.split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=line;p.alignment=align;p.space_after=Pt(10)
        for r in p.runs:r.font.name=font;r.font.size=Pt(size);r.font.bold=bold;r.font.color.rgb=col(color)
    return sh
def rect(s,x,y,w,h,fill):
    sh=s.shapes.add_shape(MSO_SHAPE.RECTANGLE,Pt(x),Pt(y),Pt(w),Pt(h));sh.fill.solid();sh.fill.fore_color.rgb=col(fill);sh.line.fill.background();return sh
def clean(s):
    for sh in list(s.shapes):
        if sh.shape_id==8:continue
        if sh.shape_type==13 and sh.top<Pt(200) and sh.width<Pt(600):continue
        rm(sh)
def headline(s,txt):textbox(s,112,215,1695,115,txt,72,HEAD,True,ORANGE)
def caption(s,txt,y=870):textbox(s,112,y,1695,70,txt,24,BODY,False,MUTED)
def foot(s,i):
    textbox(s,112,1015,1070,34,'OIB Internal  |  PSG 2 December 2026  |  DRAFT v0.2  |  '+str(i),18,BODY,color=MUTED)
def notes(s,txt):s.notes_slide.notes_text_frame.text='OIB Internal\n'+txt
def table(s,headers,rows,widths,y=310,h=520,size=24):
    sh=s.shapes.add_table(len(rows)+1,len(headers),Pt(112),Pt(y),Pt(sum(widths)),Pt(h));t=sh.table
    for c,w in zip(t.columns,widths):c.width=Pt(w)
    t.rows[0].height=Pt(65)
    for ri,row in enumerate([headers]+rows):
        for ci,val in enumerate(row):
            c=t.cell(ri,ci);c.text=str(val);c.margin_left=c.margin_right=Pt(13);c.margin_top=c.margin_bottom=Pt(9);c.vertical_anchor=MSO_ANCHOR.MIDDLE
            c.fill.solid();c.fill.fore_color.rgb=col(NAVY if ri==0 else (WHITE if ri%2 else PALE))
            for p in c.text_frame.paragraphs:
                p.space_after=Pt(0)
                for r in p.runs:r.font.name=BODY;r.font.size=Pt(size);r.font.bold=ri==0;r.font.color.rgb=col(SAND if ri==0 else NAVY)
    return t
def columns(s,lefttitle,left,righttitle,right):
    textbox(s,112,350,790,62,lefttitle,36,BODY,True,TEAL)
    textbox(s,112,430,790,410,left,32)
    textbox(s,1012,350,795,62,righttitle,36,BODY,True,TEAL)
    textbox(s,1012,430,795,410,right,32)

titles=[]
for i,s in enumerate(prs.slides):
    s.element.set('show','1')
    title=next((sh for sh in s.shapes if sh.shape_id==8 and sh.has_text_frame),None)
    titles.append(title.text if title else ('Agenda' if i==1 else ('Thank you' if i==24 else 'Project cover')))
    if 2<=i<=23:clean(s)
    # Remove all inherited notes, including Waterfront project facts.
    notes(s,'Prepared 1 December 2026 for PSG on 2 December. Reported progress is distinct from acceptance; proposed dates and decisions remain pending approval.')

# 1: retain cover artwork, logo, font and original title positioning.
s=prs.slides[0]
for sh in s.shapes:
    if sh.has_text_frame and sh.shape_id==77:
        sh.text='NDR & Brand\nProtection Project';sh.height=Pt(210);sh.width=Pt(1040)
        for p in sh.text_frame.paragraphs:
            p.alignment=PP_ALIGN.LEFT
            for r in p.runs:r.font.name=HEAD;r.font.size=Pt(80);r.font.bold=True;r.font.color.rgb=col(NAVY)
    elif sh.has_text_frame and sh.shape_id==78:
        sh.text='Jordan Arthur\n2 December 2026';sh.width=Pt(1050)
        for p in sh.text_frame.paragraphs:
            p.alignment=PP_ALIGN.LEFT
            for r in p.runs:r.font.name=HEAD;r.font.size=Pt(36);r.font.color.rgb=col(NAVY)
textbox(s,130,470,1060,105,'Project Steering Group Meeting\nStatus at 1 December 2026',36,HEAD,color=ORANGE)
notes(s,'Template: Waterfront Project PSG Meeting_14_07_26.pptx, supplied as the corrected reference. Project cover name/date updated; all 23 subsequent category titles, repetitions and slide order retained. Original title objects, masters, logo and theme retained. Calibri titles and Helvetica Neue body text match reference font settings. Current progress source is LinkShadow NDR Project Tracker_1Dec26_v1.1.pdf. Prior v0.1 deck retained.')

# 2: agenda keeps the source typography: Calibri66 heading / Calibri28 list.
s=prs.slides[1]
sh=next(x for x in s.shapes if x.has_text_frame)
items=['Agenda','Project Summary','Visual Update','Project Schedule','Shipment Schedule','Movement Readiness','IT Migration','Movement Plan','Key Action Items','Change Request Log','Key Risks','Key Issues','Project Budget Summary','Recommendation','Recommendations and Approvals']
tf=sh.text_frame;tf.clear()
for i,val in enumerate(items):
    p=tf.paragraphs[0] if i==0 else tf.add_paragraph();p.text=val;p.space_after=Pt(12 if i else 18)
    for r in p.runs:r.font.name=HEAD;r.font.size=Pt(66 if i==0 else 28);r.font.bold=True if i==0 else False;r.font.color.rgb=col(NAVY)
notes(s,'Agenda labels follow the exact category titles present in the supplied reference. Shipment Schedule covers appliance delivery/logistics evidence. Movement Readiness and Movement Plan cover NDR operational transition; no office relocation or business-service migration is asserted.')

# 3: project summary using the source's six-row structure and Helvetica Neue24.
s=prs.slides[2]
t=table(s,['Project Name','NDR & Brand Protection','Project Sponsor','Mohammad Amir'],[
 ['Project Manager','Jordan Arthur','Third Party Provider(s)','LinkShadow / KR\nSOCRadar / DreamLab'],
 ['Technical Lead','Ahmed Al Ghamari','Network Lead','Adil Al Sinawi'],
 ['Kick-Off Date','7 July 2026','Approved Closure Date','12 November 2026'],
 ['Project Badging','Cost RAG','Schedule RAG','Scope RAG'],
 ['','GREEN','RED','GREEN'],
], [338,445,386,526],y=273,h=505,size=24)
for ci in [1,3]:
    c=t.cell(0,ci);c.fill.fore_color.rgb=col(WHITE)
    for p in c.text_frame.paragraphs:
        for r in p.runs:r.font.color.rgb=col(NAVY)
for ri in range(1,6):
    for ci in [0,2] if ri<4 else ([0] if ri==4 else []):
        c=t.cell(ri,ci);c.fill.fore_color.rgb=col(NAVY)
        for p in c.text_frame.paragraphs:
            for r in p.runs:r.font.bold=True;r.font.color.rgb=col(SAND)
for ci in [1,2,3]:t.cell(4,ci).fill.fore_color.rgb=col(SAND)
for ci,fill in [(1,LIGHTGREEN),(2,'F9B7B6'),(3,LIGHTGREEN)]:t.cell(5,ci).fill.fore_color.rgb=col(fill)
t.cell(4,0).merge(t.cell(5,0))
caption(s,'NDR: 61% (31/51). Brand Protection live. Proposed closure:14January2027, pending approval. Scope/Cost Green:last confirmed; Schedule Red:22October. Integration capability risk remains open.',817)
notes(s,'Source: updated1Decembertracker v1.1; 22OctoberPSG forBrandProtectionlive and ScheduleRed; JuneCMF approvedclosure12November and budget. Cost/ScopeGreen are last confirmed historical ratings (August), not new approvals. TechnicalLeadAhmed explicitly named19November; NetworkAdil. Kickoff7July is evidenced bankPSG kickoff; originalinitiationDecember2025 exactcommencementdayTBC; vendorstart7October isseparate. Integration scope/capability issue remains unresolved.')

# 4: editable visual progress.
s=prs.slides[3]
headline(s,'Implementation continues to advance')
for x,v,label,c in [(112,'61%','Overall complete',TEAL),(555,'31 / 51','Done / tasks in scope',GREEN),(998,'12','In progress',ORANGE),(1441,'11','Overdue',RED)]:
    rect(s,x,365,366,185,PALE);textbox(s,x+20,380,326,100,v,80,HEAD,True,c);textbox(s,x+20,488,326,55,label,24)
rect(s,112,592,1695,46,PALE);rect(s,112,592,1695*31/51,46,TEAL)
textbox(s,112,688,1695,135,'Brand Protection live  •  Core NDR platform integrated\nIdentity, alerting, dashboards and Azure foundations reported complete',36)
caption(s,'Latest tracker: 31 Done, 12 In Progress, 8 Not Started, 0 Blocked and 11 Overdue. Completion is an unweighted supplier task count.')
notes(s,'Latesttracker1Dec26_v1.1 summary61%=31/51rounded. Counts reconcile31+12+8=51; twoSIEMN/Arows excluded. ZeroBlocked doesnotmeanabsenceofissues. All-sensor/master integration vendorreported17Novemberwith BCP noSPANexception; notfulltechnicalacceptance. Compareold55%onlyaspreviousversion, notretainedcurrentmetric.')

# 5: three completed tasks, without invented dates or site.
s=prs.slides[4];headline(s,'Three further tasks are now marked Done')
table(s,['Task','Previous status','Latest status','Evidence limit'],[
 ['Sensor deployment / validation row\n(planned 5 November)','In Progress','Done','Site unnamed; actual completion date blank'],
 ['Create analyst and administrator accounts','Not Started','Done','Actual completion date blank'],
 ['Apply agreed anomaly whitelisting','Not Started','Done','Actual completion date blank'],
], [680,290,245,480],y=358,h=400,size=24)
caption(s,'Three appliance rows, traffic validation, remaining integrations, response testing, tuning review and handover remain open.',813)
notes(s,'VerifiedagainstoldandnewPDFvisuallybecausev1.1textencodingisbroken. Exactly3statuschanges; nootherdatesortargetschanged. Unnamedsensorplanned5NovembercannotbemappedtoBCP/DR/HOorclaimedcompleteon5November. Allnewactualdatesblank. 31Doneisreportedstatus,notsignedtechnicalacceptance.')

# 6: preserve Project Schedule heading at the top, table typeface/size.
s=prs.slides[5]
table(s,['Description','Scope / timing','Current anticipated dates','Status','Remarks'],[
 ['M1 Workshop','Technical scope / planning','7 Oct 2026','Done','Tracker shared14Oct; formal outcome evidence required'],
 ['M2 Prerequisites / access','Firewall / access / inventory','27–28 Oct 2026','Done','Latest actual19Nov; supporting change references TBC'],
 ['M3 Appliance deployment','Master +3 sensors','2–5 Nov 2026','1Done /3In Progress','Latest sensor actual date blank'],
 ['M4 Traffic / discovery','SPAN, throughput, DHCP / DNS','9–12 Nov 2026','Partly complete','Three traffic-validation tasks In Progress'],
 ['Identity / alerting / dashboards','AD, SMTP and visibility','16 /17 /18 Nov plan','Done / SIEMTBC','ActualAD12Nov,SMTP3Nov,dashboards by22Nov'],
 ['M5 Integrations / response','Remaining integrations / tests','19 Nov–9 Dec 2026','In Progress','AzureDone; response tests Not Started'],
 ['Tuning / review','Session, accounts, whitelisting','6–8 Dec 2026','Partly complete','Accounts / whitelisting Done; review Not Started'],
 ['M6 Vendor handover','Docs, KT, credentials, acceptance','9–10 Dec 2026','Not Started','Supplier target; bank closure separately proposed'],
], [315,360,305,275,440],y=250,h=620,size=24)
caption(s,'Vendor target:10December2026. Reconcile milestone phase exits; approved bank closure remains12November2026.',950)
notes(s,'Source:updatedtracker v1.1 and revisedplanpp10–11. Dates unchanged versuspriortracker. RevisedplanM2/M3/M4 summarydates27Oct/2Nov/9Nov precedephasefinish28Oct/5Nov/12Nov; M5summary19Novprecedesresponsetest9Dec. Usefullphasewindowsandconfirmactualexitdates. Baselineperiod19Nov–3Decinplanbutactualstart12Novintracker: requirestablefullsitecoverage. SIEMN/Aunresolvedagainstscope. 1of4deploymentrowsDone latestunnamedsensor, actualblank.')

# 7: same schedule title, visual approval-to-closure chain.
s=prs.slides[6];headline(s,'PLAN TO ACCEPTANCE AND CLOSURE CHAIN')
gates=[('2 Dec','Plan / capability\nconfirmation',SAND),('6–10 Dec','Validate / tune /\nvendor handover',SAND),('13–17 Dec*','UAT / conditional\noperational acceptance',PALE),('20 Dec–7 Jan*','Defects / stable\noperation',PALE),('10–14 Jan*','Closure pack /\nformal decisions',LIGHTGREEN)]
for i,(dt,desc,c) in enumerate(gates):
    x=112+i*343;rect(s,x,400,315,240,c);textbox(s,x+15,425,285,65,dt,36,HEAD,True,ORANGE,PP_ALIGN.CENTER);textbox(s,x+15,510,285,105,desc,24,align=PP_ALIGN.CENTER)
caption(s,'*PM-proposed bank gates for review. Proposed formal closure: 14 January 2027 (+63 calendar days). Plugin delivery remains uncommitted.',735)
notes(s,'Vendor10Decembertargetfromtracker. PMproposedUAT13–17Dec,conditionaloperationalacceptance/go-live17Dec,stabilisation20Dec–7Jan,closurepack10–12Jan,formalclosure14Jan; notvendorcommitmentsorapprovals. RequiredPSG/Sponsor/CMFroutepending. PriortemplateoccupancychainreplacedwithNDRgates; noWaterfrontauthorityorutilitydependenciescarriedover.')

# 8: remaining schedule dependencies.
s=prs.slides[7];headline(s,'What remains before operational acceptance')
table(s,['Dependency','Next evidence / decision','Date / owner route'],[
 ['All-site coverage and stability','Validate feed at master, licensed throughput, DHCP / DNS; confirm effective learning period','6 Dec proposed\nAdil / LinkShadow; Ahmed acceptance'],
 ['Supported integration capabilities','Written detection / enrichment / response matrix; resolve Sangfor EDR / FortiMail and SIEM scope','2 Dec checkpoint proposed\nLinkShadow / Ahmed / PM'],
 ['Response testing and tuning','Test agreed actions by9Dec; complete post-baseline review and preliminary tuning','6–9 Dec vendor tracker\nLinkShadow / IT Security'],
 ['Bank UAT, training and readiness','Witnessed tests, defect decisions, KT / formal training confirmation, operational ownership','13–17 Dec proposed\nIT Security / Ahmed'],
], [475,750,470],y=350,h=500,size=24)
caption(s,'No critical scope or readiness gap is assumed acceptable. Proposed dates require owner/resource confirmation and formal decisions.')
notes(s,'Remaininggatesbasedonupdatedtrackerandimplementationemails17/24/30November. SangforEDR/FortiMailpluginsunavailable24November,noETA. SIEMcentralperPM30NovbuttrackerforwardingN/Aconflictswithplan. FormaltrainingdatesTBC;9–10DecisKT/handoverwindow,notbookedtwo-daytraining. ExactfullsitevalidationdateandlearningrestartTBC.')

# 9: shipment title retained; only actual appliance logistics evidence used.
s=prs.slides[8]
table(s,['Category / area','Latest delivery / deployment evidence','Key items included','Comments'],[
 ['DC — master','Master operating in vendor-reported sensor integration17Nov','LS3000 master / management connectivity','Final deployment / validation row remains In Progress'],
 ['New HO — sensor','16Nov SPAN reaches sensor;17Nov all sensors integrated','LS3000 sensor / SPAN and master link','Validate master visibility and stable feed'],
 ['DR — sensor','16Nov intermittent connection;17Nov integration reported','LSSR1G sensor / connectivity','Prove sustained stability; actual delivery date TBC'],
 ['BCP — sensor','11Nov powered / cabled;16Nov reachable / licensed','LS-SR500 / iDRAC, management, SPAN','17Nov no SPAN observed; final traffic proof pending'],
], [270,590,380,455],y=265,h=540,size=24)
caption(s,'This slide records appliance logistics and deployment evidence. Dispatch / receipt dates are TBC; the updated tracker adds no new shipment dates.',845)
notes(s,'ShipmentSchedulecategoryretainedexactlyasperuser. NoNDRshipmentETAorneworderisinupdatedtracker; do notinventdeliverydatesorcarryWaterfrontfurniturefacts. Vendor17Novemberall-sensorintegrationandBCP11/16Novemberprogressprovehardwarepresence/functionalityreported,butnotfullscopeacceptance. NewDoneunnamedsensorrowcannotidentifyasite.')

# 10: Movement Readiness maps to transition into operational use.
s=prs.slides[9];headline(s,'Critical / Action Items')
table(s,['Action Item','Status','Owner','Target Date','Comments'],[
 ['Site traffic validation','In Progress','Network / vendor','6 Dec*','Feeds / throughput / DHCP-DNS'],
 ['Integration capability','Open','Vendor / Ahmed','2 Dec*','Supported actions / permissions'],
 ['Response testing','Not Started','Vendor / IT Security','9 Dec','Tracker test end date'],
 ['UAT / acceptance','Proposed','IT Security / Ahmed','13–17 Dec*','Capability and UAT passed'],
 ['Handover readiness','Pending','IT Security / vendor','9–10 Dec','KT; formal training date TBC'],
], [380,255,350,280,430],y=345,h=500,size=32)
caption(s,'Movement Readiness = readiness to transition the NDR service into operations. *PM-proposed dates, subject to agreement.',920)
notes(s,'Nooffice/staffmovementisinNDRscope. Ownerrouteisproposedconfirmation,notnewindividualcommitment. Ahmedtechnicallead,AdilNetwork. CredentialsandwhitelistingtasksnowDonewithoutactualdatesdoesnotcompletecustomerpasswordtransfer/removalofbuildcredentials; latterPhase10NotStarted. Formaltrainingnotbooked/evidenced.')

# 11 and12: IT Migration: NDR technical transition rather than office migration.
s=prs.slides[10];headline(s,'Executive Summary')
columns(s,'Planned approach','Complete validation of the deployed master and sensors.\nProve all-site monitoring coverage before accepting the effective learning baseline.\nConfirm integration value and supported response actions.','Progress to build on','31 of51 tasks Done (61%).\nIdentity, SMTP, dashboards and Azure foundations reported complete.\nAccounts and anomaly whitelisting now marked Done.\nVendor targets10December handover.')
caption(s,'IT Migration is used here for the NDR implementation-to-operations transition. Formal technical acceptance remains pending.')
notes(s,'Updatedsuppliertrackerstatusandlocalemails. NoassertionthatNDRmovesCBO/MSX/MalaaorchangespublicIPs. BodyfontHelveticaNeue32,sectionlabels36,Calibri72headingsasreference. Positiveoutlookisconditionaloncurrentopenvalidation/integrationgates.')
s=prs.slides[11];headline(s,'Approach: validate, enable and test')
columns(s,'Controlled implementation','Validate each site feed and master / sensor health.\nAgree the response action, required permissions, operator approval and test evidence.\nApply the normal approved change process for technical configuration.','Protect the transition','Use the submitted rollback plan with confirmed operational contacts and change references.\nRetain the agreed scope until an explicit change decision.\nRecord tests, defects, access ownership and support procedures.')
caption(s,'The rollback plan is available (27 October); its approval block is blank. Site-specific methods, contacts and change records require confirmation.')
notes(s,'Rollbackprovided27October,blankapproval;revisedplanidentifiesAhmed/AdilbutrollbackstillrepeatsJordan. Avoidclaimapprovedrollbackortestedrollback. Noresponsepermissionor60percentthresholdagreementinferred. PM/ITSecurityretainsimplementation/responseownership;InformationSecurityindependent2LoD.')

# 13–16: source's four Movement Plan slides retained, populated by staged handover.
s=prs.slides[12];headline(s,'Transition Plan: vendor completion and bank UAT')
columns(s,'Stage 1 — vendor target 6–10 December','6–8Dec: preliminary tuning and post-baseline review.\nBy9Dec: test agreed response actions.\n9–10Dec: as-builts, guides, knowledge transfer and credential handover.\nClose open site / integration validations before acceptance.','Stage 2 — PM proposal 13–17 December','Witnessed functional UAT under IT Security.\nValidate monitoring coverage and currently supported integration actions.\nRecord test evidence, defects and residual risks.\n17Dec: conditional operational acceptance / go-live.')
caption(s,'Vendor windows and PM-proposed bank gates are distinct. Missing product-feature dates are not assumed deliverable within the allowance.')
notes(s,'MovementPlanhereisoperationaltransition,nohardware/staffrelocationplanned. Datesmatchrebaselinev0.2. Conditional17Decacceptanceonlyifscope/sitecapabilityandsatisfactoryUAT;onlynoncriticalaccepteddefectsmaypassintostabilisation.')
s=prs.slides[13];headline(s,'Transition Plan: ownership and stabilisation')
columns(s,'Operating ownership','IT Security: implementation, UAT and technical acceptance.\nNetwork: SPAN, connectivity and measured capacity.\nVendor / KR: integration delivery, tuning, documentation and support.\nInformation Security: independent governance and assurance.','20December–14January — PM proposal','20Dec–7Jan: resolve noncritical accepted defects and prove stable operation.\n10–12Jan: final evidence, financial / commercial position and closure pack.\n14Jan: formal closure subject to required PSG / CMF decisions.')
caption(s,'Customer-owned platform access and removal of implementation credentials remain required handover gates. Individual commitments and resource cover TBC.')
notes(s,'Rolesfromprojectrulesandrevisedplan,notnewcommitments. NoautomatictransferofresponseauthoritytoNetwork. Post10DecemberdatesPMproposed. Supportcoverage/additionalchargesrequirewrittenconfirmation. FinalclosureincludesBrandProtectionadministration/ComplianceoutcomeandFinanceposition.')
s=prs.slides[14]
textbox(s,112,195,1695,90,'NDR Operational Transition — Dated Gates',48,HEAD,True,ORANGE)
periods=['2 Dec','6–10 Dec','13–17 Dec*','20 Dec–7 Jan*','10–14 Jan*']
rows=[['Plan / capability confirmation','●','','','',''],['Site validation / vendor completion','','●','','',''],['Response tests / tuning / KT','','●','','',''],['Bank functional UAT / acceptance','','','●','',''],['Defect closure / stable operation','','','','●',''],['Closure pack / formal decisions','','','','','●']]
t=table(s,['Transition activity']+periods,rows,[545,230,230,230,230,230],y=310,h=495,size=24)
for ri in range(1,7):
    for ci in range(1,6):
        c=t.cell(ri,ci)
        if c.text=='●':
            c.fill.fore_color.rgb=col(PALE)
            for p in c.text_frame.paragraphs:
                p.alignment=PP_ALIGN.CENTER
                for r in p.runs:r.font.color.rgb=col(ORANGE);r.font.size=Pt(36)
caption(s,'*PM proposals for approval. Current approved closure:12November2026. Proposed closure:14January2027. Vendor target:10December2026.',850)
notes(s,'TimelineactivitymatrixreplacesWaterfrontmovementimagewhilepreservingMovementPlantitle. DatesfromupdatedtrackerandPMproposal. Symbolsareplanningwindows,notcompletedmilestones. Noresetofapprovedstart/baseline. PMinitial2Decand6Deccheckpointssubjectvendor/ownerconfirmation.')
s=prs.slides[15]
textbox(s,112,195,1695,90,'Transition Exit Criteria',48,HEAD,True,ORANGE)
table(s,['Gate','Exit evidence','Accountable acceptance route'],[
 ['Coverage / platform','All appliance health, master visibility, SPAN / throughput, DHCP / DNS and learning sufficiency','IT Security / Ahmed with Network and LinkShadow'],
 ['Functional / response','Agreed integration matrix, witnessed tests, permissions and defect disposition','IT Security / Ahmed; PM scope governance'],
 ['Operational handover','KT / training record, guides / as-builts, support procedure, customer-owned access','IT Security / operations; LinkShadow deliverables'],
 ['Project closure','Signed acceptance, residual risks, Brand Protection evidence, finance and approvals','Jordan / Sponsor / PSG / CMF as applicable'],
], [355,900,440],y=320,h=495,size=24)
caption(s,'A passed target or a Done status without supporting dates/tests does not, by itself, close an acceptance gate.',850)
notes(s,'Sourceplanhandoverpp16–17andgovernance. FormaltrainingactualdatesandcompletionTBC. ComplianceIBRRvalidationunconfirmed;BrandProtectionliveconfirmed22October. Noautomaticdeferredscopeacceptance. Conditional17Decoperationalacceptanceand14Janformalclosurepending.')

# 17: key action list.
s=prs.slides[16]
table(s,['Action Item','Owner route','Status','Target / date'],[
 ['Confirm detailed plan, full tracker and integration capability matrix','Jordan / LinkShadow PM / Ahmed','Open','2 Dec proposed'],
 ['Validate all-site feeds and sustained stability','Adil / LinkShadow; Ahmed acceptance','In Progress','6 Dec proposed'],
 ['Test response actions; reconcile SIEM / integration scope','LinkShadow / Ahmed / PM','Open','9 Dec tracker target'],
 ['Complete tuning, documents, KT and credential handover','LinkShadow / IT Security','Partly complete','6–10 Dec vendor plan'],
 ['UAT, accepted defect closure and operational readiness','Ahmed / IT Security','Proposed','13 Dec–7 Jan'],
 ['Closure evidence, commercial / financial position, rebaseline route','Jordan / Sponsor / Finance / Compliance','Open','PSG2Dec; pack10–12Jan'],
], [735,460,205,295],y=280,h=545,size=24)
caption(s,'Maintain the Sponsor-directed daily owner/date tracker through closure. Proposed dates and individual resources require agreement.')
notes(s,'22OctoberPSGactionsremainplanconfirmationthenrebaselinesubmission. DailytrackerSponsorinstruction22October. Latestv1.1artifactexistsbutdailycadenceacrossperiodevidencenotestablished. Allnewactiontargetslabelledproposed; notpastacceptedcommitments.')

# 18: exact source change-log columns.
s=prs.slides[17]
table(s,['Change Request','Date Raised','Cost Impact (OMR)','Schedule Impact','PSG Approval','Delivery Date','CR Status'],[
 ['Approved CMF rebaseline','16 Jun2026 approval','Approved total84,053.550','16Jun→12Nov closure','CMF approved','12Nov baseline','Approved history'],
 ['Previous schedule request','22 Oct2026 PSG','No later approved cost change','December proposal','Rejected in current form','Not approved','Updated plan required'],
 ['Current schedule request','Prepared1Dec2026','No additional budget requested','+63days;14Jan closure','Pending','14Jan2027 proposed','DRAFTv0.2'],
 ['Technical change references','TBC','TBC','TBC','References TBC','TBC','Collect complete register'],
], [370,210,265,280,220,185,165],y=285,h=525,size=24)
caption(s,'Updated tracker is delivery evidence, not a baseline approval. Formal PSG plan confirmation, Sponsor endorsement and CMF approval remain pending.')
notes(s,'FormalJuneCMFapproval16June,current12Novbaseline. Prior22Octoberrequestrejectedinitscurrentform. Currentdate1Decemberpreparedfor2DecemberPSG,notalreadyapproved. Technicalchangeapprovalgeneraltracker19NovwithoutreferencesdoesnotproveaspecificPMCR. FullCRregisterstillrequired;noinventedIDs.')

# 19 and20: retain risk-log headings, font family and source columns.
for idx,rows in [(18,[
 ['Uncommitted integration capability may prevent full response acceptance','24 Nov2026','High','High','TBC','Obtain supported-now / future matrix and agreed scope disposition. Vendor / Ahmed / PM;2Dec proposed checkpoint.','Open'],
 ['Incomplete traffic / stability may weaken learning and detection validation','17 Nov /1Dec','High','High','TBC','Prove BCP and all-site feeds, throughput / DHCP-DNS, effective learning and sustained connectivity. Adil / vendor;6Dec proposed.','Open'],
]),(19,[
 ['Late defects or unavailable resources may challenge January closure','1 Dec review','Medium','High','TBC','Confirm cover; maintain daily tracker, defect gates and prompt escalation. PM / technical leads;through7Jan proposed.','Open'],
 ['Incomplete handover, commercial coverage or acceptance evidence','1 Dec review','Medium','High','TBC','Require docs, KT / training, credentials, support, finance and residual-risk decisions. PM / IT Security;10–12Jan proposed.','Open'],
])]:
    s=prs.slides[idx]
    table(s,['Risk Description','Raised On','Scope Impact','Schedule Impact','Cost Impact','Mitigation Plan','Risk Status'],rows,[420,195,135,160,125,525,135],y=310,h=485,size=24)
    caption(s,'PM risk assessment for PSG review; ratings, owners and proposed recovery dates require confirmation. Risks remain open.')
    notes(s,'Risksderivedfromlocalimplementationemailsandupdatedtracker,notformallyapprovedriskratings. CostimpactTBCratherthanassertzero. Do notcarryWaterfrontconstruction,lift,logisticsconflictorforce-majeurefacts. Phaseexitevidenceandapplicableformalrisk/scopeapprovalsneeded.')

# 21: issues retain the exact eight-column reference structure.
s=prs.slides[20]
table(s,['Issue Description','Raised On','Impact','Likelihood','Overall','Owner','Handling Plan','Target / Status'],[
 ['Approved closure missed; rebaseline pending','22 Oct /12Nov','High','Occurred','High','Jordan / Sponsor','Confirm detailed plan then complete PSG / Sponsor / CMF route','PSG2Dec / Open'],
 ['Response plugins unavailable; no delivery date','24 Nov','High','Current','High','LinkShadow / Ahmed','Written capability matrix, tests and governed scope decision','2Dec checkpoint* / Open'],
 ['BCP SPAN / full-site validation not accepted','17 Nov /1Dec','High','Current','High','Adil / LinkShadow','Confirm current feed, master visibility, throughput and stable learning','6Dec* / Open'],
 ['Plan / tracker scope and exit dates differ','1 Dec review','Medium','Current','Medium','Jordan / vendor','Reconcile SIEMN/A, integration list, milestone exits and owner fields','2Dec review* / Open'],
], [400,155,100,130,100,230,400,180],y=300,h=525,size=18)
caption(s,'*PM-proposed checkpoints. “Current / Occurred” identifies existing issues; impact assessments are for PSG review.')
notes(s,'IssueLikelihoodcolumnretainedasperexacttemplatebutfactsarecurrent,notfutureprobabilities. Currentissuedatesaresource/reviewdates,notinventedlogIDs. Noformalissueclosureinferredfrom0Blocked;newunnamedDoneappliancerownotmappedtoBCP. ScheduleRedremainsuntilapplicableformalgovernancechange.')

# 22: budget summary with source fonts, no invented spend.
s=prs.slides[21]
table(s,['Project budget position (OMR)','Capex','Opex','Total'],[
 ['CMF-approved allocation','1,702.050','82,351.500','84,053.550'],
 ['Committed','TBC','TBC','TBC'],
 ['Spent / paid','TBC','TBC','TBC'],
 ['Balance / savings','TBC','TBC','TBC'],
 ['Additional budget requested','0.000','0.000','0.000'],
], [620,350,350,375],y=300,h=500,size=24)
caption(s,'June2026 approved allocation is unchanged. Confirm commercial coverage through the proposed closure and reconcile Finance commitments / spend.',845)
notes(s,'JuneapprovedbudgetOMR84,053.550Capex1,702.050Opex82,351.500.Year1RTBOpexN/Aintheapprovedform. Noadditionrequestednotzerocostexposure. Committed/paid/savingsTBCandmustnotbederivedfromworkingLPOtotals. RemoveWaterfrontbudgetembeddedimage/data.')

# 23: singular Recommendation title preserved.
s=prs.slides[22]
textbox(s,112,340,1695,220,'Recommendation: confirm the delivery plan\nand endorse14January2027 closure',72,HEAD,True,ORANGE)
textbox(s,112,650,1695,180,'Build on61% task completion with dated validation, response testing, UAT and stabilisation gates.\nKeep the vendor’s10December target separate from the proposed bank closure.',36)
notes(s,'Recommendationisrequestednotdecision. PMproposal14Jan9weekextensionvsapproved12Nov. ActualoriginalstartdayTBC;bankkickoff7July. MissingpluginfeatureETAsremainuncommittedandarenotassumedcoveredbyschedulebuffer.')

# 24: exact source heading and one-column approval-table format.
s=prs.slides[23]
table(s,['Recommendations and Approvals'],[[
 '1. Confirm the detailed plan, full tracker, technical owners and acceptance criteria.\n\n2. Agree the integration capability / response acceptance approach, including the SIEM scope treatment.\n\n3. Endorse proposed14January2027 project closure for Sponsor approval and onward CMF consideration; no additional budget requested.\n\n4. Confirm UAT, stabilisation and closure-evidence responsibilities and proposed dates.'
]], [1695],y=300,h=520,size=24)
caption(s,'Approvals are requested for the2December meeting. Approved closure remains12November2026 and Schedule RAG remains Red pending formal decisions.')
notes(s,'Prior22OctoberPSGrequiresupdatedplanconfirmedbeforeseparaterebaselinesubmission. Rebaselineformtemplateprerequisites:formalPSGapproval/minutesorSponsorwrittenapprovalandSponsorapprovalofcompletedformbeforeCMF. Noapprovaldates/signaturesprefilled;maintaincurrentbaselineuntilformalapproval.')

# 25 retains the supplied Thank you object, including Arabic typography.
s=prs.slides[24]
textbox(s,165,380,1480,170,'NDR & Brand Protection\n2 December2026 — Project Steering Group',36)
notes(s,'PreparedforreviewusingcorrectedWaterfrontreferenceandupdated1Decemberv1.1tracker. Noexternalresearch/uploadoremailsending. Newdeckv0.2supersedespriorv0.1forcurrentPSGpreparation;oldsourcesanddeliverablesretained.')

# Clean spacing, add unobtrusive internal footer and remove orphaned source objects.
source_notes={
1:'Corrected reference: Waterfront Project PSG Meeting_14_07_26.pptx. The project cover name and date are updated; category titles, repeats, order, original title objects, masters and theme are retained. Font settings match: Calibri titles and Helvetica Neue body text. All25 slides are visible. This is DRAFTv0.2 for the forthcoming2December PSG.',
2:'The exact reference category titles are retained. Shipment Schedule presents appliance logistics evidence; Movement Readiness, IT Migration and Movement Plan present the NDR transition into operations. Office relocation and Waterfront project facts do not apply.',
3:'Sources: updated1December tracker v1.1;22October PSG; JuneCMF approval. Schedule Red and approved12November closure remain current. Cost/Scope Green are the last confirmed historical ratings, not new approvals. Bank PSG kickoff7July2026 is separate from December2025 initiation and vendor7October start. Ahmed is Technical Lead; Adil is Network Lead. Proposed14January closure requires formal approval.',
4:'Source: LinkShadow NDR Project Tracker_1Dec26_v1.1.pdf, summary.31Done+12In Progress+8Not Started=51;61% is31/51 rounded. TwoSIEM N/A rows are excluded. ZeroBlocked does not resolve open technical issues. Vendor reported all sensors integrated17November with noBCP SPAN traffic observed. Progress is distinct from signed technical acceptance.',
5:'Exactly three statuses changed from the preceding tracker: unnamed sensor row planned5November moved In Progress toDone; analyst/administrator accounts and anomaly whitelisting moved Not Started toDone. All three actual completion dates are blank. Do not infer the sensor site or treat5November as an actual date. Other dates and statuses are unchanged.',
6:'Sources: latest tracker v1.1 and revised project plan pp10–11. All target dates are unchanged. Plan milestone summaries M2/M3/M4 precede phase completion windows; M5 summary19November precedes response tests through9December. Use full phase windows and seek corrected actual exit dates. Three appliance validation rows remain In Progress; the oneDone sensor is unnamed. SIEMN/A requires scope reconciliation.',
7:'Vendor target:10December. PM proposals:UAT13–17December; conditional operational acceptance/go-live17December; stabilisation20December–7January; closure pack10–12January; formal closure14January. These are review proposals, not supplier commitments or approvals.14January is63calendar days after approved12November. Uncommitted plugin releases are not guaranteed by the buffer.',
8:'Sources: updated tracker and implementation emails17/24/30November. SangforEDR/FortiMail plugins were unavailable24November with no delivery date. Obtain currently supported detection/enrichment/response matrix and tests. Formal training dates remainTBC;9–10December is the knowledge-transfer/handover window. Learning/restart window needs stable traffic evidence.',
9:'Shipment Schedule title retained exactly. No new shipment ETA or delivery receipt date is supplied by the tracker. Local emails reportBCP powered/cabled11November, reachable/licensed16November, all sensors integrated17November, and noBCP SPAN traffic then. NewHO/DR reports are dated16–17November. These are delivery/deployment reports, not complete site acceptance.',
10:'Operational transition readiness. Proposed Network/vendor/IT Security owner routes require confirmation. Ahmed is Technical Lead and Adil is Network Lead. Current tracker response-test target is9December. KT/handover is9–10December; formal training date remainsTBC. Customer-owned credential transfer and removal of implementation access are separate from creation of user accounts.',
11:'Positive delivery position from latest tracker:31of51 tasksDone,61%. Core identity,SMTP,dashboards andAzure reported complete. Accounts and whitelisting nowDone without actual dates. Vendor targets10December. Final full-site validation, response integration, UAT and handover remain open.',
12:'Rollback plan is dated27October with a blank approval block. Revised plan identifiesAhmed/Adil but rollback contact fields repeatJordan; confirm site-specific contacts, approved changes and test/rollback methods. No threshold, response permission or rollback approval is inferred. IT Security owns1LoD implementation and acceptance; Information Security provides2LoD independent assurance.',
13:'Tracker windows: tuning6–8December; response tests through9December; handover9–10December. PM-proposed bankUAT13–17December and conditional operational acceptance17December require satisfactory capability, site readiness and test evidence. Only noncritical accepted defects may enter stabilisation. No office or staff movement is being proposed.',
14:'Role routes follow project rules and revised plan. Post10December windows are PM proposals. Confirm resources and commercial support coverage. Stabilisation20December–7January; closure pack10–12January; formal closure14January, subject to approvals. Retain Brand Protection administration/Compliance and financial evidence requirements.',
15:'Planning matrix for vendor and bank transition gates. Symbols show planned windows rather than completed milestones. Current approved closure remains12November. Vendor10December and proposed14January bank closure are distinct. All intermediate PM dates require owner agreement.',
16:'Acceptance gates from vendor plan pp16–17 and governance records: technical validation, functional/response tests, UAT/defects, KT/training, as-builts, guides, customer-owned credentials, support/reaccess procedure, accepted residual risks and signed acceptance. Brand Protection is live; Compliance validation/IBRR gap closure remains unconfirmed.',
17:'Existing22October PSG actions: obtain/circulate confirmed plan, then resubmit rebaseline. Sponsor separately directed a daily owner/date tracker through closure. Latest artifact exists; daily provision across the period is not established. Newly proposed targets and resources are not treated as existing commitments.',
18:'JuneCMF approval16June established approved12November closure andOMR84,053.550 budget.22October PSG rejected the prior request in its current form. Current schedule-only request was prepared1December for2December review. No additional budget requested, approvals pending. Complete technical change register/references remainTBC.',
19:'PM risk assessment for PSG review, based on24November plugin limitation and outstanding traffic validation. No official risk-log IDs or approved ratings are invented. Cost exposure remainsTBC. Proposed2/6December checkpoints need agreement. Do not infer no issues from zeroBlocked.',
20:'PM risk assessment for PSG review. Confirm delivery cover, commercial support, test/defect gates and closure evidence. No additional budget requested does not establish zero financial exposure. Proposed stabilisation and closure windows remain conditional.',
21:'Current issues, not future likelihood forecasts. The template Likelihood column is retained with Current/Occurred descriptors. Source/report dates are shown; issue-log IDs and formal ratings remainTBC. NoBCP traffic acceptance is inferred from the unnamed sensorDone row. Formal baseline remains12November with ScheduleRed.',
22:'Source: June approved request paired with16JuneCMF approval. CapexOMR1,702.050; OpexOMR82,351.500; totalOMR84,053.550. Committed, paid and savings figures remainTBC. Year1RTB Opex wasN/A. Confirm commercial coverage through proposed closure; no new budget authority is created.',
23:'Recommendation for discussion only: confirm an executable plan and endorse the proposed14January schedule rebaseline. The63-day extension does not waive scope or guarantee uncommitted feature delivery. Initial exact commencement day remainsTBC; evidenced bankPSG kickoff is7July2026.',
24:'Required route: confirm updated detailed plan, record formal PSG rebaseline decision, obtain Sponsor approval of completed form, then submit toCMF. No approval dates or signatures are prefilled. This presentation and the rebaseline remain drafts; the approved baseline changes only through the formal governance process.',
25:'Prepared for2December PSG using the corrected reference and latest1Decemberv1.1 tracker. EditablePPTX and matchingPDF reviewed locally. Priorv0.1 deliverables are retained;v0.2 is the current review pack. No external project research/upload or email sending.',
}
for i,s in enumerate(prs.slides,1):
    for sh in s.shapes:
        frames=[sh.text_frame] if sh.has_text_frame else ([c.text_frame for row in sh.table.rows for c in row.cells] if sh.has_table else [])
        for tf in frames:
            for p in tf.paragraphs:
                for r in p.runs:
                    tx=r.text
                    months=r'January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|Jun|Jul|Aug|Sep|Oct|Nov|Dec'
                    tx=re.sub(r'(?<=[A-Za-z:])(?=\d{1,2}\s*(?:'+months+r'))',' ',tx)
                    tx=re.sub(r'(\d)('+months+r')',r'\1 \2',tx)
                    tx=re.sub(r'(?<=[;,:])(?=[A-Za-z0-9])',' ',tx)
                    tx=re.sub(r'(?<=[A-Za-z:])(?=\d{1,2}\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))',' ',tx)
                    tx=re.sub(r'(\d)(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)(?![a-z])',r'\1 \2',tx)
                    tx=re.sub(r'(?<=[A-Za-z])(?=20\d{2})',' ',tx);tx=re.sub(r'(?<=20\d{2})(?=[A-Za-z])',' ',tx)
                    tx=re.sub(r'(?<=[A-Za-z])(?=\d{1,2}(?:of|days))',' ',tx);tx=tx.replace('31 of51','31 of 51').replace('61%','61%')
                    for a,b in {'+3':'+ 3','1Done':'1 Done','3In':'3 In','SIEMTBC':'SIEM TBC','SIEMN/A':'SIEM N/A','AzureDone':'Azure Done','actualAD':'actual AD','ActualAD':'Actual AD','SMTP3':'SMTP 3','total84':'total 84','Prepared1':'Prepared 1','DRAFTv':'DRAFT v','+63days':'+63 days','on61%':'on 61%'}.items():tx=tx.replace(a,b)
                    tx=tx.replace('→',' → ');r.text=tx
    nt=source_notes[i]
    nt=re.sub(r'(\d)(January|February|March|April|May|June|July|August|September|October|November|December|Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)',r'\1 \2',nt)
    nt=re.sub(r'(?<=[A-Za-z:])(?=\d{1,2}\s*(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec))',' ',nt)
    notes(s,nt)
    foot(s,i)
    used={v for el in s.element.iter() for k,v in el.attrib.items() if k.startswith('{http://schemas.openxmlformats.org/officeDocument/2006/relationships}')}
    for rid,rel in list(s.part.rels.items()):
        if rid not in used and not rel.reltype.endswith(('/slideLayout','/notesSlide')):s.part.drop_rel(rid)

assert len(prs.slides)==25
for i,s in enumerate(prs.slides):
    if 2<=i<=23:assert next(sh.text for sh in s.shapes if sh.shape_id==8)==titles[i]
prs.core_properties.title='NDR & Brand Protection — PSG Meeting,2December2026'
prs.core_properties.subject='OIB Internal — 61% supplier task progress and proposed14January2027 closure'
prs.core_properties.author='Jordan Arthur';prs.core_properties.keywords='OIB Internal; DRAFT v0.2; Waterfront reference; updated tracker v1.1'
prs.save(DEST)
(WORK/'waterfront_title_manifest.json').write_text(json.dumps(titles,ensure_ascii=False,indent=2),encoding='utf-8')
print(DEST)
