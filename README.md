# Churn Quest

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.67-FF4B4B?logo=streamlit&logoColor=white)](https://streamlit.io/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.9.1-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)

Application Streamlit ludique pour estimer le **risque de résiliation** des abonnés d'un opérateur télécom au Bénin.

> Ton client va-t-il rester… ou faire ses valises ?

## But du projet

Lorsqu'un abonné part, il est souvent trop tard pour le retenir. L'opérateur a besoin de savoir **qui risque de résilier**, avant que la valise ne soit déjà faite.

**Churn Quest** embarque cette question dans une enquête : tu constitues le dossier d'un client (territoire, offre, consommation, réclamations…), et un détective — le bonhomme 3D animé — estime son risque de départ. L'objectif est d'aider l'opérateur à intervenir à temps. Ce n'est pas une boule de cristal : c'est un outil d'aide à la décision, entraîné sur les données du projet, exprimé en **FCFA** et calé sur le contexte béninois (départements, prépayé / postpayé, Mobile Money).

## Aperçu

Page d'accueil — le but du projet, en une lecture :

![Page d'accueil de Churn Quest](docs/images/01_accueil.png)

Mission client — 7 niveaux, 2 informations à chaque fois, accompagnés par le détective :

![Niveau 1 : le territoire](docs/images/02_niveau.png)

Récapitulatif du dossier, prêt pour l'enquête :

![Récapitulatif du dossier client](docs/images/03_recap.png)

Verdict : jauge, probabilité, niveau de risque et indices du détective :

![Écran de résultat avec jauge et verdict](docs/images/04_resultat.png)

Mission lot — dépôt d'un fichier CSV pour analyser tout un portefeuille :

![Mode lot : dépôt d'un fichier CSV](docs/images/05_mode_lot.png)

## Fonctionnalités

- **Page d'accueil** qui explique le but du projet, avec un accès direct à la mission ou au client d'exemple.
- **Mission client** en 7 niveaux (2 champs par niveau) : territoire, profil, appels et SMS, data et Mobile Money, dépense et recharges, réseau, ancienneté et variation de consommation.
- **Bonhomme 3D animé** (clips vidéo, avec repli SVG) à chaque étape, du dossier jusqu'au verdict.
- **Verdict instantané** : jauge, probabilité de résiliation, décision officielle au seuil de 0,50, niveau de risque (faible / moyen / élevé) et **indices du détective** (quelles infos poussent vers le départ ou la fidélité).
- **Comparaison de paliers** (« Selon le mode ») : le seuil officiel 0,50, plus les repères 0,30 (à surveiller) et 0,60 (risque élevé).
- **Mission lot (CSV)** : nettoyage automatique d'un fichier brut ou déjà préparé, indicateurs de synthèse, tableau trié et export `resultats_churn.csv`.
- **Thème blanc et orange**, avec un mode sombre optionnel.

## Comment ça marche

```mermaid
flowchart LR
  A[Données client<br>formulaire ou CSV] --> B[Nettoyage<br>preprocessing.py]
  B --> C[Variables dérivées<br>ancienneté, note manquante,<br>dépense par recharge]
  C --> D[Pipeline scikit-learn<br>imputation, scaling, one-hot<br>+ régression logistique]
  D --> E[Probabilité de résiliation]
  E --> F{Seuil 0,50}
  F -->|≥ 0,50| G[Part]
  F -->|< 0,50| H[Reste]
  E --> I[Niveau de risque<br>faible · moyen · élevé]
```

1. **Entrée** — soit le formulaire des 7 niveaux, soit un CSV. Les formats un peu irréguliers sont acceptés (dépense écrite avec « FCFA », oui / non, date d'activation, etc.).
2. **Prétraitement** — normalisation des catégories (département, zone, type d'offre, Mobile Money) et calcul de trois variables dérivées : `anciennete_mois` (à partir de la date d'activation si besoin, référence au 1er janvier 2025), `note_manquante`, et `depense_par_recharge`.
3. **Modèle** — le fichier chargé en priorité est `models/modele_final.joblib`, un `Pipeline` scikit-learn (imputation, mise à l'échelle, encodage one-hot, puis `LogisticRegression`). S'il est absent, l'application se rabat sur `models/modele_champion.joblib`. Le modèle a été entraîné avec **scikit-learn 1.9.1** : il faut cette version pour le recharger fidèlement.
4. **Décision** — la probabilité officielle est lue par `predict_proba` ; le client est classé « part » dès que cette probabilité atteint **0,50** (équivalent à `predict()`). Le niveau de risque, lui, utilise trois paliers : **faible** en dessous de 30 %, **moyen** de 30 à 60 %, **élevé** à partir de 60 %.

Les **indices du détective** remplacent chaque information par celle d'un client typique (médianes / modalités les plus fréquentes du fichier d'entraînement) et mesurent l'écart de probabilité. Ce sont des pistes, pas des preuves.

## Structure du projet

```
├── app.py                 # navigation, écrans, mission client et mission lot
├── presentation.py        # page d'accueil
├── theme.py               # thème blanc / orange et mode sombre
├── bonhomme.py            # jauge, bonhomme SVG et intégration des clips
├── icones.py              # icônes vectorielles locales
├── modele.py              # chargement du modèle, prédiction, indices, lot
├── preprocessing.py       # nettoyage et variables dérivées
├── requirements.txt
├── demo_clients.csv       # 25 clients prêts à déposer en mode lot
├── .streamlit/config.toml # thème Streamlit
├── assets/
│   ├── style.css
│   ├── exemple_lot.csv    # autre fichier d'exemple, téléchargeable dans l'app
│   ├── fonts/
│   └── videos/            # clips du détective
├── models/
│   ├── modele_final.joblib
│   └── modele_champion.joblib
└── docs/images/           # captures du README
```

## Installation et lancement local

Prérequis : **Python 3.14** (la version utilisée pour développer et déployer le projet) et les dépendances de `requirements.txt`.

```bash
git clone https://github.com/MourchidFOLARIN/churn-quest.git
cd churn-quest
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

L'application s'ouvre en général sur [http://localhost:8501](http://localhost:8501). Arrêt : `Ctrl + C` dans le terminal.

Le thème clair (fond `#fffaf5`, accent `#f97316`) est lu dans `.streamlit/config.toml` au démarrage. Si Streamlit tournait déjà, relance-le pour prendre le fichier en compte.

## Utiliser le mode lot

Dans l'onglet **Mission lot (CSV)** :

1. Optionnel : télécharge le CSV d'exemple proposé dans l'interface (`assets/exemple_lot.csv`).
2. Ou dépose directement [`demo_clients.csv`](demo_clients.csv), fourni à la racine du dépôt (25 clients, prêts pour une démonstration).
3. L'application nettoie le fichier, estime le risque de chaque ligne, affiche un résumé (effectifs, probabilité moyenne) puis un tableau.
4. Télécharge le résultat : `resultats_churn.csv`.

Colonnes attendues (les noms exacts, le séparateur est détecté automatiquement) :

`departement`, `zone`, `age`, `type_offre`, `appels_min`, `data_mo`, `sms`, `depense_fcfa`, `nb_recharges`, `mobile_money`, `reclamations_3m`, `variation_conso_pct`, et **soit** `anciennete_mois`, **soit** `date_activation`. Les colonnes `id_client` et `note_reseau` sont facultatives.

`demo_clients.csv` contient aussi `id_client` et `note_reseau`, ce qui facilite la lecture des résultats.

## Déploiement sur Streamlit Community Cloud

1. Connecte-toi sur [share.streamlit.io](https://share.streamlit.io) avec ton compte GitHub.
2. Crée une application à partir du dépôt **[MourchidFOLARIN/churn-quest](https://github.com/MourchidFOLARIN/churn-quest)**.
3. Réglages :
   - branche : `main`
   - fichier principal : `app.py`
   - dans **Advanced settings**, choisis **Python 3.14** (la version 3.12 proposée par défaut risque d'échouer avec scikit-learn 1.9.1).
4. Déploie, puis ouvre l'URL fournie par Streamlit.

## Auteur

**FOLARIN Mourchid** (alias Notfound)  
L3 GEI, parcours Info-Télécoms — INSTI Lokossa  
GitHub : [MourchidFOLARIN](https://github.com/MourchidFOLARIN)
