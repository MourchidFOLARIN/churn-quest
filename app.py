"""Churn Quest — prototype Streamlit « façon jeu » pour le modèle de résiliation modele_champion.joblib.

Lancer :  streamlit run app.py
"""
import time
from pathlib import Path

import numpy as np
import pandas as pd
import streamlit as st

import modele as M

# Le pickle de modele_champion.joblib référence ces fonctions via __main__.
transformer_zone = M.transformer_zone
transformer_type = M.transformer_type
from bonhomme import bonhomme, jauge, scene_video
from icones import icone, etoiles
from presentation import render_presentation
from theme import inject_theme, inject_dark_theme


ICI = Path(__file__).resolve().parent
st.set_page_config(page_title="Churn Quest", page_icon=":material/search:", layout="wide", initial_sidebar_state="collapsed")
st.markdown("<style>" + (ICI / "assets" / "style.css").read_text(encoding="utf-8") + "</style>", unsafe_allow_html=True)
inject_theme()
st.session_state.setdefault("sombre", False)
st.session_state.setdefault("son", False)
# Les toggles (sombre_ui / son_ui) disparaissent sur l'accueil : on recopie leur valeur
# tant qu'elle est encore là, sinon on garde la préférence persistante.
if "sombre_ui" in st.session_state:
    st.session_state["sombre"] = bool(st.session_state["sombre_ui"])
if "son_ui" in st.session_state:
    st.session_state["son"] = bool(st.session_state["son_ui"])
if st.session_state["sombre"]:
    inject_dark_theme()


def html(code):
    st.markdown(code, unsafe_allow_html=True)


# ------------------------------------------------------------------ modèle
@st.cache_resource(show_spinner=False)
def charger(chemin):
    return M.charger_modele(chemin)


CHEMIN = M.trouver_modele()
if CHEMIN is None:
    html(bonhomme("erreur", 220, bulle="Je ne trouve pas modele_champion.joblib !"))
    st.error("Fichier modèle introuvable. Mets `modele_champion.joblib` dans le dossier `models/` à côté de app.py "
             "(ou dans ~/Téléchargements), puis relance.")
    st.stop()
try:
    PIPE, SEUIL_F1, SEUIL_RAPPEL = charger(str(CHEMIN))
except Exception as e:  # mauvaise version de scikit-learn, fichier abîmé...
    html(bonhomme("erreur", 220, bulle="Oups, le modèle ne veut pas se charger..."))
    st.error(f"Impossible de charger le modèle : {e}\n\nIl faut scikit-learn 1.9.1 (version d'entraînement).")
    st.stop()

# ------------------------------------------------------------------ état du jeu
NIVEAUX = [
    dict(titre="Le territoire", sous="D'où vient ton client ?", pose="carte", bulle="Il habite où ?",
         champs=["departement", "zone"]),
    dict(titre="Le profil", sous="Son âge et son type d'offre.", pose="pointe", bulle="Remplis ça, juste là !",
         champs=["age", "type_offre"]),
    dict(titre="Le bavard", sous="Appels et SMS du mois.", pose="telephone", bulle="Allô ? Il parle beaucoup ?",
         champs=["appels_min", "sms"]),
    dict(titre="Le connecté", sous="Internet mobile et Mobile Money.", pose="data", bulle="Combien de data il avale ?",
         champs=["data_mo", "mobile_money"]),
    dict(titre="Le portefeuille", sous="Ce qu'il dépense et combien de fois il recharge.", pose="piece",
         bulle="Fais tinter les pièces !", champs=["depense_fcfa", "nb_recharges"]),
    dict(titre="Le réseau", sous="Ses plaintes et la note qu'il donne au réseau.", pose="antenne",
         bulle="Le signal passe bien ?", champs=["reclamations_3m", "note_reseau"]),
    dict(titre="Le temps", sous="Sa conso qui bouge et son ancienneté.", pose="sablier",
         bulle="Le temps, c'est un indice !", champs=["variation_conso_pct", "anciennete_mois"]),
]
VIDEO_NIVEAU = {'carte': 'niv1_carte.mp4', 'pointe': 'niv2_pointe.mp4', 'telephone': 'niv3_telephone.mp4', 'data': 'niv4_data.mp4', 'piece': 'niv5_pieces.mp4', 'antenne': 'niv6_etoile.mp4', 'sablier': 'niv7_sablier.mp4'}
N = len(NIVEAUX)
ETAPE_RECAP, ETAPE_RESULTAT = N + 1, N + 2
BADGES = {
    "explorateur": ("compass", "Explorateur", "Finir un premier niveau"),
    "dossier": ("clipboard-check", "Dossier complet", "Finir les 7 niveaux"),
    "speedrun": ("zap", "Speedrun", "Charger le client d'exemple"),
    "diagnostic": ("search", "Premier diagnostic", "Faire une prédiction"),
    "detective": ("user-search", "Détective confirmé", "Faire 5 prédictions"),
    "sauveur": ("life-buoy", "Sauveur", "Trouver un client qui reste"),
    "alerte": ("siren", "Alerte rouge", "Repérer un client qui part"),
    "lots": ("package", "Maître des lots", "Analyser un fichier CSV"),
}

