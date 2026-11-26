"""Bonhommes 3D blancs animés (SVG + CSS, 100 % hors ligne).

Chaque bonhomme est dessiné en SVG avec des dégradés doux (style « figurine 3D
blanche sans visage »). Les animations sont des @keyframes CSS définies dans
assets/style.css. Aucune image externe, aucun Internet.

Fonction principale : bonhomme(pose) -> chaîne HTML à afficher avec
st.markdown(html, unsafe_allow_html=True).
"""
import math
from pathlib import Path

# Épaules et hanches (repère du viewBox 0 0 240 280)
EP_G = (86, 112)   # épaule gauche (à gauche de l'écran)
EP_D = (154, 112)  # épaule droite
HANCHE_G = (102, 186)
HANCHE_D = (138, 186)
TETE = (120, 62)
BRAS = 62          # longueur du bras jusqu'à la main


def _defs(p):
    return f"""<defs>
<radialGradient id="{p}peau" cx="35%" cy="28%" r="80%"><stop offset="0%" stop-color="#ffffff"/><stop offset="55%" stop-color="#eef1f6"/><stop offset="100%" stop-color="#b9c3d1"/></radialGradient>
<linearGradient id="{p}membre" x1="0" y1="0" x2="1" y2="0"><stop offset="0%" stop-color="#ffffff"/><stop offset="60%" stop-color="#e7ebf1"/><stop offset="100%" stop-color="#b8c2cf"/></linearGradient>
<radialGradient id="{p}verre" cx="40%" cy="35%" r="70%"><stop offset="0%" stop-color="#ffffff" stop-opacity=".95"/><stop offset="100%" stop-color="#cfe0f5" stop-opacity=".55"/></radialGradient>
<linearGradient id="{p}metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0%" stop-color="#ffffff"/><stop offset="50%" stop-color="#aeb7c4"/><stop offset="100%" stop-color="#eef2f7"/></linearGradient>
<linearGradient id="{p}bleu" x1="0" y1="0" x2="0" y2="1"><stop offset="0%" stop-color="#5aa9ef"/><stop offset="100%" stop-color="#1e6fc4"/></linearGradient>
<radialGradient id="{p}or" cx="35%" cy="30%" r="75%"><stop offset="0%" stop-color="#fff6c4"/><stop offset="60%" stop-color="#f5c542"/><stop offset="100%" stop-color="#c9921a"/></radialGradient>
</defs>"""


