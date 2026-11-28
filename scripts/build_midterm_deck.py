#!/usr/bin/env python3
"""Build editable slides + a matching PDF from public presentation inputs.

Presentation-only dependencies: python-pptx, reportlab, Pillow, PyMuPDF.
No application credentials, database mutation, model calls, or source requests.
Input notes and public demo metadata live in ignored data/presentation/.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Pt
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import ImageReader

ROOT = Path(__file__).resolve().parents[1]
W, H = 960, 540
C = dict(paper='F6F5F0', white='FFFEFA', ink='203344', navy='152A3C',
         green='28564D', teal='46746A', gold='AE8B4F', muted='69777D',
         border='DCDDD6', pale='E8EDE7', code='142632', light='D6E2DE',
         codegreen='ADD7C0', codegold='E9C687', red='9F5543')
FONT_DIR = Path('/System/Library/Fonts/Supplemental')
FONTS = {
    'body': ('Arial', 'Arial.ttf'),
    'bold': ('Arial', 'Arial Bold.ttf'),
    'serif': ('Georgia', 'Georgia.ttf'),
    'mono': ('Courier New', 'Courier New.ttf'),
}


def color(value):
    return C.get(value, value)


class Deck:
    """One layout description renders both editable PowerPoint and vector PDF."""

    def __init__(self, directory, notes):
        self.directory, self.notes = directory, notes
        directory.mkdir(parents=True, exist_ok=True)
        self.prs = Presentation()
        self.prs.slide_width, self.prs.slide_height = Pt(W), Pt(H)
        self.prs.core_properties.title = 'Casework — Demo 1'
        self.prs.core_properties.subject = 'Midpoint prototype presentation'
        self.prs.core_properties.author = 'Yinuo Zhao'
        self.prs.core_properties.keywords = 'Casework, legal research, midpoint, prototype'
        self.pdf = canvas.Canvas(str(directory/'Casework_Demo_1.pdf'), pagesize=(W, H))
        self.pdf.setTitle('Casework — Demo 1 / Work in progress')
        self.pdf.setAuthor('Yinuo Zhao')
        self.bounds = []
        for key, (_, filename) in FONTS.items():
            pdfmetrics.registerFont(TTFont(key, str(FONT_DIR/filename)))

    def check(self, x, y, w, h):
        assert x >= -0.1 and y >= -0.1 and x+w <= W+0.1 and y+h <= H+0.1, (x,y,w,h)
        self.bounds.append((len(self.prs.slides), x, y, w, h))

    def rect(self, x, y, w, h, fill='white', stroke=None, radius=0, link=None):
        self.check(x,y,w,h)
        shape = self.slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if radius else MSO_SHAPE.RECTANGLE,
                                            Pt(x),Pt(y),Pt(w),Pt(h))
        shape.fill.solid(); shape.fill.fore_color.rgb = RGBColor.from_string(color(fill))
        if stroke:
            shape.line.color.rgb = RGBColor.from_string(color(stroke)); shape.line.width = Pt(.8)
        else:
            shape.line.fill.background()
        if radius:
            try: shape.adjustments[0] = .10
            except (AttributeError, IndexError): pass
        self.pdf.setFillColor(HexColor('#'+color(fill)))
        self.pdf.setStrokeColor(HexColor('#'+color(stroke or fill)))
        self.pdf.setLineWidth(.8)
        if radius: self.pdf.roundRect(x,H-y-h,w,h,radius,stroke=bool(stroke),fill=1)
        else: self.pdf.rect(x,H-y-h,w,h,stroke=bool(stroke),fill=1)
        if link:
            shape.click_action.hyperlink.address = link
            self.pdf.linkURL(link,(x,H-y-h,x+w,H-y),relative=0)
        return shape

    def line(self,x1,y1,x2,y2,stroke='border',width=1,dash=False,arrow=False):
        from pptx.enum.shapes import MSO_CONNECTOR
        from pptx.enum.dml import MSO_LINE_DASH_STYLE
        from pptx.oxml.xmlchemy import OxmlElement
        shape=self.slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,Pt(x1),Pt(y1),Pt(x2),Pt(y2))
        shape.line.color.rgb=RGBColor.from_string(color(stroke));shape.line.width=Pt(width)
        if dash: shape.line.dash_style=MSO_LINE_DASH_STYLE.DASH
        if arrow:
            end=OxmlElement('a:tailEnd');end.set('type','triangle');shape.line._get_or_add_ln().append(end)
        self.pdf.setStrokeColor(HexColor('#'+color(stroke)));self.pdf.setLineWidth(width)
        self.pdf.setDash(4,3) if dash else self.pdf.setDash()
        self.pdf.line(x1,H-y1,x2,H-y2)
        self.pdf.setDash()
        if arrow:
            import math
            a=math.atan2(y2-y1,x2-x1); size=6
            p=self.pdf.beginPath();p.moveTo(x2,H-y2)
            p.lineTo(x2-size*math.cos(a-.45),H-(y2-size*math.sin(a-.45)))
            p.lineTo(x2-size*math.cos(a+.45),H-(y2-size*math.sin(a+.45)))
            p.close(); self.pdf.setFillColor(HexColor('#'+color(stroke)));self.pdf.drawPath(p,fill=1,stroke=0)

    def picture(self, path, x, y, width, link=None):
        """Place an original image without cropping or changing its proportions."""
        reader = ImageReader(str(path))
        image_width, image_height = reader.getSize()
        height = width * image_height / image_width
        self.check(x, y, width, height)
        shape = self.slide.shapes.add_picture(str(path), Pt(x), Pt(y), width=Pt(width))
        self.pdf.drawImage(reader, x, H-y-height, width=width, height=height, mask='auto')
        if link:
            shape.click_action.hyperlink.address = link
            self.pdf.linkURL(link, (x, H-y-height, x+width, H-y), relative=0)
        return height

    def txt(self, value,x,y,w,size=18,font='body',fill='ink',leading=None,link=None):
        leading=leading or size*1.25
        lines=[]
        for para in str(value).split('\n'):
            line=''
            for word in para.split(' '):
                next_line=(line+' '+word).strip() if line else word
                if line and pdfmetrics.stringWidth(next_line,font,size)>w:
                    lines.append(line);line=word
                else:line=next_line
            lines.append(line)
        self.check(x,y,w,len(lines)*leading)
        for i,line in enumerate(lines):
            assert pdfmetrics.stringWidth(line,font,size)<=w+.5, (line,w,size)
            tf=self.slide.shapes.add_textbox(Pt(x),Pt(y+i*leading),Pt(w),Pt(leading+3)).text_frame
            tf.clear();tf.word_wrap=False
            tf.margin_top=tf.margin_bottom=tf.margin_left=tf.margin_right=0
            p=tf.paragraphs[0];p.space_before=p.space_after=Pt(0)
            p.line_spacing=1.0
            r=p.add_run();r.text=line;r.font.name=FONTS[font][0];r.font.size=Pt(size)
            r.font.bold=font=='bold';r.font.color.rgb=RGBColor.from_string(color(fill))
            if link:r.hyperlink.address=link
            self.pdf.setFont(font,size);self.pdf.setFillColor(HexColor('#'+color(fill)))
            self.pdf.drawString(x,H-(y+i*leading)-size*.91,line)
            if link:self.pdf.linkURL(link,(x,H-y-i*leading-leading,x+w,H-y-i*leading),relative=0)
        return y+len(lines)*leading

    def rich_code(self, lines,x,y,w,size=13,leading=22):
        pattern=r"('(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\"|\b(?:if|else|for|in|raise|None|False|True|return)\b)"
        for i,line in enumerate(lines):
            assert pdfmetrics.stringWidth(line,'mono',size)<=w, ('Code too wide',line)
            tx=x
            for token in re.split(pattern,line):
                if not token:continue
                width=pdfmetrics.stringWidth(token,'mono',size)
                shade='codegold' if token.startswith(("'",'"')) else 'codegreen' if re.fullmatch(r'if|else|for|in|raise|None|False|True|return',token) else 'light'
                # Preserve indentation/spacing: txt's normal word wrapper is not used here.
                box=self.slide.shapes.add_textbox(Pt(tx),Pt(y+i*leading),Pt(width+2),Pt(leading)).text_frame
                box.margin_top=box.margin_bottom=box.margin_left=box.margin_right=0;box.word_wrap=False
                p=box.paragraphs[0];p.space_after=Pt(0);p.line_spacing=1
                run=p.add_run();run.text=token;run.font.name='Courier New';run.font.size=Pt(size)
                run.font.color.rgb=RGBColor.from_string(color(shade))
                self.pdf.setFont('mono',size);self.pdf.setFillColor(HexColor('#'+color(shade)))
                self.pdf.drawString(tx,H-(y+i*leading)-size*.91,token)
                tx+=width

    def new(self,index,dark=False):
        if index>1:self.pdf.showPage()
        self.slide=self.prs.slides.add_slide(self.prs.slide_layouts[6])
        note=self.notes[index-1]
        self.slide.notes_slide.notes_text_frame.text=note['notes']
        self.rect(0,0,W,H,fill='navy' if dark else 'paper')
        self.txt('CASEWORK',44,25,170,11,'bold','light' if dark else 'green')
        self.txt(note['section'].upper(),650,25,266,10,'body','light' if dark else 'muted')
        self.line(44,506,916,506,stroke='teal' if dark else 'border',width=.7)
        self.txt('DEMO 1  /  WORK IN PROGRESS',44,517,400,9,'body','light' if dark else 'muted')
        self.txt(note['timing'],702,517,145,9,'body','light' if dark else 'muted')
        self.txt(f'{index:02d} / 08',873,517,65,9,'body','light' if dark else 'muted')

    def title(self,kicker,title,subtitle=None):
        self.txt(kicker.upper(),44,67,850,10,'bold','gold')
        self.txt(title,44,90,880,35,'serif','ink',leading=42)
        if subtitle:self.txt(subtitle,46,141,860,15,'body','muted')

    def pill(self,label,x,y,w,fill='pale',text='green'):
        self.rect(x,y,w,26,fill=fill,radius=4)
        self.txt(label,x+11,y+6,w-20,10,'bold',text)

    def save(self):
        self.prs.save(self.directory/'Casework_Demo_1.pptx');self.pdf.save()
        (self.directory/'layout_audit.json').write_text(json.dumps({'slides':8,'elements_checked':len(self.bounds),'width':W,'height':H},indent=2))


def build(directory):
    notes=json.loads((directory/'deck_notes.json').read_text())
    if isinstance(notes,dict):notes=notes.get('slides',notes.get('notes'))
    evidence=json.loads((directory/'demo_evidence.json').read_text())
    assert len(notes)==8 and sum(item['seconds'] for item in notes)==250
    d=Deck(directory,notes)

    # 01 — Introduction. Typography and a small evidence-paper motif, not a fake UI.
    d.new(1,True)
    d.pill('INDIVIDUAL TERM PROJECT',44,92,194,'green','light')
    d.txt('Casework',40,147,630,86,'serif','white',leading=100)
    d.txt('Case research, with evidence\nclose at hand.',46,269,590,29,'serif','light',leading=38)
    d.txt('Yinuo Zhao',46,409,400,19,'bold','white')
    d.txt('An incomplete prototype for lawyers',46,440,490,15,'body','light')
    for j,(xx,yy) in enumerate([(727,133),(707,153),(687,173)]):
        d.rect(xx,yy,174,219,'green' if j<2 else 'white',stroke='teal',radius=3)
    d.txt('SOURCE',707,194,130,10,'bold','gold')
    for n,ln in enumerate([114,126,93,126,108]):d.line(707,235+n*20,707+ln,235+n*20,'border',2)
    d.rect(703,260,132,28,'pale')
    d.line(711,272,824,272,'green',2)
    d.txt('Inspect. Compare. Save.',681,418,235,13,'body','light')

    # 02 — Problem and opportunity.
    d.new(2)
    d.title('The problem','Finding a case is only the start.','Lawyers still need to establish why it matters to the question at hand.')
    columns=[(44,'01','Discover','Find candidate cases\nwithin a chosen scope.'),
             (344,'02','Inspect','Read the relevant passage\nand compare the facts.'),
             (644,'03','Decide','Keep useful cases, including\nones that challenge a position.')]
    for x,num,head,body in columns:
        d.line(x,199,x+270,199,'gold',2)
        d.txt(num,x,218,70,34,'serif','gold')
        d.txt(head,x,273,270,26,'serif')
        d.txt(body,x,319,270,17,leading=25)
    d.rect(44,416,872,66,'green',radius=3)
    d.txt('ONE REVIEWABLE WORKSPACE',61,430,255,10,'bold','light')
    d.txt('Search   →   evidence   →   feedback   →   saved collection',322,438,578,16,'body','white')

    # 03 — The architecture is the visual; boundaries show real data flows.
    d.new(3)
    d.title('Technology','Local workspace. Connected research.','React + TypeScript  ·  Python + FastAPI  ·  SQLite  ·  GPT-4.1 mini')
    d.rect(44,188,542,266,'white',stroke='border',radius=4)
    d.txt('ON THE USER’S DEVICE',61,204,350,10,'bold','green')
    d.rect(63,242,170,72,'pale',radius=3)
    d.txt('Browser interface',76,257,148,16,'bold')
    d.txt('React / TypeScript / Vite',76,284,150,10,'body','muted')
    d.rect(289,242,278,72,'navy',radius=3)
    d.txt('Research backend',306,254,240,19,'bold','white')
    d.txt('FastAPI + custom agent loop',306,284,244,12,'body','light')
    d.line(235,278,281,278,'green',2,arrow=True)
    d.rect(289,357,278,67,'pale',radius=3)
    d.txt('SQLite',306,368,240,18,'bold')
    d.txt('Matters · rounds · feedback · saved cases',306,395,247,10,'body','muted')
    d.line(425,315,425,349,'green',2,arrow=True)
    d.txt('API credentials stay\nin the backend.',65,365,185,14,'body','muted',leading=21)
    d.line(617,190,617,451,'border',1,dash=True)
    d.txt('EXTERNAL SERVICES',651,204,265,10,'bold','gold')
    d.rect(651,241,265,79,'white',stroke='border',radius=3)
    d.txt('CourtListener',667,253,226,20,'serif')
    d.txt('Case search + opinion text / HTTPX',667,286,226,11,'body','muted')
    d.rect(651,353,265,79,'white',stroke='border',radius=3)
    d.txt('OpenAI',667,365,226,20,'serif')
    d.txt('GPT-4.1 mini / Responses API',667,398,226,11,'body','muted')
    d.line(569,277,643,277,'green',1.5,arrow=True)
    d.line(597,277,597,391,'green',1.5)
    d.line(597,391,643,391,'green',1.5,arrow=True)
    d.txt('Separate consent for source queries and model analysis. External API costs still apply.',45,475,868,12,'body','muted')

    # 04 — Control: real implementation excerpts, with readable formatting.
    d.new(4)
    d.title('Code / 1 of 2','The agent reads before it keeps searching.')
    d.txt('main.py  →  run_research(matter, feedback, previously seen cases)',46,145,870,15,'body','muted')
    d.rect(44,187,592,258,'code',radius=4)
    d.txt('research_agent.py / selected call arguments',63,204,555,11,'mono','codegreen')
    control=["tool_choice=(", "    'none' if finish_now", "    else {'type': 'function', 'name': 'read_case'}",
             "    if read_before_search else 'auto'", "),", "parallel_tool_calls=False,"]
    d.rich_code(control,65,248,550,14,26)
    d.txt('Excerpt reformatted; other request arguments omitted.',64,420,550,10,'body','light')
    for y,num,head,detail in [(190,'≤5','candidate records','per model search call'),
                              (277,'≤3','case results','maximum in a final response'),
                              (364,'≤4','source requests','uncached; per research round')]:
        d.txt(num,674,y,68,43,'serif','green')
        d.txt(head,749,y+6,167,17,'bold')
        d.txt(detail,749,y+35,167,12,'body','muted',leading=17)
    d.txt('courtlistener.py preserves court/date filters, caches source data, and reserves opinion-reading capacity.',45,474,872,12,'body','muted')

    # 05 — Evidence contract; this is code, not a simulated app screenshot.
    d.new(5)
    d.title('Code / 2 of 2','Every quoted passage has a source.','The model selects evidence IDs. The application resolves the original text.')
    d.rect(44,189,604,260,'code',radius=4)
    d.txt('research_agent.py / final evidence validation',63,207,563,11,'mono','codegreen')
    validation=["evidence = delivered_evidence.get(evidence_id)",
                "if evidence is None or (",
                "    evidence['case_id'] != proposed.case_id",
                "):",
                "    raise ValueError(",
                "        'Evidence reference was not delivered for this case'",
                "    )",
                "# The app then copies source-owned text into passages."]
    d.rich_code(validation,64,246,565,12.6,21)
    d.txt('Excerpt reformatted; final comment summarizes the following line.',64,428,564,9,'body','light')
    for y,num,head,detail in [(198,'01','Known evidence','Was this ID delivered?'),
                             (279,'02','Same case','Does the source identity match?'),
                             (360,'03','Original text','Copy the stored passage.')]:
        d.txt(num,679,y,43,15,'bold','gold')
        d.txt(head,727,y,188,19,'serif')
        d.txt(detail,727,y+29,188,12,'body','muted',leading=18)
    d.txt('Exact quotation checks establish provenance. Legal interpretation still requires review.',46,475,866,13,'body','green')

    # 06 — Original user-provided UI screenshot, large enough to inspect in the video.
    d.new(6)
    d.txt('The research workspace',215,20,414,20,'serif')
    d.picture(directory/'casework_ui.png',48,49,864,link=evidence['app_url'])

    # 07 — Risks: specific, aligned with implementation, not boilerplate.
    d.new(7)
    d.title('Remaining risks','A working prototype, with clear limits.')
    risks=[('01','Legal interpretation','An exact quotation can still be misunderstood.','No current-validity or subsequent-treatment checking.'),
           ('02','Retrieval coverage','A small shortlist can miss important or contrary cases.','One available opinion per case; coverage is incomplete.'),
           ('03','Operational reliability','Source quotas, missing text, and latency affect use.','Professional review and broader browser checks remain.')]
    for i,(num,head,body,detail) in enumerate(risks):
        y=188+i*94
        d.line(44,y,916,y,'border',.8)
        d.txt(num,48,y+18,64,30,'serif','gold')
        d.txt(head,131,y+17,264,23,'serif')
        d.txt(body,414,y+16,495,17,'body',leading=22)
        d.txt(detail,414,y+48,495,12,'body','muted')
    d.pill('168 BACKEND TESTS PASSED IN THE LAST RECORDED RUN',44,476,447,'pale','green')
    d.txt('Engineering checks; professional assessment pending.',513,482,403,11,'body','muted')

    # 08 — Concrete closing commitments, with a calm branded ending.
    d.new(8,True)
    d.txt('BEFORE THE FINAL SUBMISSION',44,70,870,11,'bold','codegold')
    d.txt('Make the workflow dependable.',44,103,872,39,'serif','white')
    cards=[(44,'01','Reviewer walkthrough',['Explanation support','Relevant contrary cases','Time and user effort']),
           (344,'02','Retrieval assessment',['Five vs. about twenty candidates','Fixed opinion-reading budgets','Comparison with existing tools']),
           (644,'03','Release confidence',['Failure recovery','Clean-checkout installation','Final demo and documentation'])]
    for x,num,head,items in cards:
        d.line(x,198,x+272,198,'teal',1.4)
        d.txt(num,x,219,70,33,'serif','codegold')
        d.txt(head,x,279,276,22,'serif','white')
        for i,item in enumerate(items):d.txt(item,x,329+i*31,273,14,'body','light')
    d.txt('A dependable, reviewable working product.',44,443,872,23,'serif','white')
    d.txt('github.com/inorrr/agentic-legal-research',44,479,640,12,'body','light',link='https://github.com/inorrr/agentic-legal-research')
    d.save()
    return directory


def previews(directory):
    import pymupdf
    from PIL import Image, ImageOps, ImageDraw
    pdf=pymupdf.open(directory/'Casework_Demo_1.pdf')
    thumbs=[]
    for i,page in enumerate(pdf):
        image=page.get_pixmap(matrix=pymupdf.Matrix(1.5,1.5),alpha=False)
        path=directory/f'slide_{i+1:02d}.png';image.save(path)
        thumb=Image.open(path).convert('RGB');thumb.thumbnail((480,270))
        panel=Image.new('RGB',(500,300),'#e5e4de');panel.paste(thumb,(10,10))
        ImageDraw.Draw(panel).text((12,283),f'{i+1:02d}',fill='#203344')
        thumbs.append(panel)
    montage=Image.new('RGB',(1000,1200),'#e5e4de')
    for i,thumb in enumerate(thumbs):montage.paste(thumb,((i%2)*500,(i//2)*300))
    montage.save(directory/'Casework_Overview.png')
    print(json.dumps({'pptx':str(directory/'Casework_Demo_1.pptx'),'pdf':str(directory/'Casework_Demo_1.pdf'),
                      'overview':str(directory/'Casework_Overview.png'),'slides':len(pdf)},indent=2))


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output',type=Path,default=ROOT/'data/presentation')
    args=parser.parse_args()
    previews(build(args.output.resolve()))