ss = st.session_state
ss.setdefault("etape", 0)
ss.setdefault("client", dict(M.TYPIQUE))
ss.setdefault("xp", 0)
ss.setdefault("badges", [])
ss.setdefault("nouveaux", [])
ss.setdefault("faits", [])
ss.setdefault("nb_pred", 0)
ss.setdefault("sens", "av")
ss.setdefault("nonce", 0)
ss.setdefault("resultat", None)
ss.setdefault("a_calculer", False)
ss.setdefault("son", False)
ss.setdefault("file_toasts", [])
ss.setdefault("xp_flotte", 0)
ss.setdefault("presentation_ok", False)
ss.setdefault("sombre", False)


def gagner(xp=0, badge=None):
    """Regroupe XP et badges dans une seule notification, affichée plus tard."""
    parts = []
    if xp:
        ss.xp += xp
        ss.xp_flotte = xp
        parts.append(f"+{xp} XP")
    if badge and badge not in ss.badges:
        ss.badges.append(badge)
        ss.nouveaux.append(badge)
        parts.append(f"Badge débloqué : {BADGES[badge][1]}")
    # Notifications XP/badges désactivées à la demande de Mourchid.
    ss.xp_flotte = 0


def vider_toasts():
    if ss.file_toasts:
        st.toast("  ·  ".join(ss.file_toasts), icon=":material/star:")
        ss.file_toasts = []


def banniere_xp():
    n = 0
    if n:
        html(f'<div class="xp-flotte">+{n} XP</div>')
        ss.xp_flotte = 0


def aller(etape, sens="av"):
    ss.etape, ss.sens = etape, sens
    ss.nonce += 1
    st.rerun()


def defiler_en_haut():
    """Remonte en haut, anime le compteur de la jauge, et (si activé) le son de clic."""
    son_js = "true" if ss.get("son") else "false"
    script = f"""<script>/*effets {ss.nonce}*/
    (function(){{
      const d = window.parent.document;
      const w = window.parent;
      for (const s of ['[data-testid="stMain"]','[data-testid="stAppViewContainer"]','section.main'])
        {{ const el = d.querySelector(s); if (el) el.scrollTo({{top: 0, behavior: 'smooth'}}); }}
      w.scrollTo({{top: 0, behavior: 'smooth'}});
      d.querySelectorAll('video[data-boucle]').forEach(v => {{
        if (v.dataset.suiteLie) return;
        v.dataset.suiteLie = '1';
        v.addEventListener('ended', () => {{
          const next = v.getAttribute('data-boucle');
          if (!next) return;
          v.removeAttribute('data-boucle');
          v.src = next;
          v.loop = true;
          v.play().catch(() => {{}});
        }});
      }});
      d.querySelectorAll('.jauge-valeur[data-cible]').forEach(el => {{
        if (el.dataset.anime === '1') return;
        el.dataset.anime = '1';
        const cible = parseFloat(String(el.dataset.cible).replace(',', '.'));
        const t0 = performance.now(), dur = 1700;
        const tick = (t) => {{
          const k = Math.min(1, (t - t0) / dur);
          const e = 1 - Math.pow(1 - k, 3);
          el.textContent = (cible * e).toFixed(1).replace('.', ',') + ' %';
          if (k < 1) requestAnimationFrame(tick);
        }};
        requestAnimationFrame(tick);
      }});
      if (!w.__churnAudio) w.__churnAudio = {{on: {son_js}, ctx: null}};
      w.__churnAudio.on = {son_js};
      function bip() {{
        if (!w.__churnAudio.on) return;
        try {{
          const AC = w.AudioContext || w.webkitAudioContext;
          if (!w.__churnAudio.ctx) w.__churnAudio.ctx = new AC();
          const ctx = w.__churnAudio.ctx;
          if (ctx.state === 'suspended') ctx.resume();
          const o = ctx.createOscillator(), g = ctx.createGain();
          o.type = 'triangle';
          o.frequency.setValueAtTime(920, ctx.currentTime);
          o.frequency.exponentialRampToValueAtTime(520, ctx.currentTime + 0.07);
          g.gain.setValueAtTime(0.07, ctx.currentTime);
          g.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + 0.09);
          o.connect(g); g.connect(ctx.destination);
          o.start(); o.stop(ctx.currentTime + 0.1);
        }} catch (err) {{}}
      }}
      const lier = () => d.querySelectorAll('button').forEach(b => {{
        if (b.dataset.sonLie) return;
        b.dataset.sonLie = '1';
        b.addEventListener('click', bip);
      }});
      lier();
      if (!w.__churnObs) {{
        w.__churnObs = new MutationObserver(lier);
        w.__churnObs.observe(d.body, {{childList: true, subtree: true}});
      }}
    }})();
    </script>"""
    try:
        if hasattr(st, "iframe"):
            st.iframe(script, height=1)
        else:
            import streamlit.components.v1 as components
            components.html(script, height=0)
    except Exception:
        pass