# --------------------------------------------------------------- accessoires
# Dessinés dans le repère de la MAIN (main en 0,0, accessoire « debout »).
def _accessoire(nom, p):
    b, o, m, v = f"url(#{p}bleu)", f"url(#{p}or)", f"url(#{p}metal)", f"url(#{p}verre)"
    A = {
        "loupe": f'<g class="a-loupe"><line x1="0" y1="0" x2="20" y2="-30" stroke="{b}" stroke-width="12" stroke-linecap="round"/>'
                 f'<circle cx="38" cy="-58" r="33" fill="{v}" stroke="{m}" stroke-width="8"/>'
                 f'<path d="M22 -70 q10 -12 26 -8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".9"/></g>',
        "telephone": f'<g class="a-vibre"><rect x="-12" y="-38" width="24" height="42" rx="5" fill="#ea580c"/>'
                     f'<rect x="-9" y="-34" width="18" height="30" rx="2" fill="#7cc3ff"/><circle cx="0" cy="0" r="2" fill="#9fb3cc"/></g>',
        "telephone_data": f'<g><rect x="-14" y="-44" width="28" height="48" rx="5" fill="#ea580c"/><rect x="-11" y="-40" width="22" height="36" rx="2" fill="#7cc3ff"/>'
                          f'<rect x="-7" y="-14" width="4" height="8" fill="#1e6fc4" class="a-barre1"/><rect x="-1" y="-20" width="4" height="14" fill="#1e6fc4" class="a-barre2"/>'
                          f'<rect x="5" y="-27" width="4" height="21" fill="#1e6fc4" class="a-barre3"/></g>',
        "piece": f'<g class="a-tourne"><circle cx="0" cy="-22" r="20" fill="{o}" stroke="#c9921a" stroke-width="2"/>'
                 f'<text x="0" y="-15" text-anchor="middle" font-size="19" font-weight="800" fill="#8a5a00" font-family="Arial">F</text></g>',
        "antenne": f'<g><line x1="0" y1="0" x2="0" y2="-62" stroke="{m}" stroke-width="6" stroke-linecap="round"/><circle cx="0" cy="-64" r="6" fill="{b}"/>'
                   f'<path class="a-onde1" d="M-14 -76 a20 20 0 0 1 28 0" stroke="#1e6fc4" stroke-width="4" fill="none" stroke-linecap="round"/>'
                   f'<path class="a-onde2" d="M-24 -86 a34 34 0 0 1 48 0" stroke="#1e6fc4" stroke-width="4" fill="none" stroke-linecap="round"/>'
                   f'<path class="a-onde3" d="M-34 -96 a48 48 0 0 1 68 0" stroke="#1e6fc4" stroke-width="4" fill="none" stroke-linecap="round"/></g>',
        "epingle": f'<g class="a-rebond"><path d="M0 -8 C-18 -30 -20 -44 -20 -52 a20 20 0 0 1 40 0 c0 8 -2 22 -20 44z" fill="{b}"/><circle cx="0" cy="-52" r="8" fill="#fff"/></g>',
        "carte_id": f'<g><rect x="-6" y="-30" width="50" height="34" rx="5" fill="{b}"/><circle cx="6" cy="-15" r="7" fill="#fff"/>'
                    f'<rect x="18" y="-22" width="20" height="4" rx="2" fill="#fff"/><rect x="18" y="-14" width="14" height="4" rx="2" fill="#cfe6ff"/></g>',
        "portefeuille": f'<g><rect x="-20" y="-10" width="40" height="28" rx="6" fill="#2a9d8f"/><rect x="4" y="-2" width="18" height="12" rx="4" fill="#21867a"/>'
                        f'<circle cx="12" cy="4" r="3" fill="{o}"/></g>',
        "sablier": f'<g class="a-sablier"><rect x="-16" y="-50" width="32" height="6" rx="3" fill="{b}"/><rect x="-16" y="-4" width="32" height="6" rx="3" fill="{b}"/>'
                   f'<path d="M-11 -44 L11 -44 L2 -24 L11 -4 L-11 -4 L-2 -24z" fill="{v}" stroke="{m}" stroke-width="2"/><path d="M-6 -8 L6 -8 L0 -16z" fill="#f5c542"/></g>',
        "graphique": f'<g><rect x="-4" y="-46" width="52" height="40" rx="5" fill="#fff" stroke="#1e6fc4" stroke-width="3"/>'
                     f'<polyline class="a-trace" points="2,-14 14,-24 26,-18 40,-38" stroke="#e8554e" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>',
        "valise": f'<g><path d="M-8 2 v-6 a4 4 0 0 1 4 -4 h8 a4 4 0 0 1 4 4 v6" stroke="#6b4a2b" stroke-width="4" fill="none"/>'
                  f'<rect x="-22" y="2" width="44" height="34" rx="6" fill="#c0843f"/><rect x="-22" y="16" width="44" height="4" fill="#8f5d28"/></g>',
        "trophee": f'<g><path d="M-16 -50 h32 v10 a16 16 0 0 1 -32 0z" fill="{o}"/><rect x="-4" y="-25" width="8" height="14" fill="{o}"/><rect x="-12" y="-12" width="24" height="7" rx="2" fill="#c9921a"/></g>',
        "crayon": f'<g><rect x="-4" y="-40" width="8" height="40" rx="2" fill="#f5c542" transform="rotate(25)"/></g>',
    }
    return A.get(nom, "")


def _bras(epaule, angle, cote, p, anim="", accessoire=None):
    """angle en degrés : 0 = bras le long du corps, -90 = vers la droite, +90 = vers la gauche."""
    sx, sy = epaule
    acc = ""
    if accessoire:
        acc = f'<g transform="translate({sx} {sy + BRAS}) rotate({-angle})">{_accessoire(accessoire, p)}</g>'
    return (f'<g transform="rotate({angle} {sx} {sy})"><g class="{anim}" style="transform-origin:{sx}px {sy}px">'
            f'<rect x="{sx - 11}" y="{sy - 8}" width="22" height="{BRAS}" rx="11" fill="url(#{p}membre)"/>'
            f'<circle cx="{sx}" cy="{sy + BRAS}" r="13" fill="url(#{p}peau)"/>{acc}</g></g>')


def _jambe(hanche, angle, p, anim=""):
    hx, hy = hanche
    return (f'<g transform="rotate({angle} {hx} {hy})"><g class="{anim}" style="transform-origin:{hx}px {hy}px">'
            f'<rect x="{hx - 14}" y="{hy - 6}" width="28" height="70" rx="14" fill="url(#{p}membre)"/>'
            f'<ellipse cx="{hx + (4 if hx > 120 else -4)}" cy="{hy + 66}" rx="21" ry="11" fill="url(#{p}peau)"/></g></g>')


