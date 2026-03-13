import streamlit as st
import pandas as pd
import os
import joblib

# -----------------------------
# Load trained ML pipeline
# -----------------------------
BASE_DIR = os.path.dirname(os.path.dirname(__file__))
model_path = os.path.join(BASE_DIR, "models", "best_churn_pipeline.pkl")
model = joblib.load(model_path)

# -----------------------------
# App Configuration
# -----------------------------
st.set_page_config(
    page_title="Churn Intelligence",
    page_icon="🔮",
    layout="wide"
)

# -----------------------------
# Custom CSS
# -----------------------------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;600;700;800&family=DM+Sans:wght@300;400;500&display=swap');

*, *::before, *::after { box-sizing: border-box; }

html, body, [data-testid="stAppViewContainer"] {
    background: #0a0a0f;
    color: #e8e4dc;
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(ellipse 80% 50% at 10% 0%, rgba(99,57,199,0.18) 0%, transparent 60%),
        radial-gradient(ellipse 60% 40% at 90% 100%, rgba(20,184,166,0.12) 0%, transparent 55%),
        #0a0a0f;
}

[data-testid="stHeader"] { background: transparent; }
[data-testid="stSidebar"] { display: none; }
.block-container { padding: 2rem 3rem 4rem; max-width: 1100px; margin: 0 auto; }

