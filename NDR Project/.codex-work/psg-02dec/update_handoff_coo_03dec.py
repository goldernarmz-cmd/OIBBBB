from pathlib import Path
import re

ROOT=Path(r'D:\VS\NDR Project')
live=ROOT/'PROJECT-HANDOFF.md'
t=live.read_text(encoding='utf-8')
assert '**Version:** 1.18' in t
t=t.replace('**Version:** 1.18 | **Maintained:** 1 December 2026, Asia/Muscat','**Version:** 1.19 | **Maintained:** 3 December 2026, Asia/Muscat',1)
t=t.replace('**Next PSG:** 2 December 2026, requested by Jordan; meeting time/location and decisions not yet recorded.','**Next PSG:** Deferred to next week, as advised by Jordan on 3 December, because of PSG member availability. The planned 2 December meeting did not proceed; exact rescheduled date/time/location are TBC. No rebaseline approval reported. [S48]',1)
t=t.replace('**Latest supporting evidence:** Jordan\'s edited presentation','**Latest supporting evidence:** Jordan’s 3 December confirmation of the PSG postponement [S48]. Latest delivery evidence remains Jordan\'s edited presentation',1)
t=t.replace('**Immediate priorities for the 2 December PSG:**','**Immediate priorities before the rescheduled PSG:**',1)
t=t.replace('1. Review the updated **16-slide v1.1 presentation** [S47], preserving Jordan\'s selected slides and latest milestone updates.','1. Confirm the rescheduled meeting date/time. The **16-slide v1.1 presentation** [S47] is still dated 2 December; refresh its meeting dates once the new date is confirmed, preserving Jordan\'s selected slides and milestone updates.',1)
t=t.replace('2. Use **2 December** for initial PSG/plan-capability confirmation, **3 December** for the written integration capability matrix (LinkShadow/Ahmed), and **6 December** for the risk-resolution checkpoint. These are proposed gates, not proven vendor commitments.','2. The initial PSG/plan-capability gate moves to the rescheduled meeting (date TBC). The earlier **3 December** capability-matrix and **6 December** risk-resolution dates remain technical planning proposals with completion unconfirmed; postponement does not prove a new vendor commitment or automatically revise them.',1)
t=t.replace('**Governing baseline:** approved closure remains **12 November 2026**; **Schedule Red** remains the PSG decision of 22 October.','**Governing baseline:** approved closure remains **12 November 2026**; **Schedule Red** remains the PSG decision of 22 October. The planned 2 December PSG was postponed to next week; the 14 January rebaseline remains proposed, with approval pending. [S48]',1)
t=t.replace('Proposed PSG review 2 December; corrected milestones','PSG review deferred to next week (exact date TBC); corrected milestones',1)
t=t.replace('PSG planned 2 December; Sponsor approval of completed/refreshed form and CMF decision remain separate.','The planned 2 December PSG was postponed to next week, exact date TBC; Sponsor approval of the completed/refreshed form and CMF decision remain separate. [S48]',1)
t=t.replace('Initial PSG/capability confirmation 2 December; matrix 3 December (LinkShadow/Ahmed); integration-risk checkpoint 6 December — proposed gates.','Initial PSG/capability confirmation deferred to the rescheduled meeting (date TBC). Matrix 3 December and integration-risk checkpoint 6 December remain earlier proposed technical gates, completion unconfirmed. [S48]',1)
event='| 2 December planned meeting; confirmation received 3 December | Jordan confirmed that the PSG meeting had to be postponed to next week because of member availability. Exact rescheduled date/time/location were not supplied. | User-confirmed postponement; no meeting decision or rebaseline approval inferred. Proposed 14 January closure and vendor 10 December target remain distinct and subject to review. [S48] |\n'
anchor='Earlier 1 December 55%/v0.1 history remains in v1.14;'
assert anchor in t
t=t.replace('\n\n'+anchor,'\n'+event+'\n'+anchor,1)
source='| S48 | Jordan’s 3 December 2026 reply in this conversation — planned 2 December PSG postponed to next week because of PSG member availability; exact new meeting date/time/location TBC. No rebaseline approval reported. COO update prepared in chat using the supplied prior-month style; sending is not evidenced. |\n'
anchor='Local working extracts/audits are under'
t=t.replace('\n\n'+anchor,'\n'+source+'\n'+anchor,1)
t=t[:t.index('**Latest checkpoint:**')]+('**Latest checkpoint:** v1.19 records Jordan’s 3 December confirmation that the planned 2 December PSG was postponed to next week because of member availability; exact date/time/location remain TBC. Latest formal meeting record remains 22 October, approved closure remains 12 November and Schedule Red is unchanged. Proposed 14 January 2027 closure is pending approval. A concise COO update is prepared in chat using the supplied prior-month style, distinguishing the completed PM-reported deployment/traffic milestones, 61% supplier task metric and outstanding integration/tuning/acceptance gates. No new technical completion or vendor dates are inferred from elapsed time. Presentation v1.1 and Word rebaseline v0.2 are unchanged; refresh meeting dates and latest supporting references before circulation/submission as needed. Live handoff and immutable snapshot saved: `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_03Dec2026_v1.19.md`.\n')
snapshot=ROOT/'NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_03Dec2026_v1.19.md'
assert not snapshot.exists()
with snapshot.open('x',encoding='utf-8',newline='\n') as f:f.write(t)
live.write_text(t,encoding='utf-8',newline='\n')
assert snapshot.read_bytes()==live.read_bytes()
print('Saved live handoff v1.19 and',snapshot)