def _tete(p, regard=(0, 0), inclinaison=0, anim=""):
    """regard = (dx, dy) en -10..10 : oriente la tête et le reflet du « visage »."""
    dx, dy = regard
    cx, cy = TETE
    rot = inclinaison + dx * 1.1
    return (f'<g transform="translate({dx * 0.7:.1f} {dy * 0.5:.1f}) rotate({rot:.1f} {cx} {cy + 30})">'
            f'<g class="{anim}" style="transform-origin:{cx}px {cy + 30}px">'
            f'<circle cx="{cx}" cy="{cy}" r="37" fill="url(#{p}peau)"/>'
            # reflet = le « visage » : il glisse dans la direction du regard
            f'<ellipse cx="{cx + dx * 1.7:.1f}" cy="{cy + dy * 1.6:.1f}" rx="{17 - abs(dx) * 0.6:.1f}" ry="{21 - abs(dy) * 0.6:.1f}" fill="#ffffff" opacity=".75"/>'
            # ombre douce du côté opposé au regard : donne le volume et l'orientation, sans dessiner de visage
            f'<ellipse cx="{cx - dx * 1.9:.1f}" cy="{cy - dy * 1.5 + 6:.1f}" rx="30" ry="31" fill="#9fabbd" opacity="{0.05 + (abs(dx) + abs(dy)) * 0.006:.2f}"/>'
            f'</g></g>')


def _corps(p):
    return (f'<rect x="80" y="100" width="80" height="96" rx="36" fill="url(#{p}peau)"/>'
            f'<ellipse cx="108" cy="122" rx="14" ry="22" fill="#fff" opacity=".55"/>')


# --------------------------------------------------------------- les poses
# Chaque pose : bras gauche, bras droit, jambes, regard, animations, décor.
POSES = {
    # --- accueil
    "salut": dict(bg=(-12, None, ""), bd=(-150, None, "anim-salut"), regard=(2, -2), corps="anim-respire",
                  tete="anim-hoche", deco="dossier", bulle="Salut big !"),
    # --- niveaux du formulaire (2 champs par page, chacun son geste et son regard)
    "carte": dict(bg=(14, None, ""), bd=(-155, "epingle", "anim-leve"), regard=(5, -6), corps="anim-respire", tete="anim-regarde"),
    "pointe": dict(bg=(28, "carte_id", ""), bd=(-92, None, "anim-pointe"), regard=(9, 3), corps="anim-penche-d", tete=""),
    "telephone": dict(bg=(8, None, ""), bd=(-163, "telephone", "anim-tel"), regard=(-8, 1), inclin=-6, corps="anim-respire",
                      tete="anim-hoche", deco="bulles"),
    "data": dict(bg=(62, "telephone_data", "anim-tel"), bd=(-42, "portefeuille", "anim-balance"), regard=(-6, 7), corps="anim-respire", tete=""),
    "piece": dict(bg=(22, None, ""), bd=(-168, "piece", "anim-leve"), regard=(4, -9), corps="anim-saute-petit", tete=""),
    "antenne": dict(bg=(160, "antenne", "anim-leve"), bd=(-28, None, ""), regard=(-6, -8), corps="anim-respire", tete="anim-regarde"),
    "sablier": dict(bg=(38, "sablier", ""), bd=(-62, "graphique", "anim-balance"), regard=(7, 7), corps="anim-respire", tete="anim-hoche"),
    "recap": dict(bg=(12, None, ""), bd=(-70, "crayon", "anim-ecrit"), regard=(8, 6), corps="anim-respire", tete="anim-hoche", deco="dossier"),
    # --- prédiction / résultats / erreurs
    "loupe": dict(bg=(18, None, ""), bd=(-108, "loupe", "anim-cherche"), regard=(9, 8), corps="anim-penche-d", tete="anim-hoche", deco="dossier"),
    "fete": dict(bg=(150, None, "anim-agite-g"), bd=(-150, "trophee", "anim-agite-d"), regard=(0, -9), corps="anim-saute",
                 jambes=("anim-jambe-fete", "anim-jambe-fete2"), deco="confettis"),
    "fuite": dict(bg=(55, None, "anim-court-bras"), bd=(-8, "valise", "anim-court-bras2"), regard=(9, 5), corps="anim-fuite",
                  jambes=("anim-court-g", "anim-court-d"), deco="sueur", tout="anim-part"),
    "hesite": dict(bg=(10, None, ""), bd=(-168, None, "anim-gratte"), regard=(-3, 2), inclin=8, corps="anim-respire", deco="question"),
    "erreur": dict(bg=(118, None, "anim-haussement"), bd=(-118, None, "anim-haussement"), regard=(0, 4), inclin=-8,
                   corps="anim-respire", deco="question"),
    "grimace": dict(bg=(125, None, "anim-haussement"), bd=(-125, None, "anim-haussement"), regard=(3, 8), inclin=12,
                    corps="anim-respire", tete="anim-hoche", deco="sueur"),
}


