import io, html
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
import streamlit.components.v1 as components

def diagram(labels, feedback=False, parallel=False):
    a,b,c=[html.escape(x) for x in labels]
    if parallel:
        paths='M20 55 H95 V25 H150 M95 55 V85 H150 M300 25 H350 V55 H460 M300 85 H350 V55'
        blocks=f'<rect x="150" y="8" width="150" height="34"/><rect x="150" y="68" width="150" height="34"/><text x="225" y="30">{a}</text><text x="225" y="90">{b}</text>'
    else:
        paths='M20 55 H150 M300 55 H460'+(' M430 55 V120 H95 V55' if feedback else '')
        blocks=f'<rect x="150" y="34" width="150" height="42"/><text x="225" y="59">{b}</text>'
    components.html(f'''<svg viewBox="0 0 480 145" width="100%" height="145" xmlns="http://www.w3.org/2000/svg"><style>rect{{fill:#e0f2fe;stroke:#0369a1;rx:7}}text{{font:12px sans-serif;text-anchor:middle;fill:#12334a}}path{{fill:none;stroke:#0f766e;stroke-width:3;stroke-dasharray:8 5;animation:flow 1s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-26}}}}@media(prefers-reduced-motion:reduce){{path{{animation:none}}}}</style><path d="{paths}"/>{blocks}<text x="35" y="40">Input</text><text x="430" y="40">Output</text>{'<text x="260" y="138">Negative feedback</text>' if feedback else ''}</svg>''',height=150)

def report(student,reg,section,title,theory,procedure,model,obs,score,summary):
    buf=io.BytesIO(); styles=getSampleStyleSheet(); story=[]
    def add(s,style='BodyText'):
        story.append(Paragraph(html.escape(str(s)).replace('\n','<br/>'),styles[style]));story.append(Spacer(1,8))
    add('KIT - Kalaignar Karunanidhi Institute of Technology','Title');add('Department of Biomedical Engineering | BioControl VLab 2.0','Heading2')
    add(title,'Heading1');add(f'Student: {student} | Register number: {reg} | Class: {section}')
    for heading,value in [('Theory',theory),('Procedure',procedure),('System model',model),('Simulation results',summary),('Observations and inference',obs),('MCQ score',score)]:
        add(heading,'Heading2');add(value)
    add('Educational simulation only; not a clinical decision tool.')
    SimpleDocTemplate(buf,pagesize=A4).build(story);return buf.getvalue()
