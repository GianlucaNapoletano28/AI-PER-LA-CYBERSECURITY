import streamlit as st
import pickle
import pandas as pd
import math
from collections import Counter

with open("model.pkl", "rb") as f:
    rf = pickle.load(f)

def extract_features(pwd):
    pwd = str(pwd)
    n = len(pwd)
    if n == 0:
        return {k: 0 for k in ["length","has_upper","has_lower",
                                "has_digit","has_special","unique_chars",
                                "char_diversity","digit_ratio","special_ratio","entropy"]}
    freq = Counter(pwd)
    entropy = -sum((c/n)*math.log2(c/n) for c in freq.values())
    return {
        "length":        n,
        "has_upper":     int(any(c.isupper() for c in pwd)),
        "has_lower":     int(any(c.islower() for c in pwd)),
        "has_digit":     int(any(c.isdigit() for c in pwd)),
        "has_special":   int(any(not c.isalnum() for c in pwd)),
        "unique_chars":  len(freq),
        "char_diversity": len(freq) / n,
        "digit_ratio":   sum(c.isdigit() for c in pwd) / n,
        "special_ratio": sum(not c.isalnum() for c in pwd) / n,
        "entropy":       entropy,
    }

st.set_page_config(page_title="Password Strength Checker", page_icon="🔐", layout="centered")

st.markdown("""
<style>
    .stApp { background: #0d1117; }
    #MainMenu, footer, header { visibility: hidden; }

    .stTextInput > div > div > input {
        background: #161b22;
        border: 1px solid #30363d;
        color: #e6edf3;
        border-radius: 8px;
        font-size: 15px;
        padding: 10px 14px;
        transition: border-color .15s, box-shadow .15s;
    }
    .stTextInput > div > div > input:focus {
        border-color: #3d8b6e;
        box-shadow: 0 0 0 3px rgba(61,139,110,.12);
        outline: none;
    }
    .stTextInput > label {
        color: #7d8590 !important;
        font-size: 12px !important;
        font-weight: 500;
        letter-spacing: .06em;
        text-transform: uppercase;
    }

    [data-testid="metric-container"] {
        background: #161b22;
        border: 1px solid #21262d;
        border-radius: 8px;
        padding: 12px 16px;
    }
    [data-testid="metric-container"] label {
        color: #7d8590 !important;
        font-size: 11px !important;
        font-weight: 500;
        letter-spacing: .05em;
        text-transform: uppercase;
    }
    [data-testid="stMetricValue"] {
        color: #e6edf3 !important;
        font-size: 17px !important;
        font-weight: 600;
    }

    hr { border-color: #21262d !important; margin: 20px 0 !important; }

    .label-tag {
        display: inline-block;
        color: #7d8590;
        font-size: 11px;
        font-weight: 500;
        letter-spacing: .06em;
        text-transform: uppercase;
        margin-bottom: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div style="
    display:flex;
    align-items:center;
    justify-content:space-between;
    padding:14px 20px;
    background:#161b22;
    border:1px solid #21262d;
    border-radius:10px;
    margin-bottom:32px;
    gap:16px;
    flex-wrap:wrap;
">
    <div>
        <div style="color:#7d8590; font-size:11px; font-weight:500; letter-spacing:.06em; text-transform:uppercase; margin-bottom:5px">
            Ing. Scienze Informatiche per la Cybersecurity &nbsp;·&nbsp; A.A. 2025/2026
        </div>
        <div style="color:#e6edf3; font-weight:600; font-size:15px;">Gianluca Napoletano</div>
        <div style="color:#7d8590; font-size:12px; margin-top:3px;">
            Password Strength Estimation &nbsp;·&nbsp; Random Forest, 100 alberi
        </div>
    </div>
    <div style="text-align:right; flex-shrink:0">
        <div style="color:#7d8590; font-size:11px; font-weight:500; letter-spacing:.06em; text-transform:uppercase; margin-bottom:4px">
            Accuracy
        </div>
        <div style="color:#3d8b6e; font-weight:700; font-size:22px; font-family:monospace; letter-spacing:.02em">
            93.01%
        </div>
        <div style="color:#7d8590; font-size:11px; margin-top:2px;">PWLDS · 15M password</div>
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<h1 style="color:#e6edf3; font-size:26px; font-weight:700; margin:0 0 6px 0; line-height:1.2">
    Password Strength Checker
</h1>
<p style="color:#7d8590; font-size:14px; margin:0 0 28px 0;">
    Digita una password per analizzarne la robustezza.
</p>
""", unsafe_allow_html=True)

