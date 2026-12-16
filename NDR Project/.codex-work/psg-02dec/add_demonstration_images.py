from pathlib import Path
from pptx import Presentation
from pptx.util import Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from PIL import Image
import hashlib, json

ROOT=Path(r'D:\VS\NDR Project')
folder=ROOT/'NDR and Brand Protection/MoM/PSG'
source=folder/'NDR_Brand_Protection_PSG_Update_02Dec2026_v1.0.pptx'
dest=folder/'NDR_Brand_Protection_PSG_Update_02Dec2026_v1.1.pptx'
images=ROOT/'NDR and Brand Protection/Meeting Docs'
prs=Presentation(source)
slide=prs.slides[5]
assert any(sh.has_text_frame and sh.text.strip()=='Product Demonstrations' for sh in slide.shapes)
assert not any(sh.shape_type==13 and sh.top>Pt(250) for sh in slide.shapes)
width=817.5
left=(prs.slide_width/Pt(1)-1695)/2
centre_y=650
manifest=[]
for i,(filename,label) in enumerate([
    ('Brand Protection Proof.png','Brand Protection — SOCRadar'),
    ('NDR Proof.png','NDR — LinkShadow'),
]):
    p=images/filename
    with Image.open(p)as im:w,h=im.size
    height=width*h/w
    x=left+i*(width+60)
    y=centre_y-height/2
    pic=slide.shapes.add_picture(str(p),Pt(x),Pt(y),width=Pt(width),height=Pt(height))
    pic.name=label
    pic._element.nvPicPr.cNvPr.set('descr',f'User-supplied product dashboard screenshot: {filename}')
    pic.line.color.rgb=RGBColor.from_string('CDD5D9')
    pic.line.width=Pt(1)
    box=slide.shapes.add_textbox(Pt(x),Pt(350),Pt(width),Pt(60))
    box.name=label+' caption'
    tf=box.text_frame;tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=Pt(0)
    par=tf.paragraphs[0];par.text=label;par.alignment=PP_ALIGN.CENTER
    for r in par.runs:
        r.font.name='Helvetica Neue';r.font.size=Pt(32);r.font.bold=True;r.font.color.rgb=RGBColor.from_string('003C4C')
    manifest.append({'filename':filename,'label':label,'x_pt':x,'y_pt':y,'w_pt':width,'h_pt':height,'sha256':hashlib.sha256(p.read_bytes()).hexdigest()})
slide.notes_slide.notes_text_frame.text=(
    'OIB Internal. Product Demonstrations: user-supplied Brand Protection Proof.png and NDR Proof.png '
    'from NDR and Brand Protection/Meeting Docs, added on 1 December 2026. '
    'The original images are embedded without cropping or pixel edits, at equal width with their aspect ratios preserved. '
    'Captions identify SOCRadar and LinkShadow. Image inclusion does not record a completed demonstration, '
    'test result, technical acceptance or approval.'
)
prs.core_properties.version='1.1'
prs.core_properties.keywords='OIB Internal; PSG; 2 December 2026; version 1.1'
prs.save(dest)
(ROOT/'.codex-work/psg-02dec/demo_image_layout.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding='utf-8')
print(dest)
