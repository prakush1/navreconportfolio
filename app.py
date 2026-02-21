import streamlit as st
import streamlit.components.v1 as components
import os

st.set_page_config(
    page_title="NAV-AI Engine | PM Portfolio — Prakush Shende",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Global CSS: light white + faint-blue background, clean spacing ──────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

* { font-family: 'Inter', sans-serif; box-sizing: border-box; }

/* ── App background: soft sky-blue to match reference ── */
.stApp {
    background: linear-gradient(160deg, #c8e4fb 0%, #cfe8fc 40%, #c5e2fa 70%, #c8e4fb 100%);
    min-height: 100vh;
}

/* ── Remove Streamlit chrome ── */
#MainMenu { visibility: hidden; }
footer    { visibility: hidden; }
header    { visibility: hidden; }

/* ── Main content area padding ── */
.block-container {
    padding-top: 1.5rem !important;
    padding-bottom: 2rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
    max-width: 100% !important;
}

/* ── Sidebar ── */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #ffffff 0%, #f0f6ff 100%);
    border-right: 1.5px solid rgba(59, 130, 246, 0.15);
    box-shadow: 2px 0 16px rgba(59, 130, 246, 0.06);
    padding-top: 0 !important;
}

section[data-testid="stSidebar"] > div {
    padding-top: 0 !important;
}

section[data-testid="stSidebar"] * {
    color: #1e293b !important;
}

/* ── Sidebar header branding ── */
.sidebar-brand {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b82f6 100%);
    border-radius: 0 0 16px 16px;
    padding: 1.4rem 1.2rem 1.2rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 4px 16px rgba(59, 130, 246, 0.25);
}

.brand-title {
    font-size: 1.05rem;
    font-weight: 800;
    color: #ffffff !important;
    letter-spacing: 0.08em;
    margin-bottom: 0.2rem;
}

.brand-sub {
    font-size: 0.68rem;
    color: rgba(255,255,255,0.75) !important;
    font-weight: 400;
    letter-spacing: 0.04em;
}

.brand-author {
    font-size: 0.76rem;
    color: rgba(255,255,255,0.95) !important;
    font-weight: 600;
    margin-top: 0.4rem;
}

/* ── Nav label ── */
.nav-label {
    font-size: 0.68rem;
    font-weight: 700;
    color: #64748b !important;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    padding: 0 1rem;
    margin-bottom: 0.5rem;
    margin-top: 0.5rem;
}

/* ── Radio buttons (nav items) ── */
.stRadio > label {
    display: none !important;
}

.stRadio [role="radiogroup"] {
    gap: 0.3rem !important;
    display: flex !important;
    flex-direction: column !important;
    padding: 0 0.6rem;
}

.stRadio [data-testid="stMarkdownContainer"] p,
.stRadio label span {
    font-size: 0.84rem !important;
    font-weight: 500 !important;
    color: #334155 !important;
    padding: 0.6rem 0.9rem !important;
    border-radius: 10px !important;
    transition: all 0.2s ease !important;
}

.stRadio label:hover span {
    background: rgba(59, 130, 246, 0.08) !important;
    color: #1d4ed8 !important;
}

/* ── Active radio item ── */
.stRadio label[data-baseweb="radio"] input:checked + div + * {
    color: #1d4ed8 !important;
    font-weight: 600 !important;
}

/* ── Hide radio circles ── */
.stRadio [data-baseweb="radio"] div[role="radio"] {
    display: none !important;
}

/* ── Sidebar footer ── */
.sidebar-footer {
    font-size: 0.66rem;
    color: #94a3b8;
    text-align: center;
    border-top: 1px solid rgba(59, 130, 246, 0.15);
    padding: 1rem 1rem 0.5rem;
    margin: 1.5rem 0.5rem 0;
    line-height: 1.6;
}

