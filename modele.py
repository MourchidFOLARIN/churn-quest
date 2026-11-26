"""Chargement de modele_champion.joblib, préparation des entrées et prédictions.

Le pipeline (StandardScaler + OneHotEncoder + VotingClassifier) attend les
16 colonnes produites par preprocessing.py, dont 3 variables dérivées :
anciennete_mois, note_manquante et depense_par_recharge. Il n'impute pas
les valeurs manquantes : on les remplace ici par celles d'un client typique.

Les fonctions transformer_zone / transformer_type doivent exister dans
__main__ au moment du joblib.load (références du pickle).
"""
from pathlib import Path
import sys
import unicodedata

import numpy as np
import pandas as pd

from preprocessing import (
    COLONNES_MODELE,
    COLONNES_REQUISES,
    _frame_modele,
    nettoyer,
    preparer_frame_modele,
)

DOSSIER = Path(__file__).resolve().parent


def transformer_zone(X):
    return X.replace({"urbaine": 0, "rurale": 1})


def transformer_type(X):
    return X.replace({"prépayé": 0, "postpayé": 1})


def _enregistrer_transformers():
    """Le pickle référence ces fonctions via __main__, pas via ce module."""
    main = sys.modules.get("__main__")
    if main is not None:
        main.transformer_zone = transformer_zone
        main.transformer_type = transformer_type


_enregistrer_transformers()

DEPARTEMENTS = ["Alibori", "Atacora", "Atlantique", "Borgou", "Collines", "Couffo", "Donga",
                "Littoral", "Mono", "Ouémé", "Plateau", "Zou", "Inconnu"]

# Client d'exemple du notebook (new_df)
EXEMPLE = {"departement": "Littoral", "zone": "urbaine", "age": 22.0, "type_offre": "prépayé",
           "appels_min": 94.8, "data_mo": 1083.0, "sms": 22, "depense_fcfa": 2920.0, "nb_recharges": 4,
           "mobile_money": 0, "reclamations_3m": 2, "note_reseau": 3.0, "variation_conso_pct": -24.4,
           "anciennete_mois": 34.0}

# Client « typique » = médianes / modalités les plus fréquentes du fichier d'entraînement.
# Sert de valeur de départ du formulaire, d'imputation et pour les « indices du détective ».
TYPIQUE = {"departement": "Atlantique", "zone": "rurale", "age": 31.0, "type_offre": "prépayé",
           "appels_min": 112.4, "data_mo": 1551.0, "sms": 17, "depense_fcfa": 4220.0, "nb_recharges": 4,
           "mobile_money": 0, "reclamations_3m": 0, "note_reseau": 3.0, "variation_conso_pct": -0.7,
           "anciennete_mois": 29.0}

LIBELLES = {"departement": "Département", "zone": "Zone", "age": "Âge", "type_offre": "Type d'offre",
            "appels_min": "Minutes d'appel", "data_mo": "Data (Mo)", "sms": "SMS", "depense_fcfa": "Dépense (FCFA)",
            "nb_recharges": "Nombre de recharges", "mobile_money": "Mobile money", "reclamations_3m": "Réclamations (3 mois)",
            "note_reseau": "Note du réseau", "variation_conso_pct": "Variation de conso (%)",
            "anciennete_mois": "Ancienneté (mois)"}

# Décision officielle = modele.predict() du champion, soit le seuil 0,50.
# Les deux autres lignes rappellent les paliers de score de l'appli champion (0,30 et 0,60).
ICONES_MODES = {"precision": ":material/target:", "equilibre": ":material/balance:", "alerte": ":material/notifications_active:"}
MODES = {
    "Décision du modèle (seuil 0,50)": ("precision", 0.50),
    "Score moyen (seuil 0,30)": ("equilibre", 0.30),
    "Score élevé (seuil 0,60)": ("alerte", 0.60),
}

SEUIL_DECISION = 0.50
SEUIL_FAIBLE = 0.30
SEUIL_ELEVE = 0.60


def trouver_modele():
    for p in (DOSSIER / "models" / "modele_final.joblib",
              DOSSIER / "models" / "modele_champion.joblib",
              DOSSIER / "modele_champion.joblib",
              Path.home() / "Téléchargements" / "modele_champion.joblib",
              Path.home() / "Downloads" / "modele_champion.joblib"):
        if p.exists():
            return p
    return None


def _sans_accent(v):
    if not isinstance(v, str):
        return v
    v = unicodedata.normalize("NFKD", v).encode("ascii", "ignore").decode("ascii")
    return v.strip().lower()


class _ModeleNormalise:
    """Le modèle final attend departement/type_offre/zone en minuscules sans accents."""
    def __init__(self, pipe):
        self.pipe = pipe
        self.classes_ = getattr(pipe, "classes_", None)

    def _prep(self, X):
        X = X.copy()
        for c in ("departement", "type_offre", "zone"):
            if c in X.columns:
                X[c] = X[c].astype(object).map(_sans_accent)
        return X

    def predict_proba(self, X):
        return self.pipe.predict_proba(self._prep(X))

    def predict(self, X):
        return self.pipe.predict(self._prep(X))

    def __getattr__(self, nom):
        return getattr(self.pipe, nom)


