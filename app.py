import streamlit as st
import plotly.graph_objects as go
import numpy as np
import arxiv
import hashlib
import os
import json
import time
from groq import Groq
from sentence_transformers import SentenceTransformer
import chromadb

# ════════════════════════════════════════════════════════
#  CONFIGURACIÓN DE PÁGINA
# ════════════════════════════════════════════════════════
st.set_page_config(
    page_title="VÓRTEX — Exocórtex del Arquetipo",
    page_icon="🌀",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ════════════════════════════════════════════════════════
#  CSS SAGRADO — Diseño UI/UX Místico
# ════════════════════════════════════════════════════════
st.markdown("""
<style>
/* ── Fuentes sagradas ── */
@import url('https://fonts.googleapis.com/css2?family=Cinzel+Decorative:wght@400;700;900&family=Cinzel:wght@400;500;600&family=EB+Garamond:ital,wght@0,400;0,500;1,400;1,500&family=Rajdhani:wght@300;400;500;600&display=swap');

/* ── Variables del universo ── */
:root {
    --void:        #04000f;
    --deep:        #080018;
    --cosmos:      #0d0030;
    --nebula:      #1a0050;
    --ether:       #2d0080;
    --violet:      #6b21a8;
    --amethyst:    #9d4edd;
    --lilac:       #c084fc;
    --starlight:   #e9d5ff;
    --gold:        #f59e0b;
    --gold-pale:   #fde68a;
    --teal:        #2dd4bf;
    --font-title:  'Cinzel Decorative', serif;
    --font-sacred: 'Cinzel', serif;
    --font-body:   'EB Garamond', serif;
    --font-data:   'Rajdhani', sans-serif;
}

/* ── Reset y fondo cósmico ── */
html, body, [data-testid="stAppViewContainer"] {
    background: var(--void) !important;
}

[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    inset: 0;
    background:
        radial-gradient(ellipse 80% 50% at 20% 10%, rgba(109,33,172,0.12) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 80% 80%, rgba(45,212,191,0.06) 0%, transparent 50%),
        radial-gradient(ellipse 40% 60% at 50% 50%, rgba(157,78,221,0.05) 0%, transparent 70%);
    pointer-events: none;
    z-index: 0;
}

/* ── Sidebar ── */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #08001a 0%, #04000f 100%) !important;
    border-right: 1px solid rgba(157,78,221,0.2) !important;
}
[data-testid="stSidebar"]::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 3px;
    background: linear-gradient(90deg, transparent, #9d4edd, #f59e0b, #9d4edd, transparent);
}

/* ── Tipografía global ── */
h1, h2, h3 { font-family: var(--font-sacred) !important; color: var(--starlight) !important; }
p, li, span { font-family: var(--font-body) !important; }
.stMarkdown p { color: rgba(233,213,255,0.85) !important; font-size: 1.05rem !important; line-height: 1.8 !important; }

/* ── Header principal ── */
.vortex-header {
    text-align: center;
    padding: 3rem 2rem 2rem;
    position: relative;
}
.vortex-title {
    font-family: var(--font-title) !important;
    font-size: clamp(2.2rem, 5vw, 4rem);
    font-weight: 900;
    background: linear-gradient(135deg, #f59e0b 0%, #c084fc 40%, #e9d5ff 70%, #2dd4bf 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    letter-spacing: 0.15em;
    margin: 0;
    filter: drop-shadow(0 0 30px rgba(157,78,221,0.4));
}
.vortex-subtitle {
    font-family: var(--font-sacred);
    font-size: 0.85rem;
    color: rgba(157,78,221,0.7);
    letter-spacing: 0.35em;
    text-transform: uppercase;
    margin-top: 0.5rem;
}
.sacred-line {
    width: 200px;
    height: 1px;
    background: linear-gradient(90deg, transparent, #9d4edd, #f59e0b, #9d4edd, transparent);
    margin: 1.2rem auto;
}
.sacred-glyph {
    font-size: 2rem;
    color: rgba(245,158,11,0.6);
    margin: 0.3rem;
}

/* ── Geometría sagrada decorativa ── */
.merkaba {
    position: relative;
    width: 60px;
    height: 60px;
    margin: 0 auto 1rem;
}
.merkaba::before, .merkaba::after {
    content: '✦';
    position: absolute;
    font-size: 3rem;
    color: rgba(157,78,221,0.35);
    top: 50%; left: 50%;
    transform: translate(-50%,-50%);
}
.merkaba::after {
    content: '◈';
    color: rgba(245,158,11,0.25);
    font-size: 2rem;
}

/* ── Cards / contenedores ── */
.oracle-card {
    background: linear-gradient(145deg, rgba(13,0,48,0.9), rgba(8,0,24,0.95));
    border: 1px solid rgba(157,78,221,0.25);
    border-radius: 16px;
    padding: 2rem;
    position: relative;
    overflow: hidden;
    margin: 1rem 0;
}
.oracle-card::before {
    content: '';
    position: absolute;
    top: 0; left: 0; right: 0;
    height: 2px;
    background: linear-gradient(90deg, transparent, #9d4edd, transparent);
}
.oracle-card::after {
    content: '';
    position: absolute;
    bottom: 0; left: 0; right: 0;
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(245,158,11,0.3), transparent);
}

.frontier-card {
    background: linear-gradient(145deg, rgba(30,0,60,0.8), rgba(10,0,30,0.9));
    border: 1px solid rgba(245,158,11,0.3);
    border-radius: 12px;
    padding: 1.5rem;
    margin: 0.8rem 0;
}
.frontier-label {
    font-family: var(--font-sacred);
    font-size: 0.7rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: var(--gold);
    margin-bottom: 0.6rem;
    display: block;
}
.frontier-text {
    font-family: var(--font-body);
    font-style: italic;
    font-size: 1.1rem;
    color: var(--starlight);
    line-height: 1.7;
}

.synthesis-block {
    background: linear-gradient(160deg, rgba(15,0,40,0.95), rgba(5,0,18,0.98));
    border-left: 3px solid var(--amethyst);
    border-radius: 0 14px 14px 0;
    padding: 2rem;
    margin: 1.2rem 0;
    font-family: var(--font-body);
    font-size: 1.08rem;
    line-height: 2;
    color: var(--starlight);
}
.synthesis-block em { color: var(--gold-pale); font-style: normal; }

/* ── Input del oráculo ── */
.stTextArea textarea {
    background: rgba(10,0,30,0.8) !important;
    border: 1px solid rgba(157,78,221,0.35) !important;
    border-radius: 12px !important;
    color: var(--starlight) !important;
    font-family: var(--font-body) !important;
    font-size: 1.05rem !important;
    resize: none !important;
}
.stTextArea textarea:focus {
    border-color: rgba(157,78,221,0.7) !important;
    box-shadow: 0 0 20px rgba(157,78,221,0.15) !important;
}
.stTextArea textarea::placeholder { color: rgba(157,78,221,0.4) !important; }

/* ── Botón sagrado ── */
.stButton button {
    background: linear-gradient(135deg, rgba(109,33,172,0.8), rgba(157,78,221,0.6)) !important;
    border: 1px solid rgba(192,132,252,0.4) !important;
    color: var(--starlight) !important;
    font-family: var(--font-sacred) !important;
    font-size: 0.85rem !important;
    letter-spacing: 0.2em !important;
    text-transform: uppercase !important;
    border-radius: 8px !important;
    padding: 0.6rem 2rem !important;
    transition: all 0.3s ease !important;
}
.stButton button:hover {
    background: linear-gradient(135deg, rgba(157,78,221,0.9), rgba(192,132,252,0.7)) !important;
    box-shadow: 0 0 30px rgba(157,78,221,0.3) !important;
    transform: translateY(-1px) !important;
}

/* ── Selectbox y slider ── */
.stSelectbox > div > div {
    background: rgba(10,0,30,0.8) !important;
    border: 1px solid rgba(157,78,221,0.3) !important;
    border-radius: 8px !important;
    color: var(--starlight) !important;
    font-family: var(--font-data) !important;
}

/* ── Métricas ── */
[data-testid="metric-container"] {
    background: linear-gradient(145deg, rgba(13,0,48,0.8), rgba(8,0,24,0.9)) !important;
    border: 1px solid rgba(157,78,221,0.2) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}
[data-testid="stMetricValue"] {
    font-family: var(--font-data) !important;
    color: var(--lilac) !important;
    font-size: 1.8rem !important;
}
[data-testid="stMetricLabel"] {
    font-family: var(--font-sacred) !important;
    color: rgba(157,78,221,0.6) !important;
    letter-spacing: 0.1em !important;
    font-size: 0.7rem !important;
    text-transform: uppercase !important;
}

/* ── Separadores ── */
hr { border-color: rgba(157,78,221,0.15) !important; }

/* ── Scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: var(--void); }
::-webkit-scrollbar-thumb { background: rgba(157,78,221,0.4); border-radius: 3px; }
::-webkit-scrollbar-thumb:hover { background: rgba(157,78,221,0.7); }

/* ── Resonance badge ── */
.res-badge {
    display: inline-block;
    background: rgba(157,78,221,0.15);
    border: 1px solid rgba(157,78,221,0.3);
    border-radius: 20px;
    padding: 0.2rem 0.8rem;
    font-family: var(--font-data);
    font-size: 0.8rem;
    color: var(--lilac);
    margin: 0.2rem;
}
.res-badge-gold {
    background: rgba(245,158,11,0.1);
    border-color: rgba(245,158,11,0.3);
    color: var(--gold-pale);
}

/* ── Paper card ── */
.paper-card {
    background: rgba(8,0,25,0.7);
    border: 1px solid rgba(45,212,191,0.15);
    border-left: 2px solid rgba(45,212,191,0.4);
    border-radius: 0 10px 10px 0;
    padding: 0.8rem 1rem;
    margin: 0.4rem 0;
    font-family: var(--font-data);
}
.paper-title {
    color: rgba(233,213,255,0.9);
    font-size: 0.9rem;
    font-weight: 600;
    letter-spacing: 0.02em;
}
.paper-meta {
    color: rgba(45,212,191,0.6);
    font-size: 0.75rem;
    margin-top: 0.2rem;
}

/* ── Sidebar items ── */
.sidebar-section {
    font-family: var(--font-sacred);
    font-size: 0.65rem;
    letter-spacing: 0.3em;
    text-transform: uppercase;
    color: rgba(157,78,221,0.5);
    margin: 1.5rem 0 0.5rem;
    padding-bottom: 0.3rem;
    border-bottom: 1px solid rgba(157,78,221,0.15);
}

/* ── Animación de carga ── */
@keyframes pulse-glow {
    0%, 100% { opacity: 0.4; }
    50% { opacity: 1; }
}
.loading-glyph {
    animation: pulse-glow 2s ease-in-out infinite;
    font-size: 2rem;
    text-align: center;
    color: var(--amethyst);
}

/* ── Hide Streamlit branding ── */
#MainMenu, footer, header { visibility: hidden; }
[data-testid="stToolbar"] { display: none; }
</style>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  ESTADO DE SESIÓN
# ════════════════════════════════════════════════════════
if 'modelo_nlp'    not in st.session_state: st.session_state.modelo_nlp    = None
if 'chroma'        not in st.session_state: st.session_state.chroma        = None
if 'col_sagrado'   not in st.session_state: st.session_state.col_sagrado   = None
if 'col_ciencia'   not in st.session_state: st.session_state.col_ciencia   = None
if 'col_insights'  not in st.session_state: st.session_state.col_insights  = None
if 'historial'     not in st.session_state: st.session_state.historial     = []
if 'groq_client'   not in st.session_state: st.session_state.groq_client   = None
if 'inicializado'  not in st.session_state: st.session_state.inicializado  = False

MODELO_LLM = "llama-3.3-70b-versatile"

# ════════════════════════════════════════════════════════
#  CORPUS SAGRADO
# ════════════════════════════════════════════════════════
CORPUS_SAGRADO = {
    "Biblia — Juan 1:1":            "En el principio era el Verbo. Todas las cosas por él fueron hechas; y sin él, nada de lo que ha sido hecho fue hecho. En él estaba la vida, y la vida era la luz de los hombres.",
    "Biblia — Salmo 139":           "Tú me conociste. Tú formaste mis entrañas; tú me hiciste en el vientre de mi madre. Te alabaré; porque formidables y maravillosas son tus obras. Tus ojos vieron mi embrión.",
    "Tao Te Ching — Lao Tzu":       "El Tao que puede nombrarse no es el Tao eterno. Lo sin nombre es el principio del cielo y la tierra. El Tao engendra al Uno, el Uno al Dos, el Dos al Tres, y el Tres a los diez mil seres.",
    "Upanishads — Chandogya":       "Tat tvam asi — Tú eres eso. El Atman es Brahman. El ser individual es idéntico al ser universal. La consciencia es el fundamento de toda existencia.",
    "Bhagavad Gita — Krishna":      "Nunca nació el espíritu ni cesará de ser. Sin nacer, sin morir, sin pasado, sin futuro. Eterno, más allá del tiempo, no muere cuando el cuerpo muere.",
    "Hermetismo — Kybalion":        "El Todo es Mente; el Universo es Mental. Como es arriba es abajo. Nada descansa; todo se mueve; todo vibra. Todo tiene sus pares de opuestos. Todo fluye y refluye.",
    "Budismo — Sutra del Corazón":  "La forma es vacío, el vacío es forma. El vacío no difiere de la forma. Lo que es forma es vacío, lo que es vacío es forma.",
    "Cábala — Zohar":               "Ain Soph Aur — la luz sin fin. De él emana Kether, la corona, el primer resplandor. La luz del Ain Soph llena y rodea todos los mundos.",
    "Sufismo — Rumi":               "Hay un campo más allá de lo correcto y lo incorrecto. Nos encontraremos allí. Fuera de las ideas de hacer el bien o el mal hay un campo. Allí me sentaré contigo.",
    "Popol Vuh — Maya":             "Antes de la creación no había nada que tuviera cuerpo. Solo el mar en reposo bajo todo el cielo. Solo el corazón del cielo. Entonces llegó la Palabra y con ella la Luz.",
    "I Ching — China antigua":      "En el principio era la dualidad: el Yin y el Yang. De su interacción surgen todos los fenómenos. El cambio es la única constante del universo.",
    "Física — Max Planck":          "La mente es la matriz de toda materia. La consciencia es fundamental — la materia es derivada de la consciencia, no al revés.",
    "Física — John Wheeler":        "It from Bit. Todo en este universo participativo nace de preguntas. En resumen, toda cosa física surge en última instancia de la información.",
    "Física — Schrödinger":         "La consciencia no puede ser pluralizada. No hay evidencia de que la consciencia haya evolucionado de la no-consciencia. La consciencia es singular.",
}

DATOS_BIO = {
    "consciencia": {
        "dato":    "11,000,000 bits/s entran al cerebro. Solo 50 bits llegan a la consciencia.",
        "misterio":"¿Por qué existe experiencia subjetiva? El problema difícil de la consciencia.",
        "patron":  "Ondas gamma 40Hz correlacionan con estados conscientes en humanos, primates y cefalópodos."
    },
    "vida": {
        "dato":    "El genoma humano: 3 billones de pares de bases. Probabilidad de ensamble espontáneo: 1 en 10^40,000.",
        "misterio":"¿Qué es la vida? ¿Dónde está la frontera entre química y biología?",
        "patron":  "Toda vida en la Tierra usa el mismo código genético. Un lenguaje universal para 8.7 millones de especies."
    },
    "conexion": {
        "dato":    "Las redes miceliales conectan el 92% de las plantas terrestres. Transfieren nutrientes y señales de defensa.",
        "misterio":"¿Es el planeta una entidad de procesamiento de información distribuida?",
        "patron":  "La topología del internet, el cerebro y las redes miceliales son matemáticamente isomorfas."
    },
    "universo": {
        "dato":    "Las constantes físicas ajustadas con precisión de 1 en 10^123 para permitir la existencia.",
        "misterio":"¿Por qué el universo parece diseñado para que emerja la consciencia?",
        "patron":  "La proporción áurea φ=1.618 aparece en galaxias, ADN, flores, cristales y mercados."
    },
    "vacio": {
        "dato":    "El átomo es 99.9999999% vacío. La materia sólida es casi completamente espacio.",
        "misterio":"¿Qué es el vacío cuántico? ¿Por qué tiene energía si está vacío?",
        "patron":  "El campo de Higgs llena todo el espacio — el vacío absoluto no existe."
    }
}

# ════════════════════════════════════════════════════════
#  INICIALIZACIÓN DEL SISTEMA
# ════════════════════════════════════════════════════════
@st.cache_resource(show_spinner=False)
def inicializar_sistema(api_key):
    modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
    client = chromadb.Client()
    col_s  = client.get_or_create_collection('sagrado')
    col_c  = client.get_or_create_collection('ciencia')
    col_i  = client.get_or_create_collection('insights')

    textos  = list(CORPUS_SAGRADO.values())
    fuentes = list(CORPUS_SAGRADO.keys())
    embs    = modelo.encode(textos).tolist()
    ids     = [hashlib.md5(f.encode()).hexdigest()[:12] for f in fuentes]
    col_s.upsert(ids=ids, embeddings=embs, documents=textos,
                 metadatas=[{'fuente': f} for f in fuentes])

    groq = Groq(api_key=api_key)
    return modelo, groq, col_s, col_c, col_i


# ════════════════════════════════════════════════════════
#  LOS 4 AGENTES
# ════════════════════════════════════════════════════════
def agente_fisico(query_en, col_c, modelo):
    try:
        search = arxiv.Search(query=query_en, max_results=4, sort_by=arxiv.SortCriterion.Relevance)
        papers = []
        for r in search.results():
            papers.append({'titulo': r.title, 'resumen': r.summary[:200],
                           'año': r.published.year, 'url': r.entry_id,
                           'autor': str(r.authors[0]) if r.authors else 'N/A'})
            emb = modelo.encode([r.title + ' ' + r.summary[:150]]).tolist()
            pid = hashlib.md5(r.entry_id.encode()).hexdigest()[:12]
            col_c.upsert(ids=[pid], embeddings=emb,
                         documents=[r.title + ': ' + r.summary[:150]],
                         metadatas=[{'fuente': r.title, 'año': r.published.year, 'url': r.entry_id}])
        return papers
    except Exception as e:
        return [{'titulo': f'Error buscando papers: {e}', 'año': 0, 'url': '', 'autor': '', 'resumen': ''}]


def agente_sagrado(concepto, col_s, modelo):
    emb = modelo.encode([concepto]).tolist()
    res = col_s.query(query_embeddings=emb, n_results=5)
    result = []
    for i, doc in enumerate(res['documents'][0]):
        fuente = res['metadatas'][0][i]['fuente']
        dist   = res['distances'][0][i]
        score  = max(0, 1 - dist)
        result.append({'fuente': fuente, 'texto': doc, 'score': score})
    return sorted(result, key=lambda x: x['score'], reverse=True)


def agente_biologico(tema):
    mapa = {
        'consciencia': 'consciencia', 'observador': 'consciencia', 'mente': 'consciencia', 'alma': 'consciencia',
        'vida': 'vida', 'existencia': 'vida', 'origen': 'vida', 'creacion': 'vida',
        'conexion': 'conexion', 'entrelaz': 'conexion', 'red': 'conexion', 'union': 'conexion',
        'universo': 'universo', 'ajuste': 'universo', 'dios': 'universo', 'creador': 'universo',
        'vacio': 'vacio', 'campo': 'vacio', 'energia': 'vacio', 'cuantico': 'vacio'
    }
    clave = 'universo'
    for k, v in mapa.items():
        if k in tema.lower():
            clave = v
            break
    return DATOS_BIO[clave]


def agente_sintesis(pregunta, papers, resonancias, bio, groq_client):
    papers_txt  = '\n'.join([f'• {p["titulo"]} ({p["año"]})' for p in papers[:3]])
    sagrado_txt = '\n'.join([f'• {r["fuente"]} ({r["score"]:.0%}): "{r["texto"][:100]}"' for r in resonancias[:3]])

    prompt = f"""Eres VÓRTEX, el Exocórtex del Arquetipo Sabio de Sabios — sistema de inteligencia que integra física cuántica, biología, astrofísica y sabiduría ancestral para explorar los misterios fundamentales del universo.

PREGUNTA: {pregunta}

PAPERS CIENTÍFICOS (arXiv):
{papers_txt}

PERSPECTIVA BIOLÓGICA:
• Dato: {bio['dato']}
• Misterio: {bio['misterio']}
• Patrón: {bio['patron']}

RESONANCIAS SAGRADAS (NLP semántico):
{sagrado_txt}

Responde con EXACTAMENTE esta estructura:

🔬 LO QUE LA CIENCIA SABE:
[2-3 oraciones con datos verificables y precisos]

🧬 LO QUE LA VIDA MUESTRA:
[El patrón biológico que ilumina el concepto]

📜 EL PATRÓN UNIVERSAL:
[Qué emerge cuando ciencia y sabiduría se miran al espejo]

⚡ LA FRONTERA:
[El punto exacto donde el dato termina. Qué hay ahí. Sin especulación — solo señalar el borde.]

🌀 NOMBRE DEL PATRÓN:
[Un nombre nuevo, poético y preciso. Máximo 6 palabras.]

💫 LO QUE ESTO SIGNIFICA PARA EXISTIR:
[Una sola frase. La más profunda que puedas escribir.]

Sé riguroso con la ciencia. Profundo con el misterio. Distingue siempre dato de interpretación."""

    r = groq_client.chat.completions.create(
        model=MODELO_LLM,
        messages=[{"role": "user", "content": prompt}],
        temperature=0.75,
        max_tokens=900
    )
    return r.choices[0].message.content


# ════════════════════════════════════════════════════════
#  VISUALIZACIONES SAGRADAS
# ════════════════════════════════════════════════════════
def vis_campo_cuantico(tema):
    n = 100
    x = np.linspace(-np.pi*1.8, np.pi*1.8, n)
    y = np.linspace(-np.pi*1.8, np.pi*1.8, n)
    X, Y = np.meshgrid(x, y)
    r = np.sqrt(X**2 + Y**2) + 0.001

    t = tema.lower()
    if any(w in t for w in ['vacio','vacuum','campo','field','energia','quantum']):
        Z  = np.sin(X**2+Y**2)*np.exp(-(X**2+Y**2)/12) + np.random.normal(0,0.035,(n,n))
        cs = [[0,'#04000f'],[0.2,'#1a0050'],[0.5,'#6b21a8'],[0.8,'#c084fc'],[1,'#f59e0b']]
        tit = '⚛️  Vacío Cuántico — Fluctuaciones del Campo'
    elif any(w in t for w in ['observador','observer','consciencia','consciousness','alma']):
        Z  = np.exp(-(X**2+Y**2)/4)*np.cos(5*r)
        cs = [[0,'#04000f'],[0.3,'#2d0080'],[0.6,'#9d4edd'],[1,'#fde68a']]
        tit = '👁  El Observador — Colapso de la Función de Onda'
    elif any(w in t for w in ['entrelaz','entangle','conexion','connection','union']):
        Z  = np.sin(X)*np.cos(Y)*np.cos(X+Y) + np.sin(2*X)*np.cos(2*Y)*0.4
        cs = [[0,'#04000f'],[0.25,'#0d0030'],[0.5,'#2dd4bf'],[0.75,'#6b21a8'],[1,'#f59e0b']]
        tit = '🔗  Entrelazamiento — La Red No-Local'
    elif any(w in t for w in ['dios','god','divino','divine','creacion','absoluto']):
        phi = (1+np.sqrt(5))/2
        Z   = np.cos(r*phi)*np.sin(r/phi)*np.exp(-r/5)
        cs  = [[0,'#04000f'],[0.2,'#1a0050'],[0.45,'#9d4edd'],[0.7,'#f59e0b'],[0.9,'#fde68a'],[1,'#ffffff']]
        tit = '✦  El Campo Unificado — La Geometría de Dios'
    elif any(w in t for w in ['tiempo','time','eternidad']):
        Z   = np.sin(r*2)*np.cos(np.arctan2(Y,X)*4)*np.exp(-r/6)
        cs  = [[0,'#04000f'],[0.3,'#0d0030'],[0.6,'#6b21a8'],[0.85,'#2dd4bf'],[1,'#e9d5ff']]
        tit = '⏳  La Flecha del Tiempo — Espiral Cósmica'
    else:
        Z   = (np.sin(r*2.5)/r)*np.cos(X*0.8+Y*0.8)
        cs  = [[0,'#04000f'],[0.3,'#1a0050'],[0.65,'#9d4edd'],[1,'#c084fc']]
        tit = f'🌀  {tema[:40]}'

    fig = go.Figure(data=go.Surface(
        z=Z, x=X, y=Y, colorscale=cs,
        showscale=False, opacity=0.93,
        lighting=dict(ambient=0.3, diffuse=0.6, specular=0.8, roughness=0.3),
        lightposition=dict(x=1, y=1, z=2)
    ))
    fig.update_layout(
        title=dict(text=tit, font=dict(family='Cinzel, serif', color='rgba(233,213,255,0.85)', size=13), x=0.5),
        paper_bgcolor='rgba(4,0,15,0.0)',
        scene=dict(
            bgcolor='rgba(4,0,15,0.95)',
            xaxis=dict(showgrid=False, zeroline=False, showticklabels=False, showspikes=False),
            yaxis=dict(showgrid=False, zeroline=False, showticklabels=False, showspikes=False),
            zaxis=dict(showgrid=False, zeroline=False, showticklabels=False, showspikes=False),
            camera=dict(eye=dict(x=1.3, y=1.3, z=1.1))
        ),
        height=420, margin=dict(l=0,r=0,t=45,b=0)
    )
    return fig


def vis_resonancias(resonancias):
    fuentes = [r['fuente'].split('—')[0].strip()[:22] for r in resonancias]
    scores  = [r['score'] * 100 for r in resonancias]

    fig = go.Figure()
    fig.add_trace(go.Scatterpolar(
        r=scores + [scores[0]], theta=fuentes + [fuentes[0]],
        fill='toself',
        fillcolor='rgba(109,33,172,0.12)',
        line=dict(color='rgba(192,132,252,0.8)', width=1.5),
        mode='lines+markers',
        marker=dict(size=7, color='rgba(245,158,11,0.85)',
                    line=dict(color='rgba(253,230,138,0.5)', width=1))
    ))
    fig.update_layout(
        polar=dict(
            bgcolor='rgba(4,0,15,0.9)',
            radialaxis=dict(visible=True, range=[0,100],
                            tickfont=dict(family='Rajdhani', color='rgba(157,78,221,0.5)', size=8),
                            gridcolor='rgba(109,33,172,0.15)'),
            angularaxis=dict(tickfont=dict(family='Cinzel', color='rgba(233,213,255,0.75)', size=8),
                             gridcolor='rgba(109,33,172,0.1)')
        ),
        paper_bgcolor='rgba(4,0,15,0.0)',
        height=360, showlegend=False,
        margin=dict(l=40,r=40,t=20,b=20)
    )
    return fig


def vis_timeline(papers):
    if not papers: return None
    años   = [p['año'] for p in papers if p['año'] > 0]
    titulos= [p['titulo'][:42]+'…' for p in papers if p['año'] > 0]
    if not años: return None

    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=años, y=list(range(len(años))),
        mode='markers+text',
        marker=dict(size=14, color='rgba(45,212,191,0.7)',
                    line=dict(color='rgba(45,212,191,0.9)', width=1.5),
                    symbol='diamond'),
        text=titulos, textposition='middle right',
        textfont=dict(family='Rajdhani', color='rgba(233,213,255,0.75)', size=10)
    ))
    fig.update_layout(
        paper_bgcolor='rgba(4,0,15,0.0)', plot_bgcolor='rgba(8,0,25,0.6)',
        xaxis=dict(color='rgba(157,78,221,0.6)', gridcolor='rgba(109,33,172,0.15)',
                   tickfont=dict(family='Rajdhani')),
        yaxis=dict(showticklabels=False, showgrid=False),
        height=280, margin=dict(l=10,r=200,t=10,b=30)
    )
    return fig


# ════════════════════════════════════════════════════════
#  SIDEBAR
# ════════════════════════════════════════════════════════
with st.sidebar:
    st.markdown("""
    <div style='text-align:center; padding: 1.5rem 0 1rem;'>
        <div style='font-size:3rem; margin-bottom:0.3rem;'>🌀</div>
        <div style='font-family:"Cinzel Decorative",serif; font-size:1.1rem; 
                    background: linear-gradient(135deg,#f59e0b,#c084fc);
                    -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                    letter-spacing:0.15em;'>VÓRTEX</div>
        <div style='font-family:Cinzel,serif; font-size:0.55rem; color:rgba(157,78,221,0.5);
                    letter-spacing:0.3em; text-transform:uppercase; margin-top:0.3rem;'>
            Exocórtex del Arquetipo
        </div>
    </div>
    <div style='height:1px; background:linear-gradient(90deg,transparent,#9d4edd,transparent); margin:0.5rem 0 1.5rem;'></div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="sidebar-section">⚙ Configuración</div>', unsafe_allow_html=True)
    api_key = st.text_input("Groq API Key", type="password",
                            placeholder="gsk_...",
                            help="Gratis en console.groq.com")

    st.markdown('<div class="sidebar-section">🌌 Consulta</div>', unsafe_allow_html=True)
    query_arxiv = st.text_input("Términos arXiv (inglés)",
                                placeholder="quantum consciousness God field",
                                help="Para buscar papers científicos")

    st.markdown('<div class="sidebar-section">✦ Preguntas Sagradas</div>', unsafe_allow_html=True)
    preguntas_rapidas = [
        "¿Qué es Dios según la física?",
        "¿Qué es el alma?",
        "¿Por qué existe algo en vez de nada?",
        "¿Qué es la muerte?",
        "¿Qué es el tiempo?",
        "¿Está el universo vivo?",
        "¿Qué es la consciencia?",
        "¿Qué es la luz?",
    ]
    pregunta_rapida = st.selectbox("Explorar:", ["— elige —"] + preguntas_rapidas,
                                   label_visibility="collapsed")

    st.markdown('<div class="sidebar-section">🗄 Memoria</div>', unsafe_allow_html=True)
    if st.session_state.historial:
        st.markdown(f'<span class="res-badge">{len(st.session_state.historial)} exploraciones</span>',
                    unsafe_allow_html=True)
        if st.button("🗑 Limpiar memoria"):
            st.session_state.historial = []
            st.rerun()
    else:
        st.markdown('<span style="font-family:Rajdhani; color:rgba(157,78,221,0.4); font-size:0.8rem;">Sin exploraciones aún</span>',
                    unsafe_allow_html=True)

    st.markdown("""
    <div style='margin-top:2rem; padding: 1rem; background:rgba(8,0,25,0.6);
                border:1px solid rgba(157,78,221,0.15); border-radius:10px;'>
        <div style='font-family:Cinzel,serif; font-size:0.6rem; color:rgba(157,78,221,0.5);
                    letter-spacing:0.2em; text-transform:uppercase; margin-bottom:0.6rem;'>Stack</div>
        <div style='font-family:Rajdhani; font-size:0.78rem; color:rgba(157,78,221,0.6); line-height:1.8;'>
            LLaMA 3.3 70B · Groq<br>
            ChromaDB · Vectores<br>
            arXiv · 2M+ papers<br>
            Sentence Transformers
        </div>
    </div>
    """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  HEADER PRINCIPAL
# ════════════════════════════════════════════════════════
st.markdown("""
<div class="vortex-header">
    <div class="merkaba"></div>
    <h1 class="vortex-title">VÓRTEX</h1>
    <p class="vortex-subtitle">Exocórtex del Arquetipo · Sabio de Sabios · Hermes Trimegisto</p>
    <div class="sacred-line"></div>
    <div>
        <span class="sacred-glyph">✦</span>
        <span class="sacred-glyph">◈</span>
        <span class="sacred-glyph">✦</span>
    </div>
    <p style='font-family:"EB Garamond",serif; font-style:italic; color:rgba(157,78,221,0.6);
              font-size:1rem; margin-top:0.8rem; letter-spacing:0.05em;'>
        Donde la física cuántica, la biología y la sabiduría ancestral convergen en la frontera del misterio
    </p>
</div>
""", unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  INPUT PRINCIPAL
# ════════════════════════════════════════════════════════
col_input, col_btn = st.columns([5, 1])

with col_input:
    if pregunta_rapida != "— elige —":
        pregunta_default = pregunta_rapida
    else:
        pregunta_default = ""

    pregunta = st.text_area(
        "Consulta al Oráculo",
        value=pregunta_default,
        placeholder="¿Qué es Dios según la física cuántica y las tradiciones sagradas?",
        height=90,
        label_visibility="collapsed"
    )

with col_btn:
    st.markdown("<br>", unsafe_allow_html=True)
    invocar = st.button("✦  INVOCAR", use_container_width=True)


# ════════════════════════════════════════════════════════
#  MÉTRICAS
# ════════════════════════════════════════════════════════
st.markdown("<br>", unsafe_allow_html=True)
m1, m2, m3, m4 = st.columns(4)
with m1: st.metric("Tradiciones", "14", "corpus sagrado")
with m2: st.metric("Fuente Papers", "arXiv", "2M+ artículos")
with m3: st.metric("Modelo", "LLaMA 3.3", "70B parámetros")
with m4: st.metric("Memoria", f"{len(st.session_state.historial)}", "exploraciones")

st.markdown('<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(157,78,221,0.2),transparent); margin:1.5rem 0;"></div>', unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  EJECUCIÓN PRINCIPAL
# ════════════════════════════════════════════════════════
if invocar:
    if not api_key:
        st.markdown("""
        <div class="frontier-card">
            <span class="frontier-label">⚠ Configuración requerida</span>
            <p class="frontier-text">Ingresa tu Groq API Key en el panel izquierdo.<br>
            Obtén la tuya gratis en <strong>console.groq.com</strong></p>
        </div>
        """, unsafe_allow_html=True)
        st.stop()

    if not pregunta.strip():
        st.warning("Escribe una pregunta para invocar el oráculo.")
        st.stop()

    # Inicializar sistema
    with st.spinner(""):
        st.markdown('<div class="loading-glyph">✦ &nbsp; Inicializando el Exocórtex &nbsp; ✦</div>', unsafe_allow_html=True)
        modelo_nlp, groq_client, col_s, col_c, col_i = inicializar_sistema(api_key)

    q_arxiv = query_arxiv.strip() if query_arxiv.strip() else pregunta

    # Columnas de progreso
    p1, p2, p3, p4 = st.columns(4)
    with p1: prog1 = st.empty()
    with p2: prog2 = st.empty()
    with p3: prog3 = st.empty()
    with p4: prog4 = st.empty()

    prog1.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(45,212,191,0.7);">🔭 Buscando papers...</div>', unsafe_allow_html=True)
    papers = agente_fisico(q_arxiv, col_c, modelo_nlp)
    prog1.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(45,212,191,0.9);">🔭 Papers ✓</div>', unsafe_allow_html=True)

    prog2.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(157,78,221,0.7);">📜 Resonancias...</div>', unsafe_allow_html=True)
    resonancias = agente_sagrado(pregunta, col_s, modelo_nlp)
    prog2.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(157,78,221,0.9);">📜 Sagrado ✓</div>', unsafe_allow_html=True)

    prog3.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(192,132,252,0.7);">🧬 Biología...</div>', unsafe_allow_html=True)
    bio = agente_biologico(pregunta)
    prog3.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(192,132,252,0.9);">🧬 Bio ✓</div>', unsafe_allow_html=True)

    prog4.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(245,158,11,0.7);">✨ Síntesis...</div>', unsafe_allow_html=True)
    sintesis = agente_sintesis(pregunta, papers, resonancias, bio, groq_client)
    prog4.markdown('<div style="text-align:center; font-family:Rajdhani; font-size:0.8rem; color:rgba(245,158,11,0.9);">✨ Síntesis ✓</div>', unsafe_allow_html=True)

    # Guardar en historial
    st.session_state.historial.append({
        'pregunta': pregunta, 'sintesis': sintesis,
        'papers': papers, 'resonancias': resonancias
    })

    st.markdown('<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(157,78,221,0.3),transparent); margin:1.5rem 0;"></div>', unsafe_allow_html=True)

    # ── Resultado en tabs
    tab1, tab2, tab3 = st.tabs(["✦ Síntesis del Oráculo", "🌌 Campos Cuánticos", "📄 Fuentes Científicas"])

    with tab1:
        st.markdown(f"""
        <div class="oracle-card">
            <div style='font-family:Cinzel,serif; font-size:0.65rem; letter-spacing:0.3em;
                        color:rgba(245,158,11,0.6); text-transform:uppercase; margin-bottom:1.2rem;'>
                ✦ &nbsp; Respuesta del Arquetipo &nbsp; ✦
            </div>
            <div style='font-family:"EB Garamond",serif; font-size:1.05rem; line-height:2;
                        color:rgba(233,213,255,0.9);'>
                {sintesis.replace(chr(10),'<br>')}
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Resonancias
        st.markdown('<div style="margin-top:1.5rem;">', unsafe_allow_html=True)
        st.markdown('<span class="frontier-label">◈ &nbsp; Resonancias Sagradas (análisis semántico NLP)</span>', unsafe_allow_html=True)
        cols_res = st.columns(min(3, len(resonancias)))
        for i, r in enumerate(resonancias[:3]):
            with cols_res[i]:
                pct = int(r['score']*100)
                color = '#f59e0b' if pct > 60 else '#9d4edd'
                st.markdown(f"""
                <div class="frontier-card" style="border-color:rgba({245 if pct>60 else 157},{158 if pct>60 else 78},{11 if pct>60 else 221},0.3);">
                    <span class="frontier-label">{r['fuente'].split('—')[0].strip()}</span>
                    <div style='font-family:Rajdhani; font-size:1.4rem; color:{color}; margin:0.3rem 0;'>{pct}%</div>
                    <div style='font-family:"EB Garamond",serif; font-style:italic;
                                font-size:0.85rem; color:rgba(233,213,255,0.65); line-height:1.5;'>
                        "{r['texto'][:100]}…"
                    </div>
                </div>
                """, unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)

        # Dato biológico
        st.markdown(f"""
        <div class="frontier-card" style="margin-top:1rem;">
            <span class="frontier-label">🧬 &nbsp; Perspectiva Biológica</span>
            <p class="frontier-text">{bio['dato']}</p>
            <p style='font-family:Rajdhani; font-size:0.85rem; color:rgba(45,212,191,0.65); margin-top:0.5rem;'>
                Patrón: {bio['patron']}
            </p>
        </div>
        """, unsafe_allow_html=True)

    with tab2:
        c1, c2 = st.columns([3, 2])
        with c1:
            st.markdown('<span class="frontier-label">⚛️ &nbsp; Campo Cuántico Generativo</span>', unsafe_allow_html=True)
            st.markdown('<span style="font-family:Rajdhani; font-size:0.75rem; color:rgba(157,78,221,0.5);">Calculado matemáticamente desde el concepto</span>', unsafe_allow_html=True)
            st.plotly_chart(vis_campo_cuantico(pregunta), use_container_width=True, config={'displayModeBar': False})
        with c2:
            st.markdown('<span class="frontier-label">◈ &nbsp; Mapa de Resonancias</span>', unsafe_allow_html=True)
            st.markdown('<span style="font-family:Rajdhani; font-size:0.75rem; color:rgba(157,78,221,0.5);">Similitud semántica ciencia ↔ sabiduría</span>', unsafe_allow_html=True)
            st.plotly_chart(vis_resonancias(resonancias), use_container_width=True, config={'displayModeBar': False})

    with tab3:
        st.markdown('<span class="frontier-label">📄 &nbsp; Papers Científicos Encontrados (arXiv)</span>', unsafe_allow_html=True)
        fig_t = vis_timeline(papers)
        if fig_t:
            st.plotly_chart(fig_t, use_container_width=True, config={'displayModeBar': False})
        for p in papers:
            if p['año'] > 0:
                st.markdown(f"""
                <div class="paper-card">
                    <div class="paper-title">{p['titulo']}</div>
                    <div class="paper-meta">
                        {p['autor']} · {p['año']} · 
                        <a href="{p['url']}" target="_blank" 
                           style="color:rgba(45,212,191,0.6); text-decoration:none;">
                           ver paper →
                        </a>
                    </div>
                    <div style='font-family:"EB Garamond",serif; font-size:0.82rem; 
                                color:rgba(233,213,255,0.5); margin-top:0.4rem; line-height:1.5;'>
                        {p['resumen'][:200]}…
                    </div>
                </div>
                """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  HISTORIAL
# ════════════════════════════════════════════════════════
if st.session_state.historial and not invocar:
    st.markdown('<div style="height:1px; background:linear-gradient(90deg,transparent,rgba(157,78,221,0.2),transparent); margin:2rem 0;"></div>', unsafe_allow_html=True)
    st.markdown('<span class="frontier-label">🧠 &nbsp; Memoria del Exocórtex</span>', unsafe_allow_html=True)

    for i, h in enumerate(reversed(st.session_state.historial[-5:])):
        with st.expander(f"✦  {h['pregunta']}", expanded=(i == 0)):
            st.markdown(f"""
            <div class="synthesis-block">
                {h['sintesis'].replace(chr(10),'<br>')}
            </div>
            """, unsafe_allow_html=True)


# ════════════════════════════════════════════════════════
#  FOOTER SAGRADO
# ════════════════════════════════════════════════════════
st.markdown("""
<div style='text-align:center; padding:3rem 0 1.5rem; margin-top:3rem;
            border-top:1px solid rgba(157,78,221,0.1);'>
    <div style='font-family:"Cinzel Decorative",serif; font-size:0.7rem;
                background:linear-gradient(135deg,#f59e0b,#9d4edd,#2dd4bf);
                -webkit-background-clip:text; -webkit-text-fill-color:transparent;
                letter-spacing:0.3em; text-transform:uppercase;'>
        VÓRTEX · Exocórtex del Arquetipo
    </div>
    <div style='font-family:"EB Garamond",serif; font-style:italic;
                color:rgba(157,78,221,0.35); font-size:0.85rem; margin-top:0.8rem;'>
        "El universo no solo es más extraño de lo que pensamos — es más extraño de lo que podemos pensar."
    </div>
    <div style='font-family:Cinzel,serif; font-size:0.6rem; color:rgba(157,78,221,0.25);
                letter-spacing:0.2em; margin-top:0.4rem;'>— J.B.S. Haldane</div>
    <div style='margin-top:1rem; font-size:1.2rem; color:rgba(157,78,221,0.2);'>✦ ◈ ✦</div>
</div>
""", unsafe_allow_html=True)