# Seuil officiel du champion : modele.predict(), soit 0,50 (soft voting).
SEUIL = round(SEUIL_F1, 2)

vider_toasts()  # notifications regroupées du tour précédent (après un rerun)

# ------------------------------------------------------------------ champs du formulaire
AIDE = {
    "departement": "Choisis « Inconnu » si tu ne sais pas.",
    "age": "Coche « âge inconnu » si le client ne l'a pas donné : on utilisera l'âge typique (31 ans).",
    "appels_min": "Minutes d'appel par mois.", "sms": "SMS envoyés par mois.",
    "data_mo": "Internet mobile consommé par mois, en Mo (1 Go = 1024 Mo).",
    "depense_fcfa": "Dépense mensuelle en FCFA.", "nb_recharges": "Nombre de recharges par mois.",
    "reclamations_3m": "Plaintes au service client sur les 3 derniers mois.",
    "note_reseau": "Note de 1 à 5. « Sans réponse » : on retient que la note manque et on met la note typique (3).",
    "variation_conso_pct": "Négatif = sa conso baisse (mauvais signe !).",
    "anciennete_mois": "Depuis combien de mois il est client.",
}


def champ(nom, v, k):
    lab = M.LIBELLES[nom]
    h = AIDE.get(nom)
    if nom == "departement":
        return st.selectbox(f":material/location_on: {lab}", M.DEPARTEMENTS, index=M.DEPARTEMENTS.index(v if v in M.DEPARTEMENTS else "Inconnu"), key=k, help=h)
    if nom == "zone":
        return st.radio(f":material/location_city: {lab}", ["urbaine", "rurale"], index=0 if v == "urbaine" else 1, horizontal=True, key=k,
                        format_func=lambda z: {"urbaine": ":material/apartment: Urbaine", "rurale": ":material/agriculture: Rurale"}[z])
    if nom == "age":
        inconnu = st.checkbox("Âge inconnu", value=v is None or (isinstance(v, float) and np.isnan(v)), key=k + "i")
        a = st.slider(f":material/cake: {lab}", 18, 80, int(v) if v and not inconnu else 31, key=k, help=h, disabled=inconnu)
        return None if inconnu else float(a)
    if nom == "type_offre":
        return st.radio(f":material/sim_card: {lab}", ["prépayé", "postpayé"], index=0 if v == "prépayé" else 1, horizontal=True, key=k,
                        format_func=lambda o: {"prépayé": ":material/confirmation_number: Prépayé", "postpayé": ":material/receipt_long: Postpayé"}[o])
    if nom == "appels_min":
        return st.number_input(f":material/call: {lab}", 0.0, 3000.0, float(v), 5.0, format="%.1f", key=k, help=h)
    if nom == "sms":
        return st.number_input(f":material/sms: {lab}", 0, 2000, int(v), 1, key=k, help=h)
    if nom == "data_mo":
        return st.number_input(f":material/signal_cellular_alt: {lab}", 0.0, 500000.0, float(v), 100.0, format="%.0f", key=k, help=h)
    if nom == "mobile_money":
        return st.radio(f":material/account_balance_wallet: {lab}", [1, 0], index=0 if v == 1 else 1, horizontal=True, key=k,
                        format_func=lambda x: ":material/check_circle: Oui, il l'utilise" if x else ":material/cancel: Non")
    if nom == "depense_fcfa":
        return st.number_input(f":material/payments: {lab}", 0.0, 500000.0, float(v), 100.0, format="%.0f", key=k, help=h)
    if nom == "nb_recharges":
        return st.number_input(f":material/battery_charging_full: {lab}", 0, 200, int(v), 1, key=k, help=h)
    if nom == "reclamations_3m":
        return st.slider(f":material/report: {lab}", 0, 10, int(v), key=k, help=h)
    if nom == "note_reseau":
        opts = ["Sans réponse", 1, 2, 3, 4, 5]
        cur = "Sans réponse" if v is None or (isinstance(v, float) and np.isnan(v)) else int(v)
        r = st.select_slider(f":material/cell_tower: {lab}", opts, value=cur, key=k, help=h,
                             format_func=lambda x: x if isinstance(x, str) else f"{x} / 5")
        return None if isinstance(r, str) else float(r)
    if nom == "variation_conso_pct":
        return st.slider(f":material/trending_down: {lab}", -100.0, 100.0, float(v), 0.1, key=k, help=h)
    if nom == "anciennete_mois":
        return float(st.number_input(f":material/hourglass_top: {lab}", 0, 240, int(v), 1, key=k, help=h))