pwd = st.text_input("Password", type="password", placeholder="Inserisci una password...")

if pwd:
    features = pd.DataFrame([extract_features(pwd)])
    livello  = rf.predict(features)[0]
    proba    = rf.predict_proba(features)[0]

    etichette = ["Molto debole", "Debole", "Discreta", "Robusta", "Molto robusta"]
    colori    = ["#cf4a4a", "#c97a35", "#b8952e", "#3d8b6e", "#2a7a8a"]
    bg_colori = ["#2a1a1a", "#281e14", "#221e0f", "#0f221a", "#0d1e24"]

    st.markdown(f"""
    <div style="
        background:{bg_colori[livello]};
        border:1px solid {colori[livello]}33;
        border-radius:10px;
        padding:18px 22px;
        margin:4px 0 20px 0;
        display:flex;
        align-items:center;
        justify-content:space-between;
        gap:16px;
    ">
        <div>
            <div style="color:#7d8590; font-size:11px; font-weight:500; letter-spacing:.06em; text-transform:uppercase; margin-bottom:6px">
                Livello
            </div>
            <div style="color:{colori[livello]}; font-size:28px; font-weight:700; line-height:1; letter-spacing:-.01em">
                {etichette[livello]}
            </div>
        </div>
        <div style="text-align:right">
            <div style="color:#7d8590; font-size:11px; font-weight:500; letter-spacing:.06em; text-transform:uppercase; margin-bottom:6px">
                Punteggio
            </div>
            <div style="color:{colori[livello]}; font-size:28px; font-weight:700; font-family:monospace; line-height:1">
                {(livello+1)*20}%
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(f"""
    <div style="background:#21262d; border-radius:4px; height:5px; width:100%; margin-bottom:28px;">
        <div style="
            background:{colori[livello]};
            width:{(livello+1)*20}%;
            height:5px;
            border-radius:4px;
        "></div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown('<div class="label-tag">Analisi</div>', unsafe_allow_html=True)

    feat = extract_features(pwd)
    col1, col2 = st.columns(2)
    with col1:
        st.metric("Lunghezza",        feat["length"])
        st.metric("Caratteri unici",  feat["unique_chars"])
        st.metric("Entropia",         f"{feat['entropy']:.2f}")
        st.metric("Maiuscole",        "Sì" if feat["has_upper"]   else "No")
        st.metric("Cifre",            "Sì" if feat["has_digit"]   else "No")
    with col2:
        st.metric("Simboli",          "Sì" if feat["has_special"] else "No")
        st.metric("Ratio cifre",      f"{feat['digit_ratio']:.2f}")
        st.metric("Ratio simboli",    f"{feat['special_ratio']:.2f}")
        st.metric("Diversità charset",f"{feat['char_diversity']:.2f}")

    st.markdown('<div class="label-tag" style="margin-top:24px">Confidenza</div>', unsafe_allow_html=True)

    for i, (et, p) in enumerate(zip(etichette, proba)):
        active = i == livello
        text_color  = "#e6edf3" if active else "#4a5568"
        bar_opacity = "1"       if active else "0.35"
        pct_color   = "#c9d1d9" if active else "#4a5568"
        st.markdown(f"""
        <div style="display:flex; align-items:center; gap:12px; margin:5px 0;">
            <span style="width:96px; font-size:12px; color:{text_color}; font-weight:{'600' if active else '400'}">
                {et}
            </span>
            <div style="background:#21262d; border-radius:3px; height:4px; flex:1;">
                <div style="
                    background:{colori[i]};
                    width:{p*100:.1f}%;
                    height:4px;
                    border-radius:3px;
                    opacity:{bar_opacity};
                "></div>
            </div>
            <span style="font-size:12px; font-family:monospace; width:40px; text-align:right; color:{pct_color}">
                {p*100:.1f}%
            </span>
        </div>
        """, unsafe_allow_html=True)