/* ── Page title card ── */
.page-header {
    background: linear-gradient(135deg, #1d4ed8 0%, #3b82f6 60%, #60a5fa 100%);
    border-radius: 14px;
    padding: 1.2rem 1.8rem;
    margin-bottom: 1.4rem;
    box-shadow: 0 4px 20px rgba(59, 130, 246, 0.2);
    display: flex;
    align-items: center;
    gap: 1rem;
}

.page-header-icon {
    font-size: 1.8rem;
    line-height: 1;
}

.page-header-title {
    font-size: 1.15rem;
    font-weight: 700;
    color: #ffffff;
    margin: 0;
}

.page-header-sub {
    font-size: 0.72rem;
    color: rgba(255,255,255,0.78);
    margin-top: 0.15rem;
}

/* ── iframe wrapper ── */
.iframe-wrapper {
    background: #ffffff;
    border-radius: 14px;
    border: 1px solid rgba(59, 130, 246, 0.15);
    box-shadow: 0 2px 20px rgba(59, 130, 246, 0.08);
    overflow: hidden;
    padding: 0.5rem;
}

/* ── Back button ── */
div[data-testid="stButton"] button[kind="secondary"],
div[data-testid="stButton"] > button {
    background: rgba(255,255,255,0.75) !important;
    border: 1.5px solid rgba(29, 78, 216, 0.35) !important;
    color: #1d4ed8 !important;
    font-weight: 600 !important;
    font-size: 0.8rem !important;
    border-radius: 10px !important;
    padding: 0.4rem 0.9rem !important;
    transition: all 0.2s !important;
    box-shadow: 0 1px 4px rgba(29,78,216,0.08) !important;
}
div[data-testid="stButton"] > button:hover {
    background: rgba(29, 78, 216, 0.08) !important;
    border-color: #1d4ed8 !important;
    box-shadow: 0 2px 10px rgba(29,78,216,0.15) !important;
}

/* ── Smooth scrollbar ── */
::-webkit-scrollbar { width: 6px; }
::-webkit-scrollbar-track { background: #f1f5f9; }
::-webkit-scrollbar-thumb { background: #bfdbfe; border-radius: 4px; }
::-webkit-scrollbar-thumb:hover { background: #93c5fd; }
</style>
""", unsafe_allow_html=True)

# ── Page registry ────────────────────────────────────────────────────────────
PAGES = {
    "🏠  Portfolio Home":          ("index.html",          1400, "Portfolio Overview"),
    "📋  Phase 1 — PRD":           ("phase1-prd.html",     4200, "Product Requirements Document"),
    "🗺️  Phase 2 — Process Mapping": ("phase2-process.html", 3000, "End-to-End Process Flows"),
    "🗄️  Phase 3 — Data & SQL":    ("phase3-data.html",    3800, "Data Architecture & SQL"),
    "📊  Phase 4 — NAV Dashboard": ("phase4-dashboard.html", 1900, "Live NAV Analytics Dashboard"),
    "🏃  Phase 5 — Agile Stories": ("phase5-agile.html",   4500, "Sprint Backlog & User Stories"),
}

PAGE_KEYS = list(PAGES.keys())

# ── Read ?p= query param to allow homepage card navigation ───────────────────
_PARAM_MAP = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5}
_default_idx = 0
_p = st.query_params.get("p", "")
if _p in _PARAM_MAP:
    _default_idx = _PARAM_MAP[_p]
    st.query_params.clear()   # clean URL after consuming the param

# ── Sidebar ──────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
        <div class="sidebar-brand">
            <div class="brand-title">📊 NAV-AI ENGINE</div>
            <div class="brand-sub">PM / BA Portfolio</div>
            <div class="brand-author">Prakush Shende</div>
        </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="nav-label">Navigation</div>', unsafe_allow_html=True)

    selected = st.radio(
        "Navigate to:",
        PAGE_KEYS,
        index=_default_idx,
        label_visibility="collapsed"
    )

    st.markdown("""
        <div class="sidebar-footer">
            Built by <strong style='color:#64748b'>Prakash Shende</strong><br>
            <span style='color:#3b82f6; font-weight:600'>NAV-AI Engine</span> · PM / BA Portfolio
        </div>
    """, unsafe_allow_html=True)

# ── Main area ────────────────────────────────────────────────────────────────
html_file, height, subtitle = PAGES[selected]
icon = selected.split()[0]
title_text = selected.split("  ", 1)[-1]
is_home = html_file == "index.html"

# Back link — only on phase pages
_back = (
    '<a href="/?p=0" target="_top" style="display:inline-flex;align-items:center;'
    'gap:0.4rem;font-size:0.78rem;font-weight:600;color:rgba(255,255,255,0.85);'
    'text-decoration:none;background:rgba(255,255,255,0.15);'
    'border:1px solid rgba(255,255,255,0.3);border-radius:8px;'
    'padding:0.3rem 0.75rem;margin-right:0.8rem;white-space:nowrap;">&#8592; Home</a>'
    if not is_home else ""
)

# NOTE: NO blank lines inside the HTML string — blank lines terminate markdown HTML blocks
_header_html = (
    f'<div class="page-header">{_back}'
    f'<div class="page-header-icon">{icon}</div>'
    f'<div><div class="page-header-title">{title_text}</div>'
    f'<div class="page-header-sub">{subtitle}</div></div></div>'
)
st.markdown(_header_html, unsafe_allow_html=True)


base_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(base_dir, html_file)

try:
    with open(file_path, "r", encoding="utf-8") as f:
        html_content = f.read()

    st.markdown('<div class="iframe-wrapper">', unsafe_allow_html=True)
    components.html(html_content, height=height, scrolling=True)
    st.markdown('</div>', unsafe_allow_html=True)

except FileNotFoundError:
    st.error(f"⚠️ Page file not found: **{html_file}**")
