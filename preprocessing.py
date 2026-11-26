"""Préparation des entrées pour ``modele_champion.joblib``.

Le fichier du modèle contient le scaling et le OneHotEncoder, mais pas la
création des variables ``anciennete_mois``, ``note_manquante`` et
``depense_par_recharge``. Ce module les construit dans l'ordre attendu.
"""

from __future__ import annotations

import unicodedata
import numpy as np
import pandas as pd


DATE_REFERENCE = pd.Timestamp("2025-01-01")
COLONNES_MODELE = [
    "departement", "zone", "age", "type_offre", "appels_min", "data_mo",
    "sms", "depense_fcfa", "nb_recharges", "mobile_money",
    "reclamations_3m", "note_reseau", "variation_conso_pct",
    "anciennete_mois", "note_manquante", "depense_par_recharge",
]
COLONNES_REQUISES = [
    "departement", "zone", "age", "type_offre", "appels_min", "data_mo",
    "sms", "depense_fcfa", "nb_recharges", "mobile_money",
    "reclamations_3m", "variation_conso_pct",
]
COLONNES_OPTIONNELLES = [
    "id_client", "note_reseau", "date_activation ou anciennete_mois",
]

DEPARTEMENTS = {
    "alibori": "Alibori", "atacora": "Atacora", "atlantique": "Atlantique",
    "borgou": "Borgou", "collines": "Collines", "couffo": "Couffo",
    "donga": "Donga", "littoral": "Littoral", "mono": "Mono",
    "oueme": "Ouémé", "plateau": "Plateau", "zou": "Zou",
    "inconnu": "Inconnu",
}


def _token(value: object) -> str | None:
    if pd.isna(value):
        return None
    return (
        unicodedata.normalize("NFKD", str(value))
        .encode("ascii", "ignore").decode("ascii").strip().lower()
    )


def _departement(value: object) -> object:
    token = _token(value)
    if token is None or not token:
        return "Inconnu"
    return DEPARTEMENTS.get(token, str(value).strip())


def _zone(value: object) -> object:
    token = _token(value)
    return {"urbaine": "urbaine", "rurale": "rurale"}.get(token, np.nan)


def _offre(value: object) -> object:
    token = _token(value)
    if token is None:
        return np.nan
    token = token.replace("-", "").replace("_", "").replace(" ", "")
    if token in {"prepaye", "prepayee"}:
        return "prépayé"
    if token in {"postpaye", "postpayee"}:
        return "postpayé"
    return str(value).strip()


def _binaire(value: object) -> float:
    if isinstance(value, (bool, np.bool_)):
        return float(value)
    token = _token(value)
    mapping = {"oui": 1.0, "o": 1.0, "yes": 1.0, "true": 1.0, "1": 1.0,
               "non": 0.0, "n": 0.0, "no": 0.0, "false": 0.0, "0": 0.0}
    return mapping.get(token, np.nan)


def _parse_date(values: pd.Series) -> pd.Series:
    text = values.astype("string").str.strip()
    parsed = pd.to_datetime(text, format="%Y-%m-%d", errors="coerce")
    for fmt in ("%d/%m/%Y", "%d-%m-%Y"):
        mask = parsed.isna()
        if mask.any():
            parsed.loc[mask] = pd.to_datetime(text.loc[mask], format=fmt, errors="coerce")
    return parsed


def _parse_depense(values: pd.Series) -> pd.Series:
    if pd.api.types.is_numeric_dtype(values):
        return pd.to_numeric(values, errors="coerce")
    text = values.astype("string").str.replace("\u00a0", "", regex=False)
    text = text.str.replace(r"(?i)fcfa", "", regex=True)
    text = text.str.replace(r"\s+", "", regex=True).str.replace(",", "", regex=False)
    text = text.str.replace(r"[^0-9.\-]", "", regex=True)
    return pd.to_numeric(text, errors="coerce")