def frise(etape, barre=True):
    pts = []
    for i in range(1, N + 1):
        cls = "ok" if i in ss.faits and i != etape else ("ici" if i == etape else "")
        pts.append(f"<div class='etape {cls}'>{icone('check', 16) if cls == 'ok' else i}</div>")
    pts.append(f"<div class='etape {'ici' if etape == ETAPE_RECAP else ''}'>{icone('flag', 16)}</div>")
    pts.append(f"<div class='etape {'ici' if etape == ETAPE_RESULTAT else ''}'>{icone('trophy', 16)}</div>")
    bloc = f"<div class='etapes'>{''.join(pts)}</div>"
    if barre:
        prog = min(len(ss.faits) / N, 1)
        plein = " plein" if prog >= 0.99 else ""
        bloc += (f"<div class='xp{plein}' style='margin:6px 0 14px'><div style='width:{prog * 100:.0f}%'></div>"
                 f"<span>Dossier rempli à {prog * 100:.0f} %</span></div>")
    html(bloc)



def apercu_champs(champs):
    """Valeurs déjà saisies dans les widgets de ce niveau (pour la réaction en direct du bonhomme)."""
    v = dict(ss.client)
    for n in champs:
        k = f"w_{n}_{ss.nonce}"
        if n == "age":
            if ss.get(k + "i"):
                v["age"] = None
            elif k in ss:
                v["age"] = ss[k]
        elif n == "note_reseau" and k in ss:
            r = ss[k]
            v["note_reseau"] = None if (r == "Sans réponse" or isinstance(r, str)) else r
        elif k in ss:
            v[n] = ss[k]
    return v


def pose_live(nv, valeurs):
    """Le bonhomme grimace si une valeur saisie est vraiment extrême (réclamations, note, chute de conso)."""
    msgs = []
    rec = valeurs.get("reclamations_3m")
    if rec is not None and rec >= 3:
        msgs.append("Beaucoup de réclamations...")
    note = valeurs.get("note_reseau")
    if note is not None and not (isinstance(note, float) and np.isnan(note)) and note <= 2:
        msgs.append("La note du réseau est basse...")
    var = valeurs.get("variation_conso_pct")
    if var is not None and var <= -20:
        msgs.append("Sa conso chute fort...")
    if msgs:
        return "grimace", msgs[0]
    return nv["pose"], nv["bulle"]


# ------------------------------------------------------------------ écrans de la mission
def ecran_accueil():
    with st.container(key=f"niveau_{ss.sens}_0_{ss.nonce}"):
        c1, c2 = st.columns([1.25, 1.35], vertical_alignment="center")
        with c1:
            html(scene_video("accueil_salut_loop.mp4", "salut", 400, bulle="Salut big ! Prêt pour l'enquête ?", boucler=True))
        with c2:
            html("<div class='titre-niveau'><span class='pastille'>MISSION</span><h2>Churn Quest</h2></div>"
                 "<p class='sous-titre'>Ton client va-t-il <b>rester</b> ou <b>faire ses valises</b> ? "
                 "Remplis son dossier en <b>7 niveaux</b> (2 infos par niveau), "
                 "puis lance l'enquête : le détective sort sa loupe et te donne le verdict.</p>"
                 "")
            b1, b2 = st.columns(2)
            if b1.button("Commencer la mission", icon=":material/play_arrow:", use_container_width=True, type="primary"):
                ss.client = dict(M.TYPIQUE)
                aller(1)
            if b2.button("Client d'exemple", icon=":material/bolt:", type="secondary", use_container_width=True,
                         help="Le client new_df de ton notebook (Littoral, 22 ans, prépayé...)"):
                ss.client = dict(M.EXEMPLE)
                ss.faits = list(range(1, N + 1))
                gagner(10, "speedrun")
                aller(ETAPE_RECAP)