.hero {
    text-align: center;
    padding: 3.5rem 1rem 2.5rem;
    position: relative;
}
.hero-eyebrow {
    display: inline-block;
    font-family: 'DM Sans', sans-serif;
    font-size: 0.7rem;
    font-weight: 500;
    letter-spacing: 0.22em;
    text-transform: uppercase;
    color: #14b8a6;
    border: 1px solid rgba(20,184,166,0.35);
    border-radius: 50px;
    padding: 0.3rem 1rem;
    margin-bottom: 1.5rem;
}
.hero h1 {
    font-family: 'Syne', sans-serif;
    font-size: clamp(2.4rem, 5vw, 4rem);
    font-weight: 800;
    line-height: 1.1;
    margin: 0 0 1rem;
    background: linear-gradient(135deg, #f0ece4 30%, #a78bfa 75%, #14b8a6 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}
.hero p {
    font-size: 1rem;
    color: rgba(232,228,220,0.55);
    max-width: 480px;
    margin: 0 auto;
    line-height: 1.7;
}

.divider {
    height: 1px;
    background: linear-gradient(90deg, transparent, rgba(167,139,250,0.3), rgba(20,184,166,0.3), transparent);
    margin: 2rem 0;
}

.panel {
    background: rgba(255,255,255,0.03);
    border: 1px solid rgba(255,255,255,0.07);
    border-radius: 16px;
    padding: 1.6rem 1.8rem;
    margin-bottom: 1rem;
    backdrop-filter: blur(8px);
    transition: border-color 0.25s;
}
.panel:hover { border-color: rgba(167,139,250,0.2); }

.panel-title {
    font-family: 'Syne', sans-serif;
    font-size: 0.8rem;
    font-weight: 700;
    letter-spacing: 0.1em;
    text-transform: uppercase;
    color: rgba(232,228,220,0.45);
    margin-bottom: 1.4rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}
.panel-title span {
    display: inline-block;
    width: 6px; height: 6px;
    border-radius: 50%;
    background: #a78bfa;
    flex-shrink: 0;
}

label, .stSelectbox label, .stNumberInput label {
    font-size: 0.78rem !important;
    font-weight: 500 !important;
    color: rgba(232,228,220,0.6) !important;
    letter-spacing: 0.02em !important;
    margin-bottom: 0.2rem !important;
}

[data-testid="stNumberInput"] input,
[data-testid="stSelectbox"] > div > div {
    background: rgba(255,255,255,0.04) !important;
    border: 1px solid rgba(255,255,255,0.1) !important;
    border-radius: 10px !important;
    color: #e8e4dc !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 0.9rem !important;
    transition: border-color 0.2s, background 0.2s !important;
}
[data-testid="stNumberInput"] input:focus,
[data-testid="stSelectbox"] > div > div:focus-within {
    border-color: rgba(167,139,250,0.5) !important;
    background: rgba(167,139,250,0.06) !important;
    box-shadow: 0 0 0 3px rgba(167,139,250,0.08) !important;
    outline: none !important;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(135deg, #6339c7, #a78bfa) !important;
    color: #fff !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 0.85rem 2rem !important;
    font-family: 'Syne', sans-serif !important;
    font-size: 0.95rem !important;
    font-weight: 700 !important;
    letter-spacing: 0.06em !important;
    text-transform: uppercase !important;
    cursor: pointer !important;
    transition: opacity 0.2s, transform 0.15s !important;
    box-shadow: 0 4px 24px rgba(99,57,199,0.35) !important;
}
.stButton > button:hover {
    opacity: 0.88 !important;
    transform: translateY(-1px) !important;
    box-shadow: 0 8px 32px rgba(99,57,199,0.45) !important;
}
.stButton > button:active { transform: translateY(0) !important; }

/* ── Button centering ── */
div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) .stButton {
    display: flex;
    justify-content: center;
}
div[data-testid="stHorizontalBlock"] div[data-testid="column"]:nth-child(2) .stButton > button {
    width: 100% !important;
    max-width: 380px;
    margin: 0 auto;
}

.result-card {
    border-radius: 16px;
    padding: 2rem 2.2rem;
    margin-top: 1.4rem;
    text-align: center;
    position: relative;
    overflow: hidden;
}
.result-card.churn {
    background: linear-gradient(135deg, rgba(239,68,68,0.12), rgba(239,68,68,0.05));
    border: 1px solid rgba(239,68,68,0.28);
}
.result-card.stay {
    background: linear-gradient(135deg, rgba(20,184,166,0.12), rgba(20,184,166,0.05));
    border: 1px solid rgba(20,184,166,0.28);
}
.result-icon { font-size: 2.6rem; margin-bottom: 0.5rem; }
.result-label {
    font-family: 'Syne', sans-serif;
    font-size: 1.4rem;
    font-weight: 800;
    letter-spacing: 0.02em;
    margin-bottom: 0.3rem;
}
.result-card.churn .result-label { color: #f87171; }
.result-card.stay  .result-label { color: #2dd4bf; }
.result-sublabel {
    font-size: 0.82rem;
    color: rgba(232,228,220,0.45);
    margin-bottom: 1.4rem;
}

.prob-wrap { margin-top: 0.8rem; }
.prob-header {
    display: flex;
    justify-content: space-between;
    font-size: 0.75rem;
    color: rgba(232,228,220,0.4);
    margin-bottom: 0.45rem;
}
.prob-track {
    height: 8px;
    background: rgba(255,255,255,0.06);
    border-radius: 99px;
    overflow: hidden;
}
.prob-fill {
    height: 100%;
    border-radius: 99px;
    transition: width 0.8s cubic-bezier(0.4,0,0.2,1);
}
.prob-fill.high { background: linear-gradient(90deg, #ef4444, #f87171); }
.prob-fill.low  { background: linear-gradient(90deg, #0d9488, #2dd4bf); }
.prob-value {
    font-family: 'Syne', sans-serif;
    font-size: 2.2rem;
    font-weight: 800;
    margin-top: 1rem;
}
.prob-value.high { color: #f87171; }
.prob-value.low  { color: #2dd4bf; }

.warn-banner {
    background: rgba(251,191,36,0.08);
    border: 1px solid rgba(251,191,36,0.25);
    border-radius: 10px;
    padding: 0.75rem 1.1rem;
    font-size: 0.78rem;
    color: rgba(251,191,36,0.8);
    margin-top: 1rem;
    text-align: center;
}

.footer {
    text-align: center;
    color: rgba(232,228,220,0.2);
    font-size: 0.72rem;
    padding-top: 3rem;
    letter-spacing: 0.04em;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <div class="hero-eyebrow">AI-Powered Analytics</div>
    <h1>Churn Intelligence</h1>
    <p>Predict customer attrition before it happens — powered by machine learning trained on real banking behaviour.</p>
    <div style="margin-top:1.5rem;font-size:0.72rem;color:rgba(232,228,220,0.28);letter-spacing:0.08em;">
        crafted by <span style="color:rgba(167,139,250,0.7);font-weight:600;">Aashna</span>
    </div>
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)

# ── Country config ────────────────────────────────────────────────────────────
# The model was trained ONLY on France, Germany, Spain.
# All other countries are mapped to the nearest trained country so the
# sklearn ColumnTransformer never sees an unseen label.

ALL_COUNTRIES = sorted([
    # ── Training countries (kept as-is) ──
    "France", "Germany", "Spain",
    # ── Asia-Pacific ──
    "India", "China", "Japan", "South Korea", "Australia", "Singapore",
    "Malaysia", "Indonesia", "Thailand", "Philippines", "Vietnam",
    "Pakistan", "Bangladesh", "Sri Lanka", "Nepal", "New Zealand",
    # ── Europe (non-training) ──
    "United Kingdom", "Italy", "Netherlands", "Belgium", "Switzerland",
    "Austria", "Sweden", "Norway", "Denmark", "Finland", "Portugal",
    "Poland", "Czech Republic", "Romania", "Hungary", "Greece", "Ireland",
    "Croatia", "Slovakia", "Bulgaria", "Serbia", "Ukraine", "Russia",
    # ── Americas ──
    "United States", "Canada", "Brazil", "Mexico", "Argentina",
    "Colombia", "Chile", "Peru", "Ecuador", "Uruguay",
    # ── Middle East & Africa ──
    "UAE", "Saudi Arabia", "Turkey", "Israel", "Iran",
    "South Africa", "Nigeria", "Kenya", "Egypt", "Morocco", "Ghana",
])

# Mapping: non-training country → closest training country
COUNTRY_MAP: dict[str, str] = {
    # Training countries stay unchanged
    "France":         "France",
    "Germany":        "Germany",
    "Spain":          "Spain",

    # Romance / Southern Europe → Spain
    "Italy":          "Spain",
    "Portugal":       "Spain",
    "Romania":        "Spain",
    "Greece":         "Spain",
    "Croatia":        "Spain",
    "Bulgaria":       "Spain",
    "Serbia":         "Spain",
    "Morocco":        "Spain",

    # Germanic / Central-Northern Europe → Germany
    "Austria":        "Germany",
    "Switzerland":    "Germany",
    "Netherlands":    "Germany",
    "Belgium":        "Germany",
    "Sweden":         "Germany",
    "Norway":         "Germany",
    "Denmark":        "Germany",
    "Finland":        "Germany",
    "Poland":         "Germany",
    "Czech Republic": "Germany",
    "Hungary":        "Germany",
    "Slovakia":       "Germany",
    "Ukraine":        "Germany",
    "Russia":         "Germany",

    # Everything else → France
    "United Kingdom": "France",
    "Ireland":        "France",
    "United States":  "France",
    "Canada":         "France",
    "Australia":      "France",
    "New Zealand":    "France",
    "India":          "France",
    "China":          "France",
    "Japan":          "France",
    "South Korea":    "France",
    "Singapore":      "France",
    "Malaysia":       "France",
    "Indonesia":      "France",
    "Thailand":       "France",
    "Philippines":    "France",
    "Vietnam":        "France",
    "Pakistan":       "France",
    "Bangladesh":     "France",
    "Sri Lanka":      "France",
    "Nepal":          "France",
    "Brazil":         "France",
    "Mexico":         "France",
    "Argentina":      "France",
    "Colombia":       "France",
    "Chile":          "France",
    "Peru":           "France",
    "Ecuador":        "France",
    "Uruguay":        "France",
    "UAE":            "France",
    "Saudi Arabia":   "France",
    "Turkey":         "France",
    "Israel":         "France",
    "Iran":           "France",
    "South Africa":   "France",
    "Nigeria":        "France",
    "Kenya":          "France",
    "Egypt":          "France",
    "Ghana":          "France",
}

# ── Input layout ──────────────────────────────────────────────────────────────
col_a, col_b, col_c = st.columns([1, 1, 1], gap="medium")

with col_a:
    st.markdown('<div class="panel"><div class="panel-title"><span></span>Financial Profile</div>', unsafe_allow_html=True)
    credit_score     = st.number_input("Credit Score", min_value=300, max_value=900, value=650)
    balance          = st.number_input("Account Balance ($)", min_value=0.0, value=50000.0, format="%.2f")
    estimated_salary = st.number_input("Estimated Salary ($)", min_value=0.0, value=60000.0, format="%.2f")
    st.markdown('</div>', unsafe_allow_html=True)

with col_b:
    st.markdown('<div class="panel"><div class="panel-title"><span></span>Account Details</div>', unsafe_allow_html=True)
    tenure          = st.number_input("Tenure (Years)", min_value=0, max_value=10, value=5)
    products_number = st.selectbox("Number of Products", [1, 2, 3, 4])
    credit_card     = st.selectbox("Has Credit Card", [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    active_member   = st.selectbox("Active Member",   [1, 0], format_func=lambda x: "Yes" if x == 1 else "No")
    st.markdown('</div>', unsafe_allow_html=True)

with col_c:
    st.markdown('<div class="panel"><div class="panel-title"><span></span>Demographics</div>', unsafe_allow_html=True)
    age     = st.number_input("Age", min_value=18, max_value=100, value=35)
    country = st.selectbox("Country", ALL_COUNTRIES, index=ALL_COUNTRIES.index("India"))
    gender  = st.selectbox("Gender", ["Male", "Female"])
    st.markdown('</div>', unsafe_allow_html=True)

# ── Predict button ────────────────────────────────────────────────────────────
st.markdown("<div style='height:1.2rem'></div>", unsafe_allow_html=True)
col_left, btn_col, col_right = st.columns([1.5, 2, 1.5])
with btn_col:
    predict_clicked = st.button("🔮  Run Prediction")

# ── Result ────────────────────────────────────────────────────────────────────
if predict_clicked:

    # Resolve to a model-known country
    mapped_country     = COUNTRY_MAP.get(country, "France")
    country_was_mapped = mapped_country != country

    input_data = pd.DataFrame({
        "credit_score":     [credit_score],
        "age":              [age],
        "tenure":           [tenure],
        "balance":          [balance],
        "products_number":  [products_number],
        "estimated_salary": [estimated_salary],
        "country":          [mapped_country],
        "gender":           [gender],
        "credit_card":      [credit_card],
        "active_member":    [active_member],
    })

    # ── Feature engineering — mirrors training notebook ───────────────────────
    input_data["age_group"] = pd.cut(
        input_data["age"],
        bins=[0, 30, 45, 60, 100],
        labels=["Young", "Middle", "Senior", "Elder"]
    ).astype(str)

    input_data["tenure_bucket"] = pd.cut(
        input_data["tenure"],
        bins=[-1, 2, 5, 10],
        labels=["New", "Mid", "Loyal"]
    ).astype(str)

    input_data["salary_balance_ratio"] = (
        input_data["estimated_salary"] / (input_data["balance"] + 1)
    )
    input_data["high_balance"]        = (input_data["balance"] > 100000).astype(int)
    input_data["balance_per_product"] = (
        input_data["balance"] / input_data["products_number"]
    )
    # ─────────────────────────────────────────────────────────────────────────

    prediction  = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]
    pct         = probability * 100
    fill_class  = "high" if prediction == 1 else "low"
    card_class  = "churn" if prediction == 1 else "stay"
    icon        = "⚠️" if prediction == 1 else "✅"
    label       = "Likely to Churn" if prediction == 1 else "Likely to Stay"
    sublabel    = (
        "This customer shows elevated churn risk. Consider proactive retention."
        if prediction == 1 else
        "This customer appears stable. Continue current engagement strategy."
    )

    _, res_col, _ = st.columns([1, 2, 1])
    with res_col:
        st.markdown(f"""
        <div class="result-card {card_class}">
            <div class="result-icon">{icon}</div>
            <div class="result-label">{label}</div>
            <div class="result-sublabel">{sublabel}</div>

            <div class="prob-value {fill_class}">{pct:.1f}%</div>
            <div style="font-size:0.72rem;color:rgba(232,228,220,0.35);margin-bottom:1rem;">
                churn probability
            </div>

            <div class="prob-wrap">
                <div class="prob-header"><span>0%</span><span>100%</span></div>
                <div class="prob-track">
                    <div class="prob-fill {fill_class}" style="width:{pct:.1f}%"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)

        # Transparent notice when a country was approximated
        if country_was_mapped:
            st.markdown(
                f'<div class="warn-banner">ℹ️ <b>{country}</b> is not in the training data — '
                f'approximated as <b>{mapped_country}</b> for this prediction.</div>',
                unsafe_allow_html=True
            )

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="divider" style="margin-top:3rem"></div>
<div class="footer">© 2026 Aashna &nbsp;·&nbsp; Churn Intelligence &nbsp;·&nbsp; All rights reserved</div>
""", unsafe_allow_html=True)