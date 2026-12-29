export const profile = {
  name: 'Varun Gowda V D',
  github: 'https://github.com/varungowdavd',
  linkedin: 'https://www.linkedin.com/in/varun-gowda-v-d-1a8769309',
};
export const projects = [
  {
    title: 'UniCog AI', repo: 'UniCog-AI', category: 'Generative AI', subtitle: 'Local-first knowledge intelligence',
    description: 'A unified research workspace for document retrieval, structured analytics, read-only SQL intelligence and multi-agent workflows using local language models.',
    tags: ['Python', 'FastAPI', 'React', 'Qdrant', 'Ollama', 'SQLite'],
    evidence: 'Hybrid retrieval · evaluation lab · agent orchestration', note: 'Research prototype; live end-to-end UI validation remains pending.', visual: 'knowledge',
    details: ['Dense and BM25 retrieval, reciprocal rank fusion and reranking', 'Document ingestion, natural-language analytics and validated read-only SQL', 'Research lab for measuring retrieval quality and latency']
  },
  {
    title: 'DriveSense', repo: 'Multimodal-Driver-Assistance-System', category: 'Computer Vision', subtitle: 'Multimodal driver assistance',
    description: 'Academic group-project prototype integrating fatigue observations, local voice commands, synthetic proximity notifications and a virtual vehicle cockpit.',
    tags: ['YOLO', 'MediaPipe', 'Whisper', 'Electron', 'FastAPI', 'Socket.IO'],
    evidence: '185 recorded fixture-based tests', note: 'Stationary demonstrations only; synthetic locations. Not a certified assistance system.', visual: 'drive',
    details: ['Camera-based awake/drowsy observations and temporal warning policy', 'English voice intents and simulated vehicle controls', '500 m synthetic proximity filtering and aggregate session analytics']
  },
  {
    title: 'FraudShield AI', repo: 'Credit-Card-Fraud-Detection', category: 'Machine Learning', subtitle: 'Credit card fraud detection',
    description: 'Compared four classification configurations using Logistic Regression, Random Forest and SMOTE, with a Streamlit dashboard for single and batch predictions.',
    tags: ['Python', 'Pandas', 'scikit-learn', 'SMOTE', 'Streamlit'],
    evidence: '284,807 original transactions · 4 model configurations', note: 'Historical dataset and held-out evaluation; not intended for live banking decisions.', visual: 'fraud',
    details: ['Stratified train/test split and training-only oversampling', 'Precision, recall, F1, ROC-AUC and average precision comparison', 'Random Forest achieved 83.83% F1 on the documented test set']
  },
  {
    title: 'TeamSphere HR', repo: 'HR-Management', category: 'Web Development', subtitle: 'Employee & department management',
    description: 'Responsive browser-based HR application with employee CRUD, department management, search, filtering, workforce statistics and CSV export.',
    tags: ['HTML', 'CSS', 'JavaScript', 'LocalStorage'],
    evidence: 'Local data persistence · employee CRUD · CSV export', note: 'Browser-only application; backend and authentication are future enhancements.', visual: 'hr',
    details: ['Employee and department management', 'Search, status filtering and workforce summaries', 'LocalStorage persistence and CSV export']
  }
];
export const skills = [
  ['AI & Machine Learning', ['Machine learning', 'Deep learning', 'Computer vision', 'NLP', 'scikit-learn', 'Model evaluation']],
  ['Generative AI', ['LLMs', 'RAG', 'Prompt engineering', 'Ollama', 'Qdrant', 'Vector search']],
  ['Backend & Data', ['Python', 'SQL', 'FastAPI', 'REST APIs', 'Node.js', 'SQLite', 'Pandas']],
  ['Tools & Development', ['React', 'JavaScript', 'Git & GitHub', 'Streamlit', 'Power BI', 'Excel', 'Data structures & OOP']]
];
export const experience = [
  {title:'Generative AI & Prompt Engineering Intern', org:'Bharat Unnati AI Fellowship', date:'2026 · 4 months', description:'Hands-on learning in generative AI, prompt engineering, LLMs and retrieval-augmented generation concepts. Fellowship associated with VTU, delivered with TechLeap and ExpertPedia.'},
  {title:'New Product Development Intern', org:'Spring Dynamics Pvt. Ltd.', date:'2022–2023 · 1 year', description:'Gained practical experience in tool design, new product development, manufacturing processes and cross-functional coordination.'}
];
export const education = [
  {title:'B.E. Artificial Intelligence and Data Science', org:'B.M.S. College of Engineering, Bengaluru', date:'2023–2026'},
  {title:'Diploma in Tool and Die Making', org:'Government Tool Room and Training Center', date:'2019–2023'}
];
export const certificates = [
  {title:'Python Essentials 2', org:'Cisco Networking Academy', date:'March 2024'},
  {title:'Flutter Workshop', org:'Protocol Club, B.M.S. College of Engineering', date:'June 2024'}
];