def ecran_niveau(i):
    nv = NIVEAUX[i - 1]
    frise(i)
    with st.container(key=f"niveau_{ss.sens}_{i}_{ss.nonce}"):
        html(f"<div class='titre-niveau'><span class='pastille'>NIVEAU {i}/{N}</span><h2>{nv['titre']}</h2></div>"
             f"<p class='sous-titre'>{nv['sous']}</p>")
        preview = apercu_champs(nv["champs"])
        pose, bulle = pose_live(nv, preview)
        c1, c2 = st.columns([1.25, 1.35], vertical_alignment="center")
        with c1:
            clip = "inquiet.mp4" if pose == "grimace" else VIDEO_NIVEAU.get(pose)
            html(scene_video(clip, pose, 380, bulle=bulle, boucler=True) if clip else bonhomme(pose, 340, bulle=bulle))
        with c2:
            vals = {n: champ(n, ss.client.get(n), f"w_{n}_{ss.nonce}") for n in nv["champs"]}
            st.write("")
            b1, b2 = st.columns(2)
            retour = b1.button("Retour", icon=":material/arrow_back:", type="secondary", use_container_width=True, key=f"r{ss.nonce}")
            suivant = b2.button("Niveau suivant" if i < N else "Voir le récap", icon=":material/arrow_forward:" if i < N else ":material/flag:", use_container_width=True, type="primary", key=f"s{ss.nonce}")
    if retour or suivant:
        ss.client.update(vals)
        if suivant:
            if i not in ss.faits:
                ss.faits.append(i)
                gagner(20, "explorateur")
            if len(ss.faits) >= N:
                gagner(0, "dossier")
            aller(i + 1)
        if i == 1:
            ss.presentation_ok = False
            ss.etape = 0
            st.rerun()
        aller(i - 1, "ar")


def ecran_recap():
    frise(ETAPE_RECAP)
    with st.container(key=f"niveau_{ss.sens}_{ETAPE_RECAP}_{ss.nonce}"):
        html("<div class='titre-niveau'><span class='pastille'>BOSS FINAL</span><h2>Le dossier est prêt !</h2></div>"
             "<p class='sous-titre'>Vérifie le dossier, puis lance l'enquête.</p>")
        c1, c2 = st.columns([1.25, 1.35], vertical_alignment="center")
        with c1:
            html(scene_video("enquete_loupe_480.mp4", "recap", 370, bulle="Je note tout dans le dossier...", boucler=True))
        with c2:
            with st.container(key="recap_lignes"):
                for i, nv in enumerate(NIVEAUX, 1):
                    a, b = st.columns([8, 1], vertical_alignment="center")
                    txt = " · ".join(f"{M.LIBELLES[n]} : <b>{fmt(n, ss.client.get(n))}</b>" for n in nv["champs"])
                    a.markdown(f"<div class='indice'>{i}. <b>{nv['titre']}</b> — {txt}</div>", unsafe_allow_html=True)
                    if b.button("", icon=":material/edit:", key=f"e{i}_{ss.nonce}", type="secondary", help=f"Modifier le niveau {i}"):
                        aller(i, "ar")
            st.write("")
            if st.button("Lancer l'enquête", icon=":material/search:", use_container_width=True, type="primary", key=f"go{ss.nonce}"):
                ss.a_calculer = True
                aller(ETAPE_RESULTAT)


def fmt(n, v):
    if v is None or (isinstance(v, float) and np.isnan(v)):
        return "inconnu"
    if n == "mobile_money":
        return "oui" if v else "non"
    if n == "note_reseau":
        return etoiles(int(v))
    if isinstance(v, float):
        return f"{v:,.1f}".replace(",", " ").replace(".0", "") if n != "variation_conso_pct" else f"{v:+.1f} %"
    return str(v)


