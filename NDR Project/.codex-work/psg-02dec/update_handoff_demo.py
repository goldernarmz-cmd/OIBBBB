from pathlib import Path

ROOT=Path(r'D:\VS\NDR Project')
live=ROOT/'PROJECT-HANDOFF.md'
t=live.read_text(encoding='utf-8')
assert '**Version:** 1.17' in t
t=t.replace('**Version:** 1.17','**Version:** 1.18',1)
t=t.replace('Review the cleaned **16-slide v1.0 presentation** [S44]','Review the updated **16-slide v1.1 presentation** [S47]',1)
t=t.replace('Draft labels are removed and the modified footer is standardised/pages renumbered 1–16; local visual, footer, content and package QA is complete.','The Product Demonstrations slide now includes both supplied dashboard screenshots, centred side by side with preserved aspect ratios [S45–S47]. Draft labels remain removed and the modified footer/pages 1–16 are preserved; local visual, content and package QA is complete.',1)
t=t.replace('cleaned user-selected 16-slide v1.0 presentation available and checked.','user-selected 16-slide v1.1 presentation, including both Product Demonstrations images, available and checked [S47].',1)
history='| 1 December, demonstration images | At Jordan’s request, inserted the supplied Brand Protection and NDR dashboard PNGs into slide 6, centred side by side with product captions. Saved presentation/PDF v1.1; retained 16 slides, existing content, fonts and footers, and preserved v1.0/source PNGs. | Document update only; image inclusion does not establish a completed demonstration, test, acceptance or approval. [S45–S47] |\n'
anchor='Earlier 1 December 55%/v0.1 history remains in v1.14;'
assert anchor in t
t=t.replace(anchor,history+'\n'+anchor,1)
# Keep the new event within the existing history table, above its closing blank line.
t=t.replace('\n\n'+history,'\n'+history,1)
anchor='Local working extracts/audits are under'
new_sources=(
'| S45 | Jordan’s 1 December request in this conversation — add both Meeting Docs images, nicely centred, to the existing Product Demonstrations slide. |\n'
'| S46 | `NDR and Brand Protection/Meeting Docs/Brand Protection Proof.png` and `NDR and Brand Protection/Meeting Docs/NDR Proof.png` — user-supplied SOCRadar and LinkShadow dashboard screenshots; original files preserved. No new formal acceptance or event date inferred. |\n'
'| S47 | `NDR and Brand Protection/MoM/PSG/NDR_Brand_Protection_PSG_Update_02Dec2026_v1.1.pptx` and same-name PDF — current 16-slide presentation. Slide 6 contains both original image bytes at equal width, centred as a pair and vertically aligned, with aspect ratios preserved and no cropping. Product captions use the existing typography. Other slide XML and footers remain unchanged from v1.0. Locally rendered and visually checked; PDF has 16 pages and no Draft references. v1.0 preserved. |\n'
)
assert anchor in t
t=t.replace('\n\n'+anchor,'\n'+new_sources+'\n'+anchor,1)
checkpoint='**Latest checkpoint:**'
before=t[:t.index(checkpoint)]
t=before+('**Latest checkpoint:** v1.18 adds the two supplied Meeting Docs dashboard images to the existing Product Demonstrations slide in presentation v1.1 and matching PDF. Both images are centred side by side, undistorted and labelled; the 16-slide selection, other slide content and consistent footers/pages remain unchanged. Original images and presentation v1.0 are preserved. Latest PSG remains 22 October; current project milestones, 61% supplier metric, budget reconciliation and pending schedule-only 14 January request remain as recorded above. Word rebaseline v0.2 remains unchanged. Next: record PSG outcomes and reconcile supporting status/finance evidence before Sponsor/CMF submission. Live handoff and immutable snapshot saved; snapshot: `NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_01Dec2026_v1.18.md`.\n')
snapshot=ROOT/'NDR and Brand Protection/Project Updates/NDR_Brand_Protection_Handoff_01Dec2026_v1.18.md'
assert not snapshot.exists()
with snapshot.open('x',encoding='utf-8',newline='\n')as f:f.write(t)
live.write_text(t,encoding='utf-8',newline='\n')
assert snapshot.read_bytes()==live.read_bytes()
print('Saved live handoff v1.18 and',snapshot)
