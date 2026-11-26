"""Thème blanc + orange « jeu » pour Churn Quest.

Appeler inject_theme() juste après st.set_page_config().
Couleurs explicites pour rester lisible même si le navigateur force le mode sombre.
"""
from pathlib import Path

import streamlit as st

_FONTS = Path(__file__).resolve().parent / "assets" / "fonts"


CSS = r"""
/* ====== Churn Quest — thème blanc + orange ====== */
@font-face {
  font-family: "Orbitron";
  src: local("Orbitron"), local("Orbitron-Bold");
  font-weight: 700 900;
  font-display: swap;
}

:root, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stMain"] {
  --cq-bg: #fffaf5;
  --cq-bg-2: #fff1e6;
  --cq-orange: #f97316;
  --cq-orange-deep: #ea580c;
  --cq-amber: #fbbf24;
  --cq-text: #1f2937;
  --cq-muted: #4b5563;
  --text-color: #1f2937 !important;
  --background-color: #fffaf5 !important;
  --secondary-background-color: #fff1e6 !important;
  --primary-color: #f97316 !important;
  --text-color-faded: #4b5563 !important;
  color-scheme: light !important;
}

.stApp {
  background-color: #fffaf5 !important;
  background-image:
    radial-gradient(ellipse at 12% 0%, rgba(251,191,36,.28) 0%, transparent 46%),
    radial-gradient(ellipse at 88% 8%, rgba(249,115,22,.14) 0%, transparent 42%),
    radial-gradient(ellipse at 50% 110%, rgba(255,237,213,.8) 0%, transparent 48%);
  background-attachment: fixed;
  color: #1f2937 !important;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], .main, .block-container {
  color: #1f2937 !important;
  background-color: transparent !important;
}
[data-testid="stHeader"] { background: rgba(255,250,245,.88) !important; }
.block-container { padding-top: 1.6rem; max-width: 1150px; }

h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3 {
  font-family: "Orbitron", "Trebuchet MS", "Segoe UI", Arial, sans-serif !important;
  color: #1f2937 !important;
  letter-spacing: .02em;
}
.titre-app {
  margin: 0 0 4px !important;
  display: flex; align-items: center; justify-content: center; gap: 12px;
  flex-wrap: wrap; text-align: center; width: 100%;
  font-size: 2.6rem !important;
  color: #1f2937 !important;
  text-shadow: 0 2px 0 #fff, 0 6px 16px rgba(249,115,22,.18);
}
.titre-app .ico { vertical-align: middle; filter: drop-shadow(0 2px 0 rgba(234,88,12,.25)); }

/* boutons orange, rebond au survol */
.stButton > button, .stDownloadButton > button, .stFormSubmitButton > button {
  border-radius: 999px !important; font-weight: 700 !important; border: 0 !important;
  background: linear-gradient(180deg, #fb923c, #f97316) !important; color: #fff !important;
  box-shadow: 0 5px 0 #c2410c, 0 8px 16px rgba(249,115,22,.28) !important;
  transition: transform .12s cubic-bezier(.2,1.4,.3,1), box-shadow .12s, filter .12s;
  padding: .55rem 1.3rem !important;
  font-size: 15px !important;
}
.stButton > button:hover, .stDownloadButton > button:hover, .stFormSubmitButton > button:hover {
  transform: translateY(-4px) scale(1.04);
  filter: brightness(1.05);
  box-shadow: 0 8px 0 #c2410c, 0 14px 22px rgba(249,115,22,.32) !important;
}
.stButton > button:active, .stDownloadButton > button:active, .stFormSubmitButton > button:active {
  transform: translateY(3px) scale(.98);
  box-shadow: 0 2px 0 #c2410c, 0 4px 10px rgba(249,115,22,.2) !important;
}
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"],
[class*="st-key-niveau_"] button[kind="primary"] { color: #fff !important; }
.stButton > button[kind="secondary"], .stDownloadButton > button[kind="secondary"],
[class*="st-key-niveau_"] button[kind="secondary"] {
  background: linear-gradient(180deg, #ffffff, #fff7ed) !important;
  color: #ea580c !important;
  border: 2px solid #fb923c !important;
  box-shadow: 0 5px 0 #fdba74, 0 8px 16px rgba(249,115,22,.12) !important;
}

/* cartes / titres de niveau */
.carte-jeu {
  background: #ffffff; color: #1f2937;
  border-radius: 28px; padding: 22px 26px;
  box-shadow: 0 10px 28px rgba(234,88,12,.10);
  border: 3px solid #fdba74; margin-bottom: 14px;
}
.titre-niveau { display: flex; align-items: center; gap: 12px; font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.titre-niveau h2 { margin: 0 !important; padding: 0 !important; font-size: 1.7rem !important; color: #1f2937 !important; }
.pastille {
  background: linear-gradient(180deg, #fbbf24, #f97316);
  color: #fff !important; font-weight: 900; border-radius: 999px;
  padding: 4px 14px; box-shadow: 0 3px 0 #c2410c, 0 4px 10px rgba(249,115,22,.3);
  font-size: .95rem; animation: pop .5s ease-out;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif;
}
.sous-titre { color: #4b5563 !important; margin: 4px 0 6px; font-size: 1.02rem; }

/* conteneur du niveau */
[class*="st-key-niveau_av"] { animation: glisseHaut .65s cubic-bezier(.2,.9,.3,1.15) both; }
[class*="st-key-niveau_ar"] { animation: glisseBas .65s cubic-bezier(.2,.9,.3,1.15) both; }
[class*="st-key-niveau_"] {
  background: #ffffff !important;
  border-radius: 30px; padding: 18px 22px 22px;
  box-shadow: 0 12px 32px rgba(234,88,12,.12);
  border: 3px solid #fdba74 !important;
  color: #1f2937 !important;
}
[class*="st-key-niveau_"] h1,
[class*="st-key-niveau_"] h2,
[class*="st-key-niveau_"] h3,
[class*="st-key-niveau_"] p,
[class*="st-key-niveau_"] span,
[class*="st-key-niveau_"] label,
[class*="st-key-niveau_"] div { color: #1f2937; }
[class*="st-key-niveau_"] .pastille { color: #fff !important; }
[class*="st-key-niveau_"] .sous-titre { color: #4b5563 !important; }
[class*="st-key-niveau_"] .bulle { color: #1f2937 !important; background: #ffffff !important; }
@keyframes glisseHaut { 0% { opacity: 0; transform: translate(70px, 120px) scale(.94) rotate(1.5deg); } 100% { opacity: 1; transform: none; } }
@keyframes glisseBas { 0% { opacity: 0; transform: translate(-70px, -100px) scale(.94) rotate(-1.5deg); } 100% { opacity: 1; transform: none; } }

/* barre d'XP + pastilles de niveau */
.xp { background: #ffedd5; border-radius: 999px; height: 22px; overflow: hidden; position: relative; box-shadow: inset 0 2px 4px rgba(194,65,12,.12); }
.xp > div { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #fbbf24, #f97316, #fbbf24);
  background-size: 200% 100%; animation: brille 2.5s linear infinite, remplit 1s ease-out; }
.xp span { position: absolute; inset: 0; text-align: center; font-size: .85rem; font-weight: 800; color: #1f2937 !important; line-height: 22px; }
@keyframes brille { to { background-position: -200% 0; } }
@keyframes remplit { from { width: 0 !important; } }
.etapes { display: flex; gap: 6px; margin: 8px 0 2px; flex-wrap: wrap; }
.etape { width: 34px; height: 34px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 800;
  background: #ffe4cc; color: #9a8a7a; font-size: .9rem; border: 2px solid #fdba74; }
.etape.ok { background: #f97316; color: #fff; border-color: #ea580c; box-shadow: 0 3px 0 #c2410c; }
.etape.ici { background: #fbbf24; color: #7c2d12; border-color: #f59e0b; animation: pulse 1.2s infinite; }
@keyframes pulse { 0%,100% { box-shadow: 0 0 0 0 rgba(249,115,22,.45); } 50% { box-shadow: 0 0 0 9px rgba(249,115,22,0); } }

/* badges : débloqués orange, verrouillés gris */
.badges { display: flex; flex-wrap: wrap; gap: 8px; }
.badge { background: #ffffff; border-radius: 16px; padding: 6px 10px; font-size: 14px !important;
  border: 2px solid #fdba74; color: #1f2937; display: inline-flex; align-items: center; gap: 6px;
  position: relative; overflow: hidden; }
.badge .ico { color: #f97316; }
.badge.off { opacity: 1 !important; filter: none !important;
  background: #f3f4f6 !important; color: #6b7280 !important; border-color: #d1d5db !important; }
.badge.off .ico, .badge.off .ico * { color: #6b7280 !important; }
.badge:not(.off) { background: #fff7ed !important; color: #1f2937 !important; border-color: #f97316 !important;
  box-shadow: 0 2px 8px rgba(249,115,22,.18); }
.badge:not(.off) .ico, .badge:not(.off) .ico * { color: #ea580c !important; }
.badge:not(.off)::after {
  content: ""; position: absolute; top: 0; left: -40%; width: 30%; height: 100%;
  background: linear-gradient(90deg, transparent, rgba(251,191,36,.55), transparent);
  animation: eclat 2.8s ease-in-out infinite;
}
.badge.new { animation: pop .6s ease-out; border-color: #fbbf24 !important; box-shadow: 0 0 12px rgba(251,191,36,.55); }
@keyframes eclat { 0% { left: -40%; } 60%,100% { left: 120%; } }
@keyframes pop { 0% { transform: scale(.3); opacity: 0; } 70% { transform: scale(1.15); } 100% { transform: scale(1); opacity: 1; } }

/* résultat — jauge : vert / ambre / rouge restent parlants */
.verdict { border-radius: 26px; padding: 18px 22px; color: #fff; font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; animation: pop .7s ease-out; }
.verdict.reste { background: linear-gradient(135deg, #34d399, #059669); box-shadow: 0 6px 0 #047857, 0 8px 16px rgba(5,150,105,.25); }
.verdict.part { background: linear-gradient(135deg, #fb923c, #dc2626); box-shadow: 0 6px 0 #991b1b, 0 8px 16px rgba(220,38,38,.25); }
.verdict h2 { color: #fff !important; margin: 0 !important; padding: 0 !important; display: flex; align-items: center; gap: 10px; }
.verdict, .verdict h2, .verdict div, .verdict span, .verdict * { color: #fff !important; }
.jauge { position: relative; text-align: center; max-width: 360px; margin: auto; }
.jauge-valeur { font-size: 2.2rem !important; font-weight: 900; color: #1f2937 !important; margin-top: 4px !important; position: relative; z-index: 1;
  animation: pop 1s ease-out; font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.jauge text { fill: #1f2937 !important; font-size: 14px; }
.indice { background: #fff7ed !important; color: #1f2937 !important; border-radius: 14px; padding: 8px 12px; margin: 6px 0;
  border-left: 6px solid #f97316; }
.indice.monte { border-left-color: #dc2626; }
.indice.baisse { border-left-color: #059669; }
.indice .ico { margin-right: 4px; }
.indice.monte .ico { color: #dc2626; }
.indice.baisse .ico { color: #059669; }
.point-risque { display: inline-block; width: 12px; height: 12px; border-radius: 50%; margin: 0 6px -1px 2px; border: 2px solid #fff; }
.point-risque.vert { background: #10b981; }
.point-risque.jaune { background: #fbbf24; }
.point-risque.orange { background: #f97316; }
.point-risque.rouge { background: #dc2626; }
.bloc-verdict { display: flex; flex-direction: column; align-items: stretch; gap: 16px; width: 100%; }
.bloc-verdict .jauge { width: 100%; max-width: 380px; margin: 0 auto; position: relative; z-index: 1; overflow: visible; }
.bloc-verdict .verdict { position: relative; z-index: 1; margin-top: 4px; width: 100%; box-sizing: border-box; }

/* scène du bonhomme + cadre vidéo (fond blanc, lueur orange) */
.scene-bonhomme { position: relative; display: flex; flex-direction: column; align-items: center; }
.bonhomme { overflow: visible; filter: drop-shadow(0 6px 10px rgba(234,88,12,.15)); }
.bulle { background: #ffffff; border: 3px solid #f97316; border-radius: 20px; padding: 8px 14px; font-weight: 700; color: #1f2937;
  position: relative; margin-bottom: 8px; max-width: 260px; text-align: center; animation: pop .6s ease-out;
  font-family: "Trebuchet MS", "Segoe UI", Arial, sans-serif; box-shadow: 0 4px 12px rgba(249,115,22,.15); }
.bulle:after { content: ""; position: absolute; bottom: -12px; left: 50%; margin-left: -10px; border: 10px solid transparent; border-top-color: #f97316; border-bottom: 0; }
.scene-video, .scene-bonhomme { animation: entreWow .7s cubic-bezier(.2, 1.2, .3, 1) both; }
@keyframes entreWow { 0% { opacity: 0; transform: scale(.86) translateY(16px); } 100% { opacity: 1; transform: none; } }
.cadre-clip {
  position: relative; width: var(--taille, 250px); max-width: 100%;
  margin: 0 auto;
  background: #ffffff; border-radius: 28px; overflow: visible;
  box-shadow: 0 8px 24px rgba(234,88,12,.18), 0 0 0 3px #fdba74;
}
.clip-bonhomme {
  width: 100%; height: auto; max-height: 480px; display: block;
  background: #ffffff; border-radius: 28px; mix-blend-mode: multiply;
  object-fit: contain;
}
.scene-video, .scene-bonhomme { width: 100%; align-items: center; }
.particules { position: absolute; inset: -12px; pointer-events: none; overflow: visible; z-index: 2; }
.particules span {
  position: absolute; width: 7px; height: 7px; border-radius: 50%;
  background: radial-gradient(circle, #fff 0%, #f97316 55%, transparent 100%);
  left: calc(8% + (var(--i) * 11%));
  bottom: 8%;
  animation: particule 2.6s ease-in-out infinite;
  animation-delay: calc(var(--i) * .28s);
}
@keyframes particule {
  0%, 100% { transform: translateY(8px) scale(.5); opacity: .15; }
  45% { transform: translateY(-90px) scale(1.1); opacity: .9; }
}

/* animations du bonhomme */
.anim-respire { animation: respire 2.6s ease-in-out infinite; }
@keyframes respire { 50% { transform: translateY(-4px); } }
.anim-hoche { animation: hoche 2.2s ease-in-out infinite; }
@keyframes hoche { 0%,100% { transform: rotate(-3deg); } 50% { transform: rotate(4deg); } }
.anim-regarde { animation: regarde 3.4s ease-in-out infinite; }
@keyframes regarde { 0%,100% { transform: rotate(-5deg); } 50% { transform: rotate(6deg); } }
.anim-salut { animation: salut .9s ease-in-out infinite; }
@keyframes salut { 0%,100% { transform: rotate(-18deg); } 50% { transform: rotate(18deg); } }
.anim-leve { animation: leve 1.8s ease-in-out infinite; }
@keyframes leve { 0%,100% { transform: rotate(-7deg); } 50% { transform: rotate(7deg); } }
.anim-pointe { animation: pointe 1s ease-in-out infinite; }
@keyframes pointe { 0%,100% { transform: rotate(0deg); } 50% { transform: rotate(-9deg); } }
.anim-penche-d { animation: penche 2.4s ease-in-out infinite; transform-origin: 120px 262px; }
@keyframes penche { 0%,100% { transform: rotate(0deg); } 50% { transform: rotate(3deg); } }
.anim-tel { animation: tel 1.6s ease-in-out infinite; }
@keyframes tel { 0%,100% { transform: rotate(-4deg); } 50% { transform: rotate(4deg); } }
.anim-balance { animation: balance 2s ease-in-out infinite; }
@keyframes balance { 0%,100% { transform: rotate(-6deg); } 50% { transform: rotate(6deg); } }

/* icônes */
.ico { vertical-align: -3px; flex-shrink: 0; }
h2.joueur { color: #1f2937 !important; margin-bottom: 0 !important; display: flex; align-items: center; gap: 10px; }
.liste-ico { list-style: none; padding-left: 0; }
.liste-ico li { display: flex; align-items: center; gap: 10px; margin: 4px 0; }
.liste-ico .ico { color: #f97316; }
.etape .ico { vertical-align: middle; }

/* lisibilité forcée — texte foncé partout, même en « dark » navigateur */
h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] strong,
.titre-niveau h2, .titre-app, .sous-titre, .jauge-valeur {
  color: #1f2937 !important;
}
.sous-titre { color: #4b5563 !important; }

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] span,
label[data-testid="stWidgetLabel"],
[data-testid="stRadio"] p, [data-testid="stRadio"] label, [data-testid="stRadio"] span,
[data-testid="stCheckbox"] p, [data-testid="stCheckbox"] label, [data-testid="stCheckbox"] span,
[data-testid="stSlider"] p, [data-testid="stSlider"] label, [data-testid="stSlider"] span,
[data-testid="stSelectSlider"] p, [data-testid="stSelectSlider"] label, [data-testid="stSelectSlider"] span,
[data-testid="stNumberInput"] p, [data-testid="stNumberInput"] label,
[data-testid="stSelectbox"] p, [data-testid="stSelectbox"] label,
[data-testid="stTextInput"] p, [data-testid="stTextInput"] label,
[data-testid="stFileUploader"] p, [data-testid="stFileUploader"] label, [data-testid="stFileUploader"] span,
[data-testid="stTickBarMin"], [data-testid="stTickBarMax"],
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p {
  color: #1f2937 !important;
}

/* champs de saisie */
.stApp input, .stApp textarea, .stApp select,
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-testid="stTextInput"] [data-baseweb="input"],
[data-baseweb="input"],
[data-baseweb="input"] > div,
[data-baseweb="select"] > div,
[data-baseweb="select"] input,
[data-baseweb="select"] span,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background-color: #ffffff !important;
  color: #1f2937 !important;
  caret-color: #f97316 !important;
  border-color: #fdba74 !important;
}
[data-baseweb="select"] svg, [data-baseweb="select"] svg * { fill: #ea580c !important; color: #ea580c !important; stroke: #ea580c !important; }
[data-baseweb="popover"], [data-baseweb="menu"], [data-baseweb="popover"] ul,
ul[role="listbox"], li[role="option"] {
  background-color: #ffffff !important;
  color: #1f2937 !important;
}
li[role="option"]:hover, li[role="option"][aria-selected="true"] {
  background-color: #fff7ed !important;
  color: #1f2937 !important;
}

/* onglets, expanders, métriques, tableaux */
[data-testid="stTabs"] button, button[data-testid="stTab"],
[data-testid="stTabs"] [data-baseweb="tab"] {
  color: #4b5563 !important;
  font-size: 14px !important;
}
[data-testid="stTabs"] button[aria-selected="true"],
[data-testid="stTabs"] [aria-selected="true"] {
  color: #ea580c !important;
}
[data-testid="stTabs"] [role="tablist"] { justify-content: center !important; border-bottom-color: #fdba74 !important; }
[data-testid="stExpander"] summary, [data-testid="stExpander"] p, [data-testid="stExpander"] span,
[data-testid="stMetricValue"], [data-testid="stMetricLabel"], [data-testid="stMetricDelta"],
[data-testid="stDataFrame"], [data-testid="stTable"] { color: #1f2937 !important; }
[data-testid="stExpander"] {
  background: #ffffff !important;
  border: 1px solid #fdba74 !important;
  border-radius: 16px !important;
}
[data-testid="stMetric"] { color: #1f2937 !important; }
[data-testid="stAlert"] { color: #1f2937 !important; }
[data-testid="stDataFrame"] { background: #ffffff !important; }

/* toasts */
[data-testid="stToast"] {
  background: #ffffff !important;
  color: #1f2937 !important;
  border: 2px solid #f97316 !important;
  box-shadow: 0 8px 20px rgba(249,115,22,.2) !important;
}

/* barre latérale (cachée, au cas où) */
section[data-testid="stSidebar"], [data-testid="stSidebar"], [data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"], [data-testid="stSidebarCollapseButton"], [data-testid="stExpandSidebarButton"] { display: none !important; }
section[data-testid="stSidebar"], section[data-testid="stSidebar"] > div {
  background: linear-gradient(180deg, #fff7ed, #ffedd5) !important;
  color: #1f2937 !important;
}
iframe[height="1"], iframe[height="0"] { display: block; height: 0 !important; border: 0; }

/* lisibilité : >= 14 px */
.stApp, .block-container, [data-testid="stMarkdownContainer"] p,
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p, [data-testid="stWidgetLabel"] label,
[data-testid="stRadio"] p, [data-testid="stCheckbox"] p, [data-testid="stSlider"] p,
.sous-titre, .badge, .xp span, .etape, .indice, .jauge text, small,
[data-testid="stTickBarMin"], [data-testid="stTickBarMax"] {
  font-size: 14px !important;
  line-height: 1.4;
}

/* +XP flottant */
.xp-flotte {
  position: fixed; right: 7%; bottom: 90px; z-index: 9999; pointer-events: none;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; font-weight: 900; font-size: 22px;
  color: #ea580c; text-shadow: 0 1px 0 #fff, 0 4px 12px rgba(249,115,22,.25);
  animation: flotteXp 1.7s ease-out forwards;
}
@keyframes flotteXp {
  0% { transform: translateY(16px) scale(.8); opacity: 0; }
  15% { opacity: 1; transform: translateY(0) scale(1.1); }
  100% { transform: translateY(-130px) scale(1); opacity: 0; }
}
@media (max-width: 840px) { .xp-flotte { right: 16px; } }

.badges.compact { gap: 6px; flex-wrap: wrap; }
.badges.compact .badge { padding: 6px; border-radius: 50%; width: 34px; height: 34px; justify-content: center; box-sizing: border-box; cursor: help; }

/* ====== page présentation / landing ====== */
.cq-landing { color: #1f2937; font-family: "Trebuchet MS", "Segoe UI", Arial, sans-serif; font-size: 16px; line-height: 1.5; }
body:has(.cq-landing) h1.titre-app { visibility: hidden !important; height: 0 !important; margin: 0 !important; padding: 0 !important; font-size: 0 !important; overflow: hidden !important; }
body:has(.cq-landing) .block-container { padding-top: .7rem; }

@keyframes fadeUp {
  from { opacity: 0; transform: translateY(22px); }
  to { opacity: 1; transform: none; }
}
.cq-hero-txt { animation: fadeUp .55s ease both; display: flex; flex-direction: column; justify-content: center; }
.cq-kicker {
  display: inline-block; align-self: flex-start;
  background: linear-gradient(180deg, #fbbf24, #f97316);
  color: #fff !important; font-weight: 900; border-radius: 999px;
  padding: 4px 14px; box-shadow: 0 3px 0 #c2410c;
  font-size: .85rem; letter-spacing: .06em; text-transform: uppercase;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif;
  margin: 0 0 10px;
}
.cq-hero-titre {
  margin: 0 0 8px !important; padding: 0 !important;
  font-size: 3.1rem !important; font-weight: 900 !important; line-height: 1.05 !important;
  color: #1f2937 !important;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif !important;
  letter-spacing: .02em;
  text-shadow: 0 2px 0 #fff, 0 8px 18px rgba(249,115,22,.16);
}
.cq-hero-tag { font-size: 1.35rem; color: #1f2937 !important; margin: 0 0 10px; font-weight: 700; }
.cq-pitch { font-size: 1.08rem; color: #4b5563 !important; margin: 0 0 4px; }
[class*="st-key-pres_cta"] { animation: fadeUp .6s ease both; animation-delay: .12s; margin-top: 6px; }
[class*="st-key-pres_cta"] button { min-height: 3.1rem !important; font-size: 1.05rem !important; padding: .7rem 1.2rem !important; }

/* mascotte du hero : alignée, cadre blanc lueur orange */
.cq-landing + div, /* noop keep */
body:has(.cq-landing) .scene-video { margin: 0 auto; animation: fadeUp .65s ease both; animation-delay: .08s; }
body:has(.cq-landing) .cadre-clip { box-shadow: 0 10px 28px rgba(234,88,12,.16), 0 0 0 3px #fdba74; }

/* 3 pastilles */
.cq-chips { display: grid; grid-template-columns: repeat(3, 1fr); gap: 14px; margin: 22px 0 8px; }
.cq-chip {
  display: flex; align-items: center; gap: 12px;
  background: #ffffff; border: 2px solid #fdba74; border-radius: 18px;
  padding: 14px 16px; box-shadow: 0 6px 16px rgba(234,88,12,.08);
  animation: fadeUp .55s ease both;
  transition: transform .18s ease, box-shadow .18s ease;
}
.cq-chip:hover, .cq-carte:hover, .cq-qui:hover, .cq-timeline li:hover {
  transform: translateY(-6px);
  box-shadow: 0 14px 28px rgba(234,88,12,.16);
}
.cq-chip strong { display: block; font-size: 1.05rem; color: #1f2937; font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.cq-chip span { display: block; font-size: 14px; color: #4b5563; }
.cq-chip .ico { color: #f97316 !important; flex-shrink: 0; }

.cq-d1 { animation-delay: .15s; }
.cq-d2 { animation-delay: .25s; }
.cq-d3 { animation-delay: .35s; }
.cq-d4 { animation-delay: .45s; }

.cq-section { margin: 22px 0 8px; animation: fadeUp .55s ease both; }
.cq-h2 {
  margin: 0 0 14px !important; padding: 0 !important;
  font-size: 1.45rem !important; font-weight: 800 !important; color: #1f2937 !important;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif !important;
  text-align: center;
}
.cq-fleche { color: #f97316; padding: 0 6px; }

.cq-duo { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; }
.cq-carte {
  background: #ffffff; color: #1f2937;
  border: 3px solid #fdba74; border-radius: 24px;
  padding: 18px 20px; box-shadow: 0 8px 24px rgba(234,88,12,.10);
  transition: transform .18s ease, box-shadow .18s ease;
}
.cq-carte h3 { margin: 0 0 8px !important; padding: 0 !important; font-size: 1.15rem !important;
  color: #1f2937 !important; display: flex; align-items: center; gap: 8px;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.cq-carte p, .cq-carte li { font-size: 15px; color: #4b5563; margin: 0; }
.cq-carte .ico { color: #f97316 !important; }

/* timeline horizontale */
.cq-timeline {
  list-style: none; padding: 0; margin: 0;
  display: grid; grid-template-columns: repeat(3, 1fr); gap: 18px;
  position: relative;
}
.cq-timeline::before {
  content: ""; position: absolute; top: 22px; left: 12%; right: 12%; height: 3px;
  background: linear-gradient(90deg, #fdba74, #f97316, #fdba74);
  z-index: 0;
}
.cq-timeline li {
  position: relative; z-index: 1; text-align: center;
  background: #ffffff; border: 3px solid #fdba74; border-radius: 22px;
  padding: 18px 16px 16px; box-shadow: 0 8px 20px rgba(234,88,12,.08);
  transition: transform .18s ease, box-shadow .18s ease;
}
.cq-num {
  display: inline-flex; align-items: center; justify-content: center;
  width: 36px; height: 36px; border-radius: 999px;
  background: linear-gradient(180deg, #fb923c, #f97316); color: #fff !important;
  font-weight: 900; font-size: 16px;
  box-shadow: 0 3px 0 #c2410c; margin: 0 auto 8px;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif;
}
.cq-tl-ico { margin: 4px 0 6px; }
.cq-tl-ico .ico { color: #f97316 !important; width: 26px; height: 26px; }
.cq-timeline h3 { margin: 0 0 6px !important; padding: 0 !important; font-size: 1.08rem !important; color: #1f2937 !important;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.cq-timeline p { margin: 0; font-size: 14px; color: #4b5563; }

/* Pour qui */
.cq-qui {
  display: flex; align-items: center; gap: 16px;
  background: #fff7ed; border: 3px solid #fdba74; border-radius: 22px;
  padding: 16px 20px; margin: 22px 0 8px;
  box-shadow: 0 8px 20px rgba(234,88,12,.08);
  animation: fadeUp .55s ease both;
  transition: transform .18s ease, box-shadow .18s ease;
}
.cq-qui .ico { color: #f97316 !important; flex-shrink: 0; width: 28px; height: 28px; }
.cq-qui h3 { margin: 0 0 4px !important; padding: 0 !important; font-size: 1.1rem !important; color: #1f2937 !important;
  font-family: "Orbitron", "Trebuchet MS", Arial, sans-serif; }
.cq-qui p { margin: 0; font-size: 15px; color: #4b5563; }

.cq-note, .cq-landing .cq-note {
  font-size: 14px; color: #6b7280 !important; margin: 16px 0 10px; text-align: center; padding: 0 12px;
}

.cq-pres { font-size: 16px; line-height: 1.5; color: #1f2937; }
.cq-titre { margin: 0 0 8px; font-size: 1.85rem; font-weight: 800; color: #1f2937; }
.cq-grille { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; }

@media (max-width: 800px) {
  .cq-hero-titre { font-size: 2.3rem !important; }
  .cq-chips, .cq-duo, .cq-timeline, .cq-grille { grid-template-columns: 1fr; }
  .cq-timeline::before { display: none; }
  [class*="st-key-pres_cta"] [data-testid="stHorizontalBlock"] { flex-direction: column !important; gap: 8px !important; }
  [class*="st-key-pres_cta"] [data-testid="column"],
  [class*="st-key-pres_cta"] [data-testid="stColumn"] { width: 100% !important; flex: 1 1 100% !important; }
  [class*="st-key-pres_cta"] button { font-size: 1rem !important; white-space: nowrap !important; }
}
"""