def nettoyer(raw: pd.DataFrame, avec_cible: bool = False, dedup: bool = False) -> pd.DataFrame:
    """Nettoie les formats bruts et ajoute les variables dérivées disponibles."""
    if not isinstance(raw, pd.DataFrame):
        raise TypeError("Les données doivent être un DataFrame pandas.")
    data = raw.copy()
    if dedup:
        data = data.drop_duplicates(keep="first")

    for column in COLONNES_REQUISES:
        if column not in data.columns:
            raise ValueError(f"Colonne requise absente : {column}")

    data["departement"] = data["departement"].map(_departement)
    data["zone"] = data["zone"].map(_zone)
    data["type_offre"] = data["type_offre"].map(_offre)

    for column in [
        "age", "appels_min", "data_mo", "sms", "nb_recharges",
        "reclamations_3m", "note_reseau", "variation_conso_pct",
    ]:
        if column not in data.columns:
            data[column] = np.nan
        data[column] = pd.to_numeric(data[column], errors="coerce")
    if "depense_fcfa" not in data.columns:
        data["depense_fcfa"] = np.nan
    data["depense_fcfa"] = _parse_depense(data["depense_fcfa"])

    note_missing = data["note_reseau"].isna()
    if "note_manquante" in data.columns:
        existing = data["note_manquante"].map(_binaire).fillna(0).astype(int)
        data["note_manquante"] = np.maximum(existing, note_missing.astype(int))
    else:
        data["note_manquante"] = note_missing.astype(int)

    if "mobile_money" not in data.columns:
        data["mobile_money"] = np.nan
    data["mobile_money"] = data["mobile_money"].map(_binaire)

    if "anciennete_mois" in data.columns:
        tenure = pd.to_numeric(data["anciennete_mois"], errors="coerce")
    else:
        tenure = pd.Series(np.nan, index=data.index, dtype=float)
    if "date_activation" in data.columns:
        dates = _parse_date(data["date_activation"])
        from_date = ((DATE_REFERENCE - dates).dt.days / 30.44).round()
        tenure = tenure.fillna(from_date)
    data["anciennete_mois"] = tenure

    if "depense_par_recharge" in data.columns:
        ratio = pd.to_numeric(data["depense_par_recharge"], errors="coerce")
    else:
        ratio = pd.Series(np.nan, index=data.index, dtype=float)
    missing_ratio = ratio.isna()
    recharge = pd.to_numeric(data["nb_recharges"], errors="coerce").clip(lower=1)
    computed_ratio = data["depense_fcfa"] / recharge
    data["depense_par_recharge"] = ratio.where(~missing_ratio, computed_ratio)

    if avec_cible and "resilie" in data.columns:
        status = data["resilie"].map(_token)
        data["resilie"] = status.map({"non": 0, "oui": 1})
        data = data.loc[data["resilie"].notna()].copy()
        data["resilie"] = data["resilie"].astype("int8")
    return data


def _frame_modele(data: pd.DataFrame) -> pd.DataFrame:
    missing = [column for column in COLONNES_MODELE if column not in data.columns]
    if missing:
        raise ValueError(f"Variables introuvables après prétraitement : {missing}")
    result = data[COLONNES_MODELE].copy()
    for column in [
        "age", "anciennete_mois", "appels_min", "data_mo", "sms",
        "depense_fcfa", "nb_recharges", "reclamations_3m", "note_reseau",
        "variation_conso_pct", "depense_par_recharge", "mobile_money",
        "note_manquante",
    ]:
        result[column] = pd.to_numeric(result[column], errors="coerce")
    result["departement"] = result["departement"].map(_departement)
    result["zone"] = result["zone"].map(_zone)
    result["type_offre"] = result["type_offre"].map(_offre)
    invalid_categories = (
        result["zone"].isna()
        | ~result["zone"].isin({"urbaine", "rurale"})
        | ~result["type_offre"].isin({"prépayé", "postpayé"})
        | ~result["departement"].isin(set(DEPARTEMENTS.values()))
    )
    if invalid_categories.any():
        raise ValueError("Département, zone ou type d'offre invalide : choisissez une modalité connue du modèle.")
    return result


def preparer_frame_modele(data: pd.DataFrame, reference: pd.DataFrame | None = None) -> pd.DataFrame:
    """Retourne les 16 colonnes dans l'ordre exact du pipeline sauvegardé."""
    result = _frame_modele(data)
    variables_numeriques = [
        "age", "anciennete_mois", "appels_min", "data_mo", "sms",
        "depense_fcfa", "nb_recharges", "reclamations_3m", "note_reseau",
        "variation_conso_pct", "depense_par_recharge",
    ]
    if result[variables_numeriques].isna().any().any():
        if reference is None:
            raise ValueError("Valeurs numériques manquantes et aucune base de référence pour les imputer.")
        ref = _frame_modele(reference)
        medians = ref[variables_numeriques].median(numeric_only=True)
        for column in variables_numeriques:
            result[column] = result[column].fillna(medians.get(column, np.nan))
    if result[variables_numeriques].isna().any().any():
        columns = result[variables_numeriques].columns[result[variables_numeriques].isna().any()].tolist()
        raise ValueError(f"Impossible d'imputer ces colonnes avec la base de référence : {columns}")
    return result[COLONNES_MODELE]


def construire_ligne(**values: object) -> pd.DataFrame:
    """Construit une ligne à partir du formulaire individuel de l'interface."""
    raw = pd.DataFrame([{
        "id_client": values.get("id_client"),
        "date_activation": values.get("date_activation"),
        "departement": values.get("departement"),
        "zone": values.get("zone"),
        "age": values.get("age"),
        "type_offre": values.get("type_offre"),
        "appels_min": values.get("appels_min"),
        "data_mo": values.get("data_mo"),
        "sms": values.get("sms"),
        "depense_fcfa": values.get("depense_fcfa"),
        "nb_recharges": values.get("nb_recharges"),
        "mobile_money": values.get("mobile_money"),
        "reclamations_3m": values.get("reclamations_3m"),
        "note_reseau": values.get("note_reseau"),
        "variation_conso_pct": values.get("variation_conso_pct"),
        "note_manquante": values.get("note_manquante", 0),
    }])
    return _frame_modele(nettoyer(raw, avec_cible=False, dedup=False))
