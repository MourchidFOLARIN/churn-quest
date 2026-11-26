"""Première page de Churn Quest : landing du projet, pas le détail technique.

Affichage : render_presentation()
Retour : 'commencer', 'exemple' ou None.
"""
import streamlit as st

from bonhomme import scene_video
from icones import icone


def _html(code: str) -> None:
    st.markdown(code, unsafe_allow_html=True)


def render_presentation():
    """Landing : but du projet, puis boutons pour lancer la mission.

    Retourne 'commencer', 'exemple' ou None.
    """
    ico_pb = icone("luggage", 22, "#f97316")
    ico_sol = icone("life-buoy", 22, "#f97316")
    ico_niveaux = icone("gamepad-2", 22, "#f97316")
    ico_verdict = icone("search", 22, "#f97316")
    ico_csv = icone("clipboard-check", 22, "#f97316")
    ico_qui = icone("user-search", 22, "#f97316")

    _html("<div class='cq-landing'>")

    # ----- HERO : texte + CTA à gauche, mascotte à droite -----
    left, right = st.columns([1.25, 1], vertical_alignment="center")
    with left:
        _html(
            "<div class='cq-hero-txt'>"
            "<p class='cq-kicker'>L'enquête anti-départ</p>"
            "<h1 class='cq-hero-titre'>Churn Quest</h1>"
            "<p class='cq-hero-tag'>Ton client va-t-il <b>rester</b>… ou <b>faire ses valises</b> ?</p>"
            "<p class='cq-pitch'>Certains abonnés d'un opérateur télécom s'apprêtent à "
            "<b>résilier</b>. Ton rôle : remplir leur dossier, lancer l'enquête, et "
            "repérer ceux qui risquent de partir — pour que l'opérateur puisse agir "
            "et les retenir.</p>"
            "</div>"
        )
        with st.container(key="pres_cta"):
            commencer = st.button(
                "Commencer la mission",
                icon=":material/play_arrow:",
                use_container_width=True,
                type="primary",
                key="pres_commencer",
            )
            exemple = st.button(
                "Client d'exemple",
                icon=":material/bolt:",
                type="secondary",
                use_container_width=True,
                key="pres_exemple",
                help="Le client d'exemple du notebook (Littoral, 22 ans, prépayé…).",
            )
    with right:
        _html(scene_video(
            "accueil_salut_loop.mp4",
            "salut",
            380,
            bulle="On repère ceux qui risquent de partir, pour les retenir.",
            boucler=True,
        ))

    # ----- 3 pastilles -----
    _html(f"""
<div class="cq-chips">
  <div class="cq-chip cq-d1">{ico_niveaux}<div><strong>7 niveaux</strong><span>2 infos à chaque fois</span></div></div>
  <div class="cq-chip cq-d2">{ico_verdict}<div><strong>Verdict instantané</strong><span>Il reste, ou il risque de partir</span></div></div>
  <div class="cq-chip cq-d3">{ico_csv}<div><strong>Analyse CSV</strong><span>Tout un lot de clients d'un coup</span></div></div>
</div>
""")

    # ----- Le problème → Notre solution -----
    _html(f"""
<div class="cq-section cq-d2">
  <h2 class="cq-h2">Le problème <span class="cq-fleche">→</span> Notre solution</h2>
  <div class="cq-duo">
    <article class="cq-carte">
      <h3>{ico_pb} Le problème</h3>
      <p>Un client qui part, c'est souvent trop tard pour le retenir. L'opérateur a besoin
      de savoir <b>qui risque de résilier</b>, avant que la valise ne soit déjà faite.</p>
    </article>
    <article class="cq-carte">
      <h3>{ico_sol} Notre solution</h3>
      <p><b>Churn Quest</b> t'embarque dans une enquête ludique : tu constitues le dossier
      d'un abonné, et le détective estime son risque de départ. Objectif : aider l'opérateur
      à intervenir à temps.</p>
    </article>
  </div>
</div>
""")

    # ----- Comment ça marche (timeline horizontale) -----
    _html(f"""
<div class="cq-section cq-d3">
  <h2 class="cq-h2">Comment ça marche</h2>
  <ol class="cq-timeline">
    <li>
      <span class="cq-num">1</span>
      <div class="cq-tl-ico">{ico_niveaux}</div>
      <h3>Le dossier</h3>
      <p>Tu remplis le dossier en <b>7 niveaux</b> (2 infos à chaque fois) : territoire, conso, réclamations…</p>
    </li>
    <li>
      <span class="cq-num">2</span>
      <div class="cq-tl-ico">{ico_verdict}</div>
      <h3>L'enquête</h3>
      <p>Tu lances l'enquête et tu reçois un <b>verdict</b> : il reste, ou il risque de partir.</p>
    </li>
    <li>
      <span class="cq-num">3</span>
      <div class="cq-tl-ico">{ico_csv}</div>
      <h3>Le lot</h3>
      <p>Tu peux aussi déposer un <b>fichier CSV</b> pour analyser tout un lot de clients d'un coup.</p>
    </li>
  </ol>
</div>
""")

    # ----- Pour qui + footer -----
    _html(f"""
<div class="cq-qui cq-d4">
  {ico_qui}
  <div>
    <h3>Pour qui</h3>
    <p>Pour les équipes qui veulent <b>fidéliser</b> leurs abonnés — et pour toi, qui
    explores le projet. Pas besoin d'être data scientist pour lancer une mission.</p>
  </div>
</div>
<p class="cq-note">Derrière le décor, un modèle d'apprentissage automatique
a été entraîné sur les données du notebook du projet. Ce n'est pas une boule de cristal :
c'est un outil d'aide à la décision.</p>
</div>
""")

    with st.container(key="pres_cta_bas"):
        commencer_bas = st.button(
            "Commencer la mission",
            icon=":material/play_arrow:",
            use_container_width=True,
            type="primary",
            key="pres_commencer_bas",
        )

    if commencer or commencer_bas:
        return "commencer"
    if exemple:
        return "exemple"
    return None