CSS_DARK = r"""
/* ====== Churn Quest — mode sombre (surcharge le thème clair) ====== */
:root, .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"], [data-testid="stMain"] {
  --cq-bg: #121826 !important;
  --cq-bg-2: #1c2433 !important;
  --cq-orange: #f97316;
  --cq-orange-deep: #ea580c;
  --cq-amber: #fbbf24;
  --cq-text: #f3f4f6 !important;
  --cq-muted: #d1d5db !important;
  --text-color: #f3f4f6 !important;
  --background-color: #121826 !important;
  --secondary-background-color: #1c2433 !important;
  --primary-color: #f97316 !important;
  --text-color-faded: #d1d5db !important;
  color-scheme: dark !important;
}

.stApp {
  background-color: #121826 !important;
  background-image:
    radial-gradient(ellipse at 12% 0%, rgba(249,115,22,.20) 0%, transparent 46%),
    radial-gradient(ellipse at 88% 8%, rgba(251,191,36,.10) 0%, transparent 42%),
    radial-gradient(ellipse at 50% 110%, rgba(15,23,42,.95) 0%, transparent 48%) !important;
  background-attachment: fixed;
  color: #f3f4f6 !important;
}
[data-testid="stAppViewContainer"], [data-testid="stMain"], .main, .block-container {
  color: #f3f4f6 !important;
  background-color: transparent !important;
}
[data-testid="stHeader"] { background: rgba(18,24,38,.92) !important; }
[data-testid="stToolbar"] button, [data-testid="stToolbar"] svg,
[data-testid="stToolbar"] span { color: #e5e7eb !important; fill: #e5e7eb !important; }

h1, h2, h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] p,
[data-testid="stMarkdownContainer"] li,
[data-testid="stMarkdownContainer"] span,
[data-testid="stMarkdownContainer"] strong,
.titre-niveau h2, .titre-app, .sous-titre, .jauge-valeur {
  color: #f8fafc !important;
}
.titre-app {
  color: #ffffff !important;
  text-shadow: 0 2px 0 #0b1220, 0 6px 16px rgba(249,115,22,.35);
}
.sous-titre { color: #d1d5db !important; }

.carte-jeu {
  background: #1c2433 !important;
  color: #f3f4f6 !important;
  border-color: #ea580c !important;
  box-shadow: 0 10px 28px rgba(0,0,0,.35);
}
[class*="st-key-niveau_"] {
  background: #1c2433 !important;
  border-color: #ea580c !important;
  color: #f3f4f6 !important;
  box-shadow: 0 12px 32px rgba(0,0,0,.4);
}
[class*="st-key-niveau_"] h1,
[class*="st-key-niveau_"] h2,
[class*="st-key-niveau_"] h3,
[class*="st-key-niveau_"] p,
[class*="st-key-niveau_"] span,
[class*="st-key-niveau_"] label,
[class*="st-key-niveau_"] div { color: #f3f4f6 !important; }
[class*="st-key-niveau_"] .pastille { color: #fff !important; }
[class*="st-key-niveau_"] .sous-titre { color: #d1d5db !important; }
[class*="st-key-niveau_"] .bulle,
.bulle { color: #1f2937 !important; background: #ffffff !important; }

.stButton > button[kind="secondary"], .stDownloadButton > button[kind="secondary"],
.stButton button[kind="secondary"], .stDownloadButton button[kind="secondary"],
.stFormSubmitButton button[kind="secondary"],
[class*="st-key-niveau_"] button[kind="secondary"],
[class*="st-key-pres_cta"] button[kind="secondary"],
[class*="st-key-"] button[kind="secondary"],
button[kind="secondary"] {
  background: linear-gradient(180deg, #2a3344, #1c2433) !important;
  color: #fb923c !important;
  border: 2px solid #f97316 !important;
  box-shadow: 0 5px 0 #9a3412, 0 8px 16px rgba(0,0,0,.35) !important;
}
.stButton > button[kind="primary"], .stDownloadButton > button[kind="primary"],
[class*="st-key-niveau_"] button[kind="primary"] { color: #fff !important; }

.xp { background: #2a3344 !important; box-shadow: inset 0 2px 4px rgba(0,0,0,.35); }
.xp span { color: #ffffff !important; }
.etape { background: #2a3344 !important; color: #d1d5db !important; border-color: #ea580c !important; }
.etape.ok { background: #f97316 !important; color: #fff !important; border-color: #ea580c !important; }
.etape.ici { background: #fbbf24 !important; color: #1f2937 !important; border-color: #f59e0b !important; }

.jauge-valeur { color: #f8fafc !important; }
.jauge text { fill: #f8fafc !important; }
.verdict, .verdict h2, .verdict div, .verdict span, .verdict * { color: #fff !important; }
.indice { background: #243044 !important; color: #f3f4f6 !important; }
.indice b, .indice span, .indice div { color: #f3f4f6 !important; }

[data-testid="stWidgetLabel"],
[data-testid="stWidgetLabel"] p,
[data-testid="stWidgetLabel"] label,
[data-testid="stWidgetLabel"] span,
label[data-testid="stWidgetLabel"],
[data-testid="stRadio"] p, [data-testid="stRadio"] label, [data-testid="stRadio"] span,
[data-testid="stCheckbox"] p, [data-testid="stCheckbox"] label, [data-testid="stCheckbox"] span,
[data-testid="stToggle"] p, [data-testid="stToggle"] label, [data-testid="stToggle"] span,
[data-testid="stSlider"] p, [data-testid="stSlider"] label, [data-testid="stSlider"] span,
[data-testid="stSelectSlider"] p, [data-testid="stSelectSlider"] label, [data-testid="stSelectSlider"] span,
[data-testid="stNumberInput"] p, [data-testid="stNumberInput"] label, [data-testid="stNumberInput"] span,
[data-testid="stSelectbox"] p, [data-testid="stSelectbox"] label,
[data-testid="stTextInput"] p, [data-testid="stTextInput"] label,
[data-testid="stFileUploader"] p, [data-testid="stFileUploader"] label, [data-testid="stFileUploader"] span,
[data-testid="stTickBarMin"], [data-testid="stTickBarMax"],
[data-testid="stCaptionContainer"], [data-testid="stCaptionContainer"] p,
[data-testid="stMarkdownContainer"] code {
  color: #f3f4f6 !important;
}

.stApp input, .stApp textarea, .stApp select,
[data-testid="stNumberInput"] input,
[data-testid="stTextInput"] input,
[data-testid="stNumberInput"] [data-baseweb="input"],
[data-testid="stTextInput"] [data-baseweb="input"],
[data-baseweb="input"],
[data-baseweb="input"] > div,
[data-baseweb="select"] > div,
[data-baseweb="select"] input,
[data-baseweb="select"] span,
[data-testid="stSelectbox"] div[data-baseweb="select"] > div {
  background-color: #0f1624 !important;
  color: #f8fafc !important;
  caret-color: #fb923c !important;
  border-color: #f97316 !important;
}
[data-testid="stNumberInput"] button {
  background: #1c2433 !important;
  color: #fb923c !important;
  border-color: #ea580c !important;
}
[data-baseweb="select"] svg, [data-baseweb="select"] svg * { fill: #fb923c !important; color: #fb923c !important; stroke: #fb923c !important; }
[data-baseweb="popover"], [data-baseweb="menu"], [data-baseweb="popover"] ul,
ul[role="listbox"], li[role="option"] {
  background-color: #1c2433 !important;
  color: #f3f4f6 !important;
}
li[role="option"]:hover, li[role="option"][aria-selected="true"] {
  background-color: #2a3344 !important;
  color: #ffffff !important;
}
div[data-testid="stTooltipContent"], [data-baseweb="tooltip"], [data-baseweb="tooltip"] * {
  background-color: #1c2433 !important;
  color: #f8fafc !important;
}

[data-testid="stTabs"] button, button[data-testid="stTab"],
[data-testid="stTabs"] [data-baseweb="tab"] {
  color: #d1d5db !important;
}
[data-testid="stTabs"] button[aria-selected="true"],
[data-testid="stTabs"] [aria-selected="true"] {
  color: #fb923c !important;
}
[data-testid="stTabs"] [role="tablist"] { border-bottom-color: #ea580c !important; }
[data-testid="stExpander"] {
  background: #1c2433 !important;
  border: 1px solid #ea580c !important;
}
[data-testid="stExpander"] summary, [data-testid="stExpander"] p, [data-testid="stExpander"] span,
[data-testid="stExpander"] summary *,
[data-testid="stMetricValue"], [data-testid="stMetricLabel"], [data-testid="stMetricDelta"],
[data-testid="stMetric"], [data-testid="stDataFrame"], [data-testid="stTable"] {
  color: #f3f4f6 !important;
}
[data-testid="stDataFrame"], [data-testid="stTable"] { background: #1c2433 !important; }
[data-testid="stAlert"] {
  background-color: #1c2433 !important;
  color: #f3f4f6 !important;
  border-color: #f97316 !important;
}
[data-testid="stAlert"] p, [data-testid="stAlert"] span, [data-testid="stAlert"] li,
[data-testid="stAlert"] * { color: #f3f4f6 !important; }

[data-testid="stFileUploader"] section,
[data-testid="stFileUploaderDropzone"],
[data-testid="stFileUploader"] section * {
  background-color: #1c2433 !important;
  color: #f3f4f6 !important;
  border-color: #ea580c !important;
}

[data-testid="stToast"] {
  background: #1c2433 !important;
  color: #f8fafc !important;
  border: 2px solid #f97316 !important;
}

/* bonhomme 3D : carte claire derrière la vidéo (multiply sur fond sombre le ferait disparaître) */
.cadre-clip {
  isolation: isolate !important;
  background: #fff8f1 !important;
  border-radius: 32px !important;
  padding: 8px !important;
  box-shadow: 0 8px 28px rgba(0,0,0,.45), 0 0 0 3px #f97316 !important;
}
.clip-bonhomme {
  mix-blend-mode: normal !important;
  background: #ffffff !important;
  border-radius: 24px !important;
}
body:has(.cq-landing) .cadre-clip {
  box-shadow: 0 10px 28px rgba(0,0,0,.45), 0 0 0 3px #f97316 !important;
}

.cq-landing { color: #f3f4f6 !important; }
.cq-hero-titre {
  color: #ffffff !important;
  text-shadow: 0 2px 0 #0b1220, 0 8px 18px rgba(249,115,22,.35);
}
.cq-hero-tag { color: #f8fafc !important; }
.cq-pitch { color: #d1d5db !important; }
.cq-h2, .cq-pres, .cq-titre { color: #f8fafc !important; }
.cq-chip, .cq-carte, .cq-timeline li, .cq-qui {
  background: #1c2433 !important;
  color: #f3f4f6 !important;
  border-color: #ea580c !important;
  box-shadow: 0 8px 24px rgba(0,0,0,.35);
}
.cq-chip strong, .cq-carte h3, .cq-timeline h3, .cq-qui h3 { color: #ffffff !important; }
.cq-chip span, .cq-carte p, .cq-carte li, .cq-timeline p, .cq-qui p,
.cq-note, .cq-landing .cq-note { color: #d1d5db !important; }
.cq-kicker, .cq-num { color: #fff !important; }

h2.joueur { color: #f8fafc !important; }

[class*="st-key-sombre"] label, [class*="st-key-son"] label,
[class*="st-key-sombre"] p, [class*="st-key-son"] p,
[class*="st-key-sombre"] span, [class*="st-key-son"] span {
  color: #f8fafc !important;
}


/* revue UI — mode sombre */
.enquete-phrase { color: #f8fafc !important; }
.indice-barre .ib-top { color: #f3f4f6 !important; }
.indice-barre .ib-piste { background: #2a3344 !important; }
.kpi { background: #1c2433 !important; border-color: #ea580c !important; color: #f3f4f6 !important; }
.kpi span { color: #d1d5db !important; }
.kpi b { color: #ffffff !important; }
.kpi.alerte { background: #4c1d1d !important; border-color: #f87171 !important; }
.kpi.alerte span, .kpi.alerte b, .kpi.alerte small { color: #fecaca !important; }
.kpi.ok { background: #064e3b !important; border-color: #34d399 !important; }
.kpi.ok span, .kpi.ok b { color: #bbf7d0 !important; }
.xp.plein span { color: #ffffff !important; }
.cadre-clip {
  background: #ffffff !important;
  padding: 0 !important;
  border: 3px solid #f97316 !important;
  box-shadow: 0 8px 28px rgba(0,0,0,.45) !important;
}
.clip-bonhomme { mix-blend-mode: normal !important; background: #ffffff !important; border-radius: 0 !important; }
body:has(.cq-landing) .cadre-clip { box-shadow: 0 8px 28px rgba(0,0,0,.45) !important; }
.verdict, .verdict h2, .verdict div, .verdict span, .verdict p, .verdict b, .verdict * { color: #fff !important; }


/* sans cadre autour du bonhomme */
.cadre-clip, body:has(.cq-landing) .cadre-clip {
  border: 0 !important; box-shadow: none !important; outline: 0 !important;
  border-radius: 0 !important; padding: 0 !important; background: transparent !important;
}
"""