def ecran_resultat():
    if ss.a_calculer:
        zone = st.empty()
        with zone.container():
            html("<div class='enquete-scene'>"
                 + scene_video("enquete_loupe_480.mp4", "loupe", 280, bulle="Hmm... je fouille le dossier", boucler=True)
                 + "</div>")
            phrase = st.empty()
            for msg in ["J'examine ses appels...", "Je compte ses recharges...",
                        "Je teste le signal du réseau...", "Je compare avec 4 750 clients...",
                        "Verdict imminent !"]:
                phrase.markdown(f"<p class='enquete-phrase'>{msg}</p>", unsafe_allow_html=True)
                time.sleep(0.5)
        try:
            X = M.ligne_client(ss.client)
            p = float(M.predire(PIPE, X)[0])
            ss.resultat = dict(proba=p, indices=M.indices(PIPE, ss.client, p))
        except Exception as e:
            zone.empty()
            html(bonhomme("erreur", 220, bulle="Aïe, l'enquête a planté !"))
            st.error(f"Erreur pendant la prédiction : {e}")
            ss.a_calculer = False
            return
        ss.a_calculer = False
        ss.nb_pred += 1
        zone.empty()
        gagner(50, "diagnostic")
        if ss.nb_pred >= 5:
            gagner(0, "detective")
        ss.resultat["seuil_badge"] = SEUIL
    r = ss.resultat
    if r is None:
        aller(ETAPE_RECAP, "ar")
    p = r["proba"]
    part = p >= SEUIL
    risque, pastille, couleur = M.niveau_risque(p)
    if part and "alerte" not in ss.badges:
        gagner(0, "alerte")
    if not part and p < M.SEUIL_FAIBLE and "sauveur" not in ss.badges:
        gagner(0, "sauveur")
    frise(ETAPE_RESULTAT, barre=False)
    with st.container(key=f"niveau_{ss.sens}_{ETAPE_RESULTAT}_{ss.nonce}"):
        html(jauge(p, SEUIL))
        cls, titre = ("part", icone("luggage", 30) + " Verdict : il risque de PARTIR") if part else ("reste", icone("house", 30) + " Verdict : il RESTE")
        html(f"<div class='verdict {cls}' style='margin-top:12px'><h2>{titre}</h2>"
             f"<div style='font-size:1.05rem;margin-top:8px'>Probabilité de résiliation : <b>{p * 100:.1f} %</b> · "
             f"Risque : <b><span class='point-risque {pastille}'></span>{risque}</b><br>Alerte dès {SEUIL * 100:.0f} % (décision du modèle).</div></div>")
        if part:
            html(scene_video("resultat_part_480.mp4", "fuite", 280, bulle="Oh non... il fait ses valises !", boucler=False, clip_classe="crop-valise"))
        elif p >= M.SEUIL_FAIBLE:
            html(scene_video("inquiet.mp4", "hesite", 260, bulle="Il reste... mais je le surveille", boucler=True))
        else:
            html(scene_video("resultat_reste_480.mp4", "fete", 280, bulle="Il reste avec nous !", boucler=False, suite="resultat_reste_boucle.mp4"))
    st.write("")
    st.markdown("#### :material/person_search: Indices du détective")
    st.caption("Si on remplaçait cette info par celle d'un client typique, la probabilité bougerait de… (un indice, pas une preuve).")
    if not r["indices"]:
        st.write("Aucun indice marquant : ce client ressemble au client typique.")
    else:
        max_d = max(abs(d) for _, d in r["indices"]) or 0.01
        for c, d in r["indices"]:
            sens = "monte" if d > 0 else "baisse"
            mot = "pousse vers le départ" if d > 0 else "le retient"
            pct = min(100, abs(d) / max_d * 100)
            html(f"<div class='indice-barre {sens}'>"
                 f"<div class='ib-top'>{icone('trending-up' if d > 0 else 'trending-down', 18)} "
                 f"<b>{M.LIBELLES[c]}</b> = {fmt(c, ss.client.get(c))} → {mot} ({d * 100:+.1f} pts)</div>"
                 f"<div class='ib-piste'><span style='width:{pct:.0f}%'></span></div></div>")
    with st.expander("Selon le mode"):
        for m in M.MODES:
            s = M.seuil_du_mode(m, SEUIL_F1, SEUIL_RAPPEL)
            st.markdown(f"{M.ICONES_MODES[M.MODES[m][0]]} {m} → **{':red[:material/luggage: part]' if p >= s else ':green[:material/home: reste]'}**")
    st.write("")
    if st.button("Nouveau client", icon=":material/person_add:", use_container_width=True, type="primary"):
        ss.client, ss.faits = dict(M.TYPIQUE), []
        aller(1)
    if st.button("Modifier ce client", icon=":material/edit:", type="secondary", use_container_width=True):
        aller(1, "ar")