def _deco(nom):
    if nom == "dossier":
        return ('<g transform="translate(178 214)"><g class="anim-dossier"><path d="M0 8 h18 l6 -8 h26 v48 h-50z" fill="#1e6fc4"/>'
                '<rect x="4" y="4" width="40" height="34" fill="#fff"/><path d="M-2 18 h54 l-4 34 h-48z" fill="#4a9be8"/></g></g>')
    if nom == "bulles":
        return ('<g font-family="Arial" font-size="13" font-weight="700"><g class="anim-bulle1"><rect x="10" y="40" width="44" height="24" rx="12" fill="#1e6fc4"/>'
                '<text x="32" y="57" fill="#fff" text-anchor="middle">SMS</text></g>'
                '<g class="anim-bulle2"><rect x="18" y="80" width="36" height="22" rx="11" fill="#5aa9ef"/><text x="36" y="96" fill="#fff" text-anchor="middle">...</text></g></g>')
    if nom == "confettis":
        couleurs = ["#1e6fc4", "#f5c542", "#e8554e", "#2a9d8f", "#5aa9ef", "#9b5de5"]
        s = ""
        for i in range(16):
            x = 15 + (i * 53) % 210
            s += (f'<rect class="confetti" x="{x}" y="-10" width="8" height="12" rx="2" fill="{couleurs[i % 6]}" '
                  f'style="animation-delay:{(i * 0.17) % 1.6:.2f}s;animation-duration:{1.6 + (i % 4) * 0.35:.2f}s"/>')
        return s
    if nom == "sueur":
        return ('<g class="anim-sueur"><path d="M84 40 q-6 10 0 14 q6 -4 0 -14z" fill="#7cc3ff"/>'
                '<path d="M74 60 q-5 8 0 11 q5 -3 0 -11z" fill="#7cc3ff"/></g>')
    if nom == "question":
        return '<text class="anim-question" x="170" y="40" font-size="46" font-weight="900" fill="#1e6fc4" font-family="Arial">?</text>'
    return ""


def bonhomme(pose="salut", taille=230, bulle=None):
    """Renvoie le HTML d'un bonhomme animé."""
    c = POSES[pose]
    p = f"b{pose}"  # préfixe unique des dégradés par pose
    ag, accg, animg = c["bg"]
    ad, accd, animd = c["bd"]
    jg, jd = c.get("jambes", ("", ""))
    lean_d = 0
    corps_svg = (
        f'<ellipse class="ombre" cx="120" cy="262" rx="58" ry="9" fill="#1e3c6e" opacity=".16"/>'
        f'<g class="{c.get("tout", "")}"><g class="{c["corps"]}">'
        + _jambe(HANCHE_G, 4 + lean_d, p, jg) + _jambe(HANCHE_D, -4 + lean_d, p, jd)
        + _bras(EP_G, ag, "g", p, animg, accg)
        + _corps(p)
        + _tete(p, c["regard"], c.get("inclin", 0), c.get("tete", ""))
        + _bras(EP_D, ad, "d", p, animd, accd)
        + (_deco("sueur") if c.get("deco") == "sueur" else "")
        + "</g></g>"
    )
    deco = _deco(c.get("deco")) if c.get("deco") not in (None, "sueur") else ""
    texte = bulle if bulle is not None else c.get("bulle")
    bulle_html = f'<div class="bulle">{texte}</div>' if texte else ""
    svg = (f'<svg class="bonhomme pose-{pose}" viewBox="0 -45 240 325" width="{taille}" height="{int(taille * 1.35)}" '
           f'xmlns="http://www.w3.org/2000/svg">{_defs(p)}{corps_svg}{deco}</svg>')
    return _une_ligne(f'<div class="scene-bonhomme">{bulle_html}{svg}</div>')