CSS_UI = r"""
/* ====== Churn Quest — revue UI (après le thème clair) ====== */

/* typo : corps 16 px, Orbitron réservé aux vrais titres */
.stApp, .block-container,
[data-testid="stMarkdownContainer"] p,
[data-testid="stWidgetLabel"], [data-testid="stWidgetLabel"] p,
[data-testid="stRadio"] p, [data-testid="stCheckbox"] p, [data-testid="stSlider"] p,
.sous-titre, .indice, .indice-barre, .cq-pitch, .cq-carte p, .cq-timeline p, .cq-qui p {
  font-size: 16px !important;
  line-height: 1.45;
}
h3, h4, h5, h6,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4,
[data-testid="stMarkdownContainer"] h5,
.cq-carte h3, .cq-timeline h3, .cq-qui h3, .cq-chip strong {
  font-family: "Trebuchet MS", "Segoe UI", Arial, sans-serif !important;
}
.cq-hero-titre, .titre-app, .titre-niveau h2, .cq-h2, .verdict h2, .jauge-valeur, .pastille,
h1, h2, [data-testid="stMarkdownContainer"] h1, [data-testid="stMarkdownContainer"] h2 {
  font-family: "Orbitron", "Trebuchet MS", "Segoe UI", Arial, sans-serif !important;
}

/* verdict : après les règles de lisibilité qui forçaient un texte foncé */
.verdict, .verdict h2, .verdict div, .verdict span, .verdict p, .verdict b, .verdict * {
  color: #fff !important;
}

/* barre de dossier : texte blanc quand elle est pleine */
.xp.plein span { color: #ffffff !important; text-shadow: 0 1px 2px rgba(0,0,0,.35); }

/* un seul cadre autour des vidéos */
.cadre-clip {
  isolation: isolate !important;
  background: #ffffff !important;
  border-radius: 28px !important;
  overflow: hidden !important;
  padding: 0 !important;
  border: 3px solid #f97316 !important;
  box-shadow: 0 8px 22px rgba(234,88,12,.16) !important;
}
.clip-bonhomme {
  border-radius: 0 !important;
  display: block;
  animation: fadeClip .7s ease both;
  background: #fff7ed;
}
@keyframes fadeClip { from { opacity: 0; } to { opacity: 1; } }
body:has(.cq-landing) .cadre-clip {
  box-shadow: 0 8px 22px rgba(234,88,12,.16) !important;
}

/* recadrage du clip valise (trop de blanc, déborde) */
.cadre-clip.crop-valise { max-width: 300px; margin: 10px auto 0; }
.cadre-clip.crop-valise .clip-bonhomme {
  object-fit: cover;
  object-position: 50% 45%;
  height: 300px;
  max-height: 300px;
  width: 100%;
  transform: scale(1.08);
  transform-origin: 50% 40%;
}

/* enquête : mascotte + phrases, sans barre de progression */
.enquete-scene { display: flex; justify-content: center; margin: 8px auto 4px; max-width: 340px; }
.enquete-phrase {
  text-align: center; font-size: 1.15rem !important; font-weight: 700;
  color: #1f2937 !important; margin: 8px 0 18px !important;
}

/* indices en barres proportionnelles */
.indice-barre { margin: 10px 0 14px; }
.indice-barre .ib-top { font-size: 15px; margin-bottom: 6px; color: inherit; }
.indice-barre .ib-piste {
  height: 12px; border-radius: 999px; background: #ffe8d2; overflow: hidden;
  box-shadow: inset 0 1px 3px rgba(0,0,0,.08);
}
.indice-barre .ib-piste span { display: block; height: 100%; border-radius: 999px; min-width: 8px; }
.indice-barre.monte .ib-piste span { background: #dc2626; }
.indice-barre.baisse .ib-piste span { background: #059669; }

/* KPIs du lot */
.kpis { display: grid; grid-template-columns: repeat(4, 1fr); gap: 12px; margin: 8px 0 18px; }
.kpi {
  background: #ffffff; border: 2px solid #fdba74; border-radius: 18px;
  padding: 12px 14px; text-align: center; color: #1f2937;
}
.kpi span { display: block; font-size: 14px; color: #4b5563; }
.kpi b { display: block; font-size: 1.6rem; font-weight: 800; margin-top: 2px; }
.kpi small { display: block; font-size: 13px; margin-top: 2px; }
.kpi.alerte { background: #fee2e2; border-color: #dc2626; color: #7f1d1d; }
.kpi.alerte span, .kpi.alerte b, .kpi.alerte small { color: #7f1d1d !important; }
.kpi.ok { background: #d1fae5; border-color: #059669; color: #065f46; }
.kpi.ok span, .kpi.ok b { color: #065f46 !important; }

/* bandeau outils : son + thème sur une ligne */
[class*="st-key-bandeau_outils"] [data-testid="stHorizontalBlock"],
[class*="st-key-bandeau_outils"] > div > div {
  display: flex !important;
  flex-direction: row !important;
  flex-wrap: nowrap !important;
  justify-content: flex-end !important;
  align-items: center !important;
  gap: 6px !important;
}
[class*="st-key-bandeau_outils"] [data-testid="stColumn"],
[class*="st-key-bandeau_outils"] [data-testid="column"] {
  flex: 0 0 auto !important;
  width: auto !important;
  min-width: 0 !important;
}
[class*="st-key-bandeau_outils"] [data-testid="stToggle"] label,
[class*="st-key-bandeau_outils"] label { font-size: 18px !important; }

/* recap : crayon sur la même ligne que le texte */
[class*="st-key-recap_lignes"] [data-testid="stHorizontalBlock"],
[class*="st-key-recap_lignes"] > div > div {
  flex-wrap: nowrap !important;
  align-items: center !important;
  gap: 6px !important;
}
[class*="st-key-recap_lignes"] [data-testid="stColumn"]:last-child,
[class*="st-key-recap_lignes"] [data-testid="column"]:last-child {
  flex: 0 0 52px !important;
  width: 52px !important;
  min-width: 52px !important;
}
[class*="st-key-recap_lignes"] .indice { margin: 4px 0; }

/* landing : CTA pleine largeur (plus de colonnes) */
[class*="st-key-pres_cta"] button,
[class*="st-key-pres_cta_bas"] button {
  width: 100% !important;
  white-space: normal !important;
}
[class*="st-key-pres_cta_bas"] { margin: 8px 0 24px; }

@media (max-width: 640px) {
  .titre-app { font-size: 1.45rem !important; gap: 6px !important; }
  .titre-app .ico { width: 28px; height: 28px; }
  .cq-hero-titre { font-size: 1.85rem !important; }
  .cq-hero-tag { font-size: 1.05rem !important; }
  .block-container { padding-left: 0.8rem; padding-right: 0.8rem; }
  .scene-video { --taille: 200px !important; }
  .cadre-clip { width: min(var(--taille, 200px), 92vw) !important; }
  .clip-bonhomme { max-height: 220px !important; }
  .scene-video, .scene-bonhomme { max-width: 220px; margin-left: auto; margin-right: auto; }
  .cadre-clip.crop-valise .clip-bonhomme { height: 200px; max-height: 200px; }
  .kpis { grid-template-columns: 1fr 1fr; }
  .cq-chips, .cq-duo, .cq-timeline, .cq-grille { grid-template-columns: 1fr !important; }
  .cq-timeline::before { display: none; }
}


/* sans cadre autour du bonhomme */
.cadre-clip, body:has(.cq-landing) .cadre-clip {
  border: 0 !important; box-shadow: none !important; outline: 0 !important;
  border-radius: 0 !important; padding: 0 !important; background: transparent !important;
}
"""

def inject_dark_theme() -> None:
    """Surcharge le thème clair par un mode sombre navy / orange."""
    st.markdown(f"<style>{CSS_DARK}</style>", unsafe_allow_html=True)


def inject_theme() -> None:
    """Injecte le CSS blanc + orange (à appeler juste après set_page_config)."""
    extra = ""
    woff = _FONTS / "Orbitron-Bold.woff2"
    if woff.exists():
        import base64
        b64 = base64.b64encode(woff.read_bytes()).decode("ascii")
        extra = (
            "@font-face{font-family:'Orbitron';src:url(data:font/woff2;base64,"
            + b64
            + ") format('woff2');font-weight:700 900;font-display:swap;}"
        )
    st.markdown(f"<style>{extra}{CSS}{CSS_UI}</style>", unsafe_allow_html=True)