# ------------------------------------------------------------------ mode lot (CSV)
def onglet_lot():
    c1, c2 = st.columns([1.2, 1.6], vertical_alignment="center")
    with c1:
        html(scene_video("enquete_loupe_480.mp4", "loupe", 340, bulle="Donne-moi toute une pile de dossiers !", boucler=True))
    with c2:
        html("<div class='titre-niveau'><span class='pastille'>MISSION LOT</span><h2>Analyse un fichier entier</h2></div>"
             "<p class='sous-titre'>Dépose un CSV de clients (brut ou déjà nettoyé) : j'estime le risque de départ de chacun.</p>")
        ex = ICI / "assets" / "exemple_lot.csv"
        if ex.exists():
            st.download_button("Télécharger un CSV d'exemple", ex.read_bytes(), "exemple_lot.csv", "text/csv", type="secondary", icon=":material/description:")
        f = st.file_uploader("Dépose ton CSV ici", type=["csv"])
    if f is None:
        return
    try:
        brut = pd.read_csv(f, sep=None, engine="python")
        X, y, manq = M.nettoyer_lot(brut)
        if manq:
            html(bonhomme("erreur", 180, bulle="Ce fichier ne ressemble pas à un fichier clients..."))
            st.error("Colonnes manquantes : " + ", ".join(manq)
                     + ". Il faut aussi une colonne anciennete_mois ou date_activation.")
            return
        with st.spinner("Le détective épluche les dossiers..."):
            p = M.predire(PIPE, X)
    except Exception as e:
        html(bonhomme("erreur", 180, bulle="Je n'arrive pas à lire ce fichier !"))
        st.error(f"Erreur : {e}")
        return
    gagner(80 if "lots" not in ss.badges else 0, "lots")
    res = brut.copy()
    res["proba_resiliation"] = np.round(p, 4)
    res["niveau_risque"] = [M.niveau_risque(v)[0] for v in p]
    res["prediction"] = np.where(p >= SEUIL, "part", "reste")
    n_part = int((p >= SEUIL).sum())
    premiers = ["prediction", "niveau_risque", "proba_resiliation"]
    res = res[premiers + [c for c in res.columns if c not in premiers]]
    with st.container(key="lot_resultats"):
        html("<div class='kpis'>"
             f"<div class='kpi'><span>Clients</span><b>{len(res)}</b></div>"
             f"<div class='kpi alerte'><span>Risquent de partir</span><b>{n_part}</b><small>{n_part / max(len(res), 1) * 100:.1f} %</small></div>"
             f"<div class='kpi ok'><span>Restent</span><b>{len(res) - n_part}</b></div>"
             f"<div class='kpi'><span>Proba moyenne</span><b>{p.mean() * 100:.1f} %</b></div>"
             "</div>")
        g1, g2 = st.columns(2)
        with g1:
            html(scene_video("resultat_reste_boucle.mp4", "fete", 240, bulle=f"{len(res) - n_part} restent !", boucler=True))
        with g2:
            html(scene_video("resultat_part_480.mp4", "fuite", 240, bulle=f"{n_part} font leurs valises", boucler=False, clip_classe="crop-valise"))
        if y is not None and y.notna().any():
            ok = y.notna()
            acc = ((p[ok] >= SEUIL).astype(int) == y[ok].astype(int)).mean()
            st.info(f"Colonne `resilie` présente : accuracy = **{acc:.3f}** sur {int(ok.sum())} clients (seuil {SEUIL:.2f}). "
                    "Si ces clients ont servi à l'entraînement, ce score est trop optimiste.")
        table = res.sort_values("proba_resiliation", ascending=False)
        def _style_part(row):
            if row["prediction"] == "part":
                return ["background-color: #fecaca; color: #1f2937;"] * len(row)
            return [""] * len(row)
        try:
            vue = table.style.apply(_style_part, axis=1)
        except Exception:
            vue = table
        st.dataframe(vue, use_container_width=True, height=380,
                     column_config={"proba_resiliation": st.column_config.ProgressColumn("Proba départ", min_value=0, max_value=1, format="percent")})
        st.download_button("Télécharger les résultats (CSV)", table.to_csv(index=False).encode("utf-8-sig"),
                           "resultats_churn.csv", "text/csv", type="primary", icon=":material/download:")
        # descend jusqu'aux résultats
        try:
            import streamlit.components.v1 as components
            components.html("""<script>
              (function(){
                const d = window.parent.document;
                const el = d.querySelector('[class*="st-key-lot_resultats"]');
                if (el) el.scrollIntoView({behavior:'smooth', block:'start'});
              })();
            </script>""", height=0)
        except Exception:
            pass