def jauge(proba, seuil):
    """Jauge de risque demi-cercle avec aiguille animée et repère du seuil choisi."""
    cx, cy, r = 150, 150, 110

    def pt(v, rr=r):
        a = math.pi * (1 - v)
        return cx + rr * math.cos(a), cy - rr * math.sin(a)

    def arc(v0, v1, couleur):
        x0, y0 = pt(v0)
        x1, y1 = pt(v1)
        return (f'<path d="M{x0:.1f} {y0:.1f} A{r} {r} 0 0 1 {x1:.1f} {y1:.1f}" stroke="{couleur}" '
                f'stroke-width="26" fill="none"/>')

    zones = arc(0, 0.30, "#2ecc71") + arc(0.30, 0.60, "#f39c12") + arc(0.60, 1, "#e74c3c")
    sx0, sy0 = pt(seuil, r - 22)
    sx1, sy1 = pt(seuil, r + 22)
    angle = -90 + 180 * proba
    nom = f"aiguille{int(proba * 1000)}"
    html = (f'<style>@keyframes {nom}{{0%{{transform:rotate(-90deg)}}60%{{transform:rotate({angle + 8:.1f}deg)}}'
            f'100%{{transform:rotate({angle:.1f}deg)}}}}</style>'
            f'<div class="jauge"><svg viewBox="0 0 300 200" width="100%" style="overflow:visible">{zones}'
            f'<line x1="{sx0:.1f}" y1="{sy0:.1f}" x2="{sx1:.1f}" y2="{sy1:.1f}" stroke="#ea580c" stroke-width="4" stroke-dasharray="5 3"/>'
            f'<text x="{sx1:.1f}" y="{sy1 - 6:.1f}" font-size="14" fill="#ea580c" text-anchor="middle" font-family="Arial,sans-serif">seuil</text>'
            f'<g class="aiguille" style="transform-origin:{cx}px {cy}px;animation:{nom} 1.8s cubic-bezier(.2,1.4,.4,1) forwards;transform:rotate(-90deg)">'
            f'<polygon points="{cx - 7},{cy} {cx + 7},{cy} {cx},{cy - r + 8}" fill="#ea580c"/></g>'
            f'<circle cx="{cx}" cy="{cy}" r="14" fill="#ea580c"/><circle cx="{cx}" cy="{cy}" r="6" fill="#fff"/>'
            f'<text x="16" y="194" font-size="14" fill="#1f2937" font-family="Arial,sans-serif">0 %</text>'
            f'<text x="248" y="194" font-size="14" fill="#1f2937" font-family="Arial,sans-serif">100 %</text></svg>'
            f'<div class="jauge-valeur" data-cible="{proba * 100:.1f}">0,0 %</div></div>')
    return _une_ligne(html)


def _une_ligne(html):
    """st.markdown transforme les lignes indentées en bloc de code : on met tout sur une ligne."""
    return " ".join(l.strip() for l in html.splitlines())


# ------------------------------------------------------------------ clips vidéo (fond blanc, H.264)
import base64

VIDEOS = Path(__file__).resolve().parent / "assets" / "videos"
_URI = {}


def _uri_video(nom):
    if nom not in _URI:
        f = VIDEOS / nom
        if not f.exists():
            return None
        _URI[nom] = "data:video/mp4;base64," + base64.b64encode(f.read_bytes()).decode("ascii")
    return _URI[nom]


def _particules(n=8):
    spans = "".join(f'<span style="--i:{i}"></span>' for i in range(n))
    return f'<div class="particules" aria-hidden="true">{spans}</div>'


def scene_video(nom, pose_secours="salut", taille=250, bulle=None, boucler=True, suite=None, particules=False, clip_classe=""):
    """Intègre un clip mp4 (autoplay, muet). Si le fichier manque, on revient au SVG."""
    uri = _uri_video(nom)
    if not uri:
        return bonhomme(pose_secours, taille, bulle)
    attrs = "autoplay muted playsinline"
    if boucler and not suite:
        attrs += " loop"
    data_suite = ""
    if suite and _uri_video(suite):
        data_suite = " data-boucle=\"" + _uri_video(suite) + "\""
    secours = bonhomme(pose_secours, taille, bulle=None)
    bulle_html = f'<div class="bulle">{bulle}</div>' if bulle else ""
    onerr = "this.style.display=\'none\';var s=this.parentNode.querySelector(\'.secours\');if(s)s.style.display=\'block\';"
    video = (
        "<video class=\"clip-bonhomme\" " + attrs + data_suite
        + " onerror=\"" + onerr + "\">"
        + "<source src=\"" + uri + "\" type=\"video/mp4\"></video>"
        + "<div class=\"secours\" style=\"display:none\">" + secours + "</div>"
    )
    dots = _particules() if particules else ""
    extra = (" " + clip_classe) if clip_classe else ""
    return _une_ligne(
        f'<div class="scene-video" style="--taille:{taille}px">{bulle_html}'
        f'<div class="cadre-clip{extra}">{dots}{video}</div></div>'
    )
