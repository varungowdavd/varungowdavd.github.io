from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable
from pathlib import Path
out = Path(__file__).resolve().parents[1] / 'public' / 'Varun_Gowda_Public_Resume.pdf'
doc = SimpleDocTemplate(str(out), pagesize=A4, rightMargin=44,leftMargin=44,topMargin=39,bottomMargin=35, title='Varun Gowda V D - Public Resume',author='Varun Gowda V D')
s = getSampleStyleSheet()
s.add(ParagraphStyle(name='Name',fontName='Helvetica-Bold',fontSize=23,leading=27,textColor=colors.HexColor('#183b2a'),alignment=TA_CENTER,spaceAfter=5))
s.add(ParagraphStyle(name='Sub',fontName='Helvetica',fontSize=10.5,leading=14,alignment=TA_CENTER,spaceAfter=5))
s.add(ParagraphStyle(name='SectionX',fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=colors.HexColor('#183b2a'),spaceBefore=12,spaceAfter=4))
s.add(ParagraphStyle(name='TextX',fontName='Helvetica',fontSize=10,leading=13.2,spaceAfter=5))
s.add(ParagraphStyle(name='RoleX',fontName='Helvetica-Bold',fontSize=10.4,leading=13,spaceBefore=3,spaceAfter=2))
story=[]
def p(t,style='TextX'):story.append(Paragraph(t,s[style]))
def section(t):
    p(t,'SectionX')
    story.append(HRFlowable(width='100%',thickness=.65,color=colors.HexColor('#c5d6cb'),spaceAfter=5))
def item(t,d):p(t,'RoleX');p(d)
p('VARUN GOWDA V D','Name')
p('AI &amp; Data Science Graduate | Bengaluru, India','Sub')
p('<link href="https://github.com/varungowdavd" color="#216345">github.com/varungowdavd</link> &nbsp; | &nbsp; <link href="https://www.linkedin.com/in/varun-gowda-v-d-1a8769309" color="#216345">LinkedIn profile</link>','Sub')
section('PROFESSIONAL SUMMARY')
p('2026 Artificial Intelligence and Data Science graduate with hands-on projects in machine learning, computer vision, generative AI and backend development. Experienced with Python, SQL, REST APIs, model evaluation and retrieval-augmented generation.')
section('TECHNICAL SKILLS')
p('<b>Core:</b> Python, SQL, data structures, OOP, machine learning, deep learning, NLP, LLMs, RAG<br/><b>Tools:</b> FastAPI, Node.js, React, Ollama, Qdrant, SQLite, scikit-learn, Streamlit, Git, Power BI, Excel')
section('EXPERIENCE')
item('Generative AI &amp; Prompt Engineering Intern | Bharat Unnati AI Fellowship | 2026 (4 months)','Practised generative AI, prompt engineering, LLMs and RAG concepts through a fellowship associated with VTU, delivered with TechLeap and ExpertPedia.')
item('New Product Development Intern | Spring Dynamics Pvt. Ltd. | 2022-2023','Gained experience in tool design, new product development, manufacturing processes and cross-functional teamwork.')
section('SELECTED PROJECTS')
item('<link href="https://github.com/varungowdavd/UniCog-AI">UniCog AI</link> | Python, FastAPI, React, Qdrant, Ollama','Local-first research prototype for hybrid document retrieval, analytics, read-only SQL and multi-agent workflows.')
item('<link href="https://github.com/varungowdavd/Multimodal-Driver-Assistance-System">DriveSense</link> | YOLO, Whisper, MediaPipe, Electron, Socket.IO','Academic group-project prototype for fatigue observations, voice intents, simulated proximity events and virtual vehicle controls. Stationary research demonstrations only.')
item('<link href="https://github.com/varungowdavd/Credit-Card-Fraud-Detection">FraudShield AI</link> | scikit-learn, SMOTE, Streamlit','Compared four classification configurations on a historical credit-card dataset, assessed precision, recall and F1, and implemented a prediction dashboard.')
item('<link href="https://github.com/varungowdavd/HR-Management">TeamSphere HR</link> | HTML, CSS, JavaScript','Employee CRUD, department management, workforce statistics, search and CSV export with local browser storage.')
section('EDUCATION')
p('<b>B.E. Artificial Intelligence and Data Science</b> | B.M.S. College of Engineering, Bengaluru | 2023-2026<br/><b>Diploma in Tool and Die Making</b> | Government Tool Room and Training Center | 2019-2023')
section('CERTIFICATIONS &amp; TRAINING')
p('Python Essentials 2 - Cisco Networking Academy (March 2024)<br/>Flutter Workshop - Protocol Club, B.M.S. College of Engineering (June 2024)')
doc.build(story)