# ------------------------------------------------------------------ comment ça marche
def onglet_aide():
    c1, c2 = st.columns([1.2, 1.6], vertical_alignment="center")
    with c1:
        html(scene_video("niv2_pointe.mp4", "hesite", 370, bulle="Comment je fais mes enquêtes ?", boucler=True))
    with c2:
        st.markdown(f"""
### :material/menu_book: Comment ça marche
1. **Le dossier** : tu remplis les 14 infos du client en 7 niveaux. L'âge ou la note réseau inconnus sont remplacés par les valeurs typiques (31 ans, note 3) ; si la note manque, le modèle le sait (`note_manquante`). La dépense par recharge et l'ancienneté sont calculées automatiquement.
2. **L'enquête** : le modèle `modele_champion.joblib` (vote souple entre une **régression logistique**, une **forêt aléatoire** et un **HistGradientBoosting**) calcule une **probabilité de résiliation**.
3. **Le verdict** : si la probabilité dépasse **{SEUIL:.2f}** (c'est le `predict()` du modèle), le client est classé « part ». Le cadre « Selon le mode » rappelle aussi les paliers 0,30 et 0,60.

| Mode | Seuil | À quoi ça sert |
|---|---|---|
| :material/target: Décision du modèle | 0,50 | Seuil officiel, le même que `predict()` |
| :material/balance: Score moyen | 0,30 | Palier « à surveiller » |
| :material/notifications_active: Score élevé | 0,60 | Palier « risque élevé » |

**Niveaux de risque** : :green[faible] < 30 % · :orange[moyen] 30–60 % · :red[élevé] ≥ 60 %.

**Les indices du détective** : pour chaque info, on la remplace par celle d'un client typique (médiane du fichier) et on regarde de combien la probabilité change. Ce sont des pistes, pas des preuves.

:material/info: C'est un outil d'aide à la décision, pas une boule de cristal.
""")


# ------------------------------------------------------------------ page
if ss.get("presentation_ok"):
    c_titre, c_son = st.columns([7.6, 2.4], vertical_alignment="center")
    c_titre.markdown("<h1 class='titre-app'>" + icone('search', 40, '#f97316') + " Churn Quest</h1>", unsafe_allow_html=True)
    with c_son:
        with st.container(key="bandeau_outils"):
            t_theme, t_son = st.columns(2)
            # Clés widget distinctes : Streamlit efface la clé d'un toggle s'il n'est pas affiché (page d'accueil).
            if "sombre_ui" not in ss:
                ss.sombre_ui = bool(ss.get("sombre", False))
            if "son_ui" not in ss:
                ss.son_ui = bool(ss.get("son", False))
            ico_theme = ":material/light_mode:" if ss.get("sombre_ui") else ":material/dark_mode:"
            aide_theme = "Revenir au mode clair." if ss.get("sombre_ui") else "Passer en mode sombre."
            t_theme.toggle(ico_theme, key="sombre_ui", help=aide_theme)
            t_son.toggle(":material/volume_up:", key="son_ui", help="Sons de clic (éteints par défaut). Petit son généré dans le navigateur.")
            ss.sombre = bool(ss.sombre_ui)
            ss.son = bool(ss.son_ui)
if not ss.get("presentation_ok"):
    choix = render_presentation()
    if choix == "commencer":
        ss.presentation_ok = True
        ss.client = dict(M.TYPIQUE)
        aller(1)
    elif choix == "exemple":
        ss.presentation_ok = True
        ss.client = dict(M.EXEMPLE)
        ss.faits = list(range(1, N + 1))
        gagner(10, "speedrun")
        aller(ETAPE_RECAP)
    defiler_en_haut()
else:
    t1, t2 = st.tabs([":material/sports_esports: Mission client", ":material/inventory_2: Mission lot (CSV)"])
    with t1:
        banniere_xp()
        e = ss.etape
        if e == 0:
            aller(1)
        elif 1 <= e <= N:
            ecran_niveau(e)
        elif e == ETAPE_RECAP:
            ecran_recap()
        else:
            ecran_resultat()
        defiler_en_haut()
    with t2:
        onglet_lot()


# ------------------------------------------------------------------ badges (à jour après ce tour)
def _html_badge(k, e, n, d):
    ouvert = k in ss.badges
    cls = "badge" + (" new" if k in ss.nouveaux else "") + ("" if ouvert else " off")
    ico = icone(e, 18) if ouvert else icone("lock", 18)
    etat = "" if ouvert else " (verrouillé)"
    return f"<span class='{cls}' title='{n}{etat} : {d}' aria-label='{n}{etat}'>{ico}</span>"
pass  # badges masqués: zone_badges.markdown("<div class='badges compact'>" + "".join(_html_badge(k, e, n, d) for k, (e, n, d) in BADGES.items()) + "</div>", unsafe_allow_html=True)
ss.nouveaux = []
vider_toasts()

import sklearn
if sklearn.__version__ != "1.9.1":
    st.caption("Attention : le modèle a été entraîné avec scikit-learn 1.9.1, une autre version peut donner des écarts.")