def charger_modele(chemin):
    import joblib
    _enregistrer_transformers()
    pipeline = joblib.load(chemin)
    if Path(chemin).name == "modele_final.joblib":
        pipeline = _ModeleNormalise(pipeline)
    # Compatibilité avec l'appli : (pipeline, seuil de décision, palier « faible »)
    return pipeline, SEUIL_DECISION, SEUIL_FAIBLE


def seuil_du_mode(mode, seuil_f1, seuil_rappel):
    code, s = MODES[mode]
    if s is not None:
        return s
    if code == "equilibre":
        return round(seuil_f1, 2)
    if code == "alerte":
        return round(seuil_rappel, 2)
    return SEUIL_DECISION


def niveau_risque(p):
    """3 paliers calés sur l'appli champion : faible < 0,30, moyen < 0,60, élevé sinon."""
    if p < SEUIL_FAIBLE:
        return "Faible", "vert", "#2ecc71"
    if p < SEUIL_ELEVE:
        return "Moyen", "orange", "#f39c12"
    return "Élevé", "rouge", "#e74c3c"


def _manquant(v):
    return v is None or (isinstance(v, float) and np.isnan(v)) or (isinstance(v, str) and not str(v).strip())


def _completer(valeurs):
    """Remplit âge / note manquants (le pipeline n'impute pas) et pose note_manquante."""
    d = dict(valeurs)
    if _manquant(d.get("age")):
        d["age"] = TYPIQUE["age"]
    if _manquant(d.get("note_reseau")):
        d["note_reseau"] = TYPIQUE["note_reseau"]
        d["note_manquante"] = 1
    else:
        d.setdefault("note_manquante", 0)
    return d


def ligne_client(valeurs):
    """dict du formulaire -> DataFrame d'une ligne (16 colonnes du champion)."""
    raw = pd.DataFrame([_completer(valeurs)])
    return _frame_modele(nettoyer(raw, avec_cible=False, dedup=False))


def predire(pipeline, X):
    classes = list(getattr(pipeline, "classes_", [0, 1]))
    idx = classes.index(1) if 1 in classes else len(classes) - 1
    return np.asarray(pipeline.predict_proba(X)[:, idx], dtype=float)


def decider(pipeline, X):
    """Décision officielle du modèle (équivalent au seuil 0,50 pour ce VotingClassifier)."""
    return np.asarray(pipeline.predict(X)).ravel().astype(int)


def indices(pipeline, valeurs, proba):
    """« Indices du détective » : on remplace chaque info par celle d'un client typique."""
    res = []
    for c, typ in TYPIQUE.items():
        if c in ("departement",) or valeurs.get(c) == typ:
            continue
        v2 = dict(valeurs)
        v2[c] = typ
        p2 = float(predire(pipeline, ligne_client(v2))[0])
        res.append((c, proba - p2))
    res.sort(key=lambda t: abs(t[1]), reverse=True)
    return [r for r in res if abs(r[1]) >= 0.005][:4]


def _reference():
    return nettoyer(pd.DataFrame([TYPIQUE]), avec_cible=False, dedup=False)


_OUI_NON = {"oui": 1, "o": 1, "1": 1, "1.0": 1, "true": 1, "yes": 1,
            "non": 0, "n": 0, "0": 0, "0.0": 0, "false": 0, "no": 0}


def nettoyer_lot(brut):
    """Nettoie un CSV (brut ou déjà préparé) et le met au format des 16 colonnes du champion.

    Renvoie (X prêt pour le pipeline, vraie étiquette si `resilie` existe sinon None, colonnes manquantes).
    Les notes / numériques absents sont imputés par les valeurs du client typique.
    """
    df = brut.copy()
    df.columns = [str(c).strip() for c in df.columns]
    manquantes = [c for c in COLONNES_REQUISES if c not in df.columns]
    if "anciennete_mois" not in df.columns and "date_activation" not in df.columns:
        manquantes.append("anciennete_mois ou date_activation")
    if manquantes:
        return pd.DataFrame(), None, manquantes

    nettoye = nettoyer(df, avec_cible=False, dedup=False)
    X = preparer_frame_modele(nettoye, reference=_reference())

    y = None
    if "resilie" in df.columns:
        def _lab(v):
            if pd.isna(v):
                return np.nan
            if isinstance(v, (int, float, np.integer, np.floating)) and not isinstance(v, (bool, np.bool_)):
                return float(v)
            token = unicodedata.normalize("NFKD", str(v)).encode("ascii", "ignore").decode().strip().lower()
            return _OUI_NON.get(token, np.nan)
        y = df["resilie"].map(_lab)
    return X, y, manquantes
