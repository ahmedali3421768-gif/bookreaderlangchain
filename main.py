import streamlit as st
from src.chain import rag_chain

# ─── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Book RAG Assistant",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@600;700&family=Inter:wght@300;400;500;600&display=swap');

/* ── Base reset ── */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #0F1117;
    color: #E8E3D9;
}

/* ── Hide Streamlit chrome ── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 3rem 2rem 4rem 2rem;
    max-width: 860px;
    margin: 0 auto;
}

/* ── Hero header ── */
.hero {
    text-align: center;
    padding: 4rem 0 2.8rem;
    border-bottom: 1px solid #2A2D36;
    margin-bottom: 2.8rem;
}
.hero-eyebrow {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #D4AF62;
    margin-bottom: 1.1rem;
    display: block;
    opacity: 0.85;
}
.hero h1 {
    font-family: 'Playfair Display', Georgia, serif;
    font-size: 2.9rem;
    font-weight: 700;
    margin: 0 0 0.6rem;
    letter-spacing: -0.5px;
    line-height: 1.12;
    background: linear-gradient(135deg, #F5EDD6 20%, #D4AF62 60%, #F0E4BC 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    filter: drop-shadow(0 0 28px rgba(212, 175, 98, 0.35));
}
.hero p {
    font-size: 1rem;
    color: #6A6878;
    font-weight: 300;
    margin: 0;
    letter-spacing: 0.02em;
}

/* ── Input label ── */
.input-label {
    font-size: 0.78rem;
    font-weight: 600;
    letter-spacing: 0.12em;
    text-transform: uppercase;
    color: #D4AF62;
    margin-bottom: 0.5rem;
    display: block;
}

/* ── Text input ── */
.stTextInput > div > div > input {
    background: #181B24 !important;
    border: 1.5px solid #2A2D36 !important;
    border-radius: 10px !important;
    color: #E8E3D9 !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 1rem !important;
    padding: 0.85rem 1.1rem !important;
    transition: border-color 0.2s ease, box-shadow 0.2s ease;
}
.stTextInput > div > div > input:focus {
    border-color: #D4AF62 !important;
    box-shadow: 0 0 0 3px rgba(212, 175, 98, 0.12) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder {
    color: #4A4D5A !important;
}

/* ── Button ── */
.stButton > button {
    background: linear-gradient(135deg, #D4AF62 0%, #B8922A 100%) !important;
    color: #0F1117 !important;
    border: none !important;
    border-radius: 10px !important;
    font-family: 'Inter', sans-serif !important;
    font-size: 0.9rem !important;
    font-weight: 600 !important;
    letter-spacing: 0.04em !important;
    padding: 0.75rem 2rem !important;
    cursor: pointer !important;
    transition: opacity 0.2s ease, transform 0.15s ease !important;
    width: 100% !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* ── Spinner ── */
.stSpinner > div {
    border-top-color: #D4AF62 !important;
}

/* ── Answer card ── */
.answer-card {
    background: #181B24;
    border: 1px solid #2A2D36;
    border-left: 3px solid #D4AF62;
    border-radius: 12px;
    padding: 1.8rem 2rem;
    margin-top: 2rem;
    animation: fadeUp 0.35s ease both;
}
.answer-card-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.14em;
    text-transform: uppercase;
    color: #D4AF62;
    margin-bottom: 0.9rem;
    display: flex;
    align-items: center;
    gap: 0.4rem;
}
.answer-card-body {
    font-size: 1.02rem;
    line-height: 1.75;
    color: #D4C9B0;
    font-weight: 300;
}

/* ── Error card ── */
.error-card {
    background: #1E1218;
    border: 1px solid #3D1F2A;
    border-left: 3px solid #C0506A;
    border-radius: 12px;
    padding: 1.4rem 1.8rem;
    margin-top: 1.8rem;
    color: #E8A0AC;
    font-size: 0.95rem;
    line-height: 1.6;
}
.error-card strong {
    color: #C0506A;
    display: block;
    margin-bottom: 0.3rem;
    font-size: 0.78rem;
    letter-spacing: 0.1em;
    text-transform: uppercase;
}

/* ── Fade-up animation ── */
@keyframes fadeUp {
    from { opacity: 0; transform: translateY(12px); }
    to   { opacity: 1; transform: translateY(0); }
}

/* ── Footer ── */
.footer {
    text-align: center;
    margin-top: 4rem;
    padding-top: 1.5rem;
    border-top: 1px solid #1E2028;
    color: #3A3D4A;
    font-size: 0.78rem;
    letter-spacing: 0.05em;
}
</style>
""", unsafe_allow_html=True)

# ─── Hero ─────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <span class="hero-eyebrow">Knowledge Assistant</span>
    <h1>Ask the Library</h1>
    <p>Precise answers drawn from your uploaded books.</p>
</div>
""", unsafe_allow_html=True)

# ─── Input area ───────────────────────────────────────────────────────────────
st.markdown('<span class="input-label">Your question</span>', unsafe_allow_html=True)

question = st.text_input(
    label="question",
    placeholder="e.g. What does the author say about resilience in Chapter 4?",
    label_visibility="collapsed",
)

ask_clicked = st.button("Search the library →")

# ─── Logic ────────────────────────────────────────────────────────────────────
if ask_clicked:
    if not question.strip():
        st.markdown("""
        <div class="error-card">
            <strong>Empty question</strong>
            Type a question above before searching.
        </div>
        """, unsafe_allow_html=True)
    else:
        with st.spinner("Searching your book knowledge base…"):
            try:
                response = rag_chain.invoke(question)
                answer = response.content if hasattr(response, "content") else str(response)

                st.markdown(f"""
                <div class="answer-card">
                    <div class="answer-card-label">⚡ Answer</div>
                    <div class="answer-card-body">{answer}</div>
                </div>
                """, unsafe_allow_html=True)

            except Exception as e:
                st.markdown(f"""
                <div class="error-card">
                    <strong>Something went wrong</strong>
                    {str(e)}
                </div>
                """, unsafe_allow_html=True)

# ─── Footer ───────────────────────────────────────────────────────────────────
st.markdown('<div class="footer">Book RAG Assistant · Powered by your library</div>', unsafe_allow_html=True)