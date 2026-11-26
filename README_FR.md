# Churn Quest — prototype Streamlit « façon jeu »

Interface ludique pour ton modèle de résiliation `mouchid_v2.joblib` : un détective (bonhomme 3D blanc,
dessiné en SVG + animations CSS, **sans Internet**) t'accompagne pendant tout le parcours.

## Lancer l'application
```bash
cd ~/Projets/churn_streamlit
/usr/bin/python3 -m streamlit run app.py
```
L'appli force un thème clair (fichier `.streamlit/config.toml`). Si tu avais déjà lancé Streamlit, arrête-le avec `Ctrl + C` puis relance la commande : le fichier de thème n'est lu qu'au démarrage. Même si tu choisis le thème sombre dans Réglages, les textes des cartes restent foncés sur fond clair pour rester lisibles.
Un interrupteur **Sons de clic** (éteint par défaut) se trouve dans la barre latérale : le son est généré dans le navigateur, sans fichier.

Puis ouvre http://localhost:8501 (le navigateur s'ouvre en général tout seul). `Ctrl + C` dans le terminal pour arrêter.

Si Streamlit manque : `/usr/bin/python3 -m pip install --user --break-system-packages streamlit`

## Ce qu'il y a dans l'appli
* **Mission client** : accueil → **7 niveaux de 2 champs** → récap « boss final » → enquête (loupe) → verdict.
  À chaque niveau le bonhomme regarde dans une direction différente et fait un geste lié aux champs
  (épingle de carte, pointe l'âge avec sa carte d'identité, téléphone à l'oreille, smartphone + portefeuille,
  pièce qui tourne, antenne qui émet, sablier + graphique). Le passage au niveau suivant fait **glisser** la carte
  vers le haut (retour = glissement vers le bas) et remonte en haut de la page.
  XP (+20 par niveau, +50 par enquête, +80 pour un lot), niveau du joueur et 8 badges.
* **Verdict** : jauge animée avec le seuil du mode, probabilité, niveau de risque (faible < 22 %, à surveiller 22–34 %, élevé 34–50 %, très élevé ≥ 50 %),
  bonhomme qui **saute de joie** (reste), **hésite** (reste mais risque ≥ 22 %) ou **s'enfuit avec sa valise** (part),
  « indices du détective » (quelles infos poussent la probabilité) et le verdict dans les 3 modes.
* **Seuil fixe** : 0,34 (mode équilibré, lu dans `mouchid_v2.joblib`). Le cadre « Selon le mode » de l'écran résultat compare aussi les seuils 0,50 et 0,22.
* **Client d'exemple** : le `new_df` de ton notebook (Littoral, 22 ans, prépayé…) → 64,8 % de risque.
* **Mission lot (CSV)** : dépose `abonnes_brut.csv` (brut) ou un tableau déjà nettoyé ; le même nettoyage que
  `nettoyer_pour_pipeline` est appliqué (sans supprimer de lignes), puis tu télécharges `resultats_churn.csv`.
  Si la colonne `resilie` est présente, l'appli affiche l'accuracy sur le fichier. `assets/exemple_lot.csv` = 30 clients pour tester.
* **Comment ça marche** : explication courte du modèle, des seuils et des limites.

## Fichiers
| Fichier | Rôle |
|---|---|
| `app.py` | l'application (écrans, navigation, XP/badges, modes, lot) |
| `modele.py` | chargement du modèle, nettoyage des données, prédiction, indices |
| `bonhomme.py` | les bonhommes SVG animés (14 poses) et la jauge de risque |
| `icones.py` | icônes vectorielles Lucide (licence ISC) intégrées en local, pour le HTML |
| `assets/style.css` | thème blanc/bleu, boutons « jeu », animations (keyframes) |
| `assets/videos/` | clips du bonhomme (accueil en boucle, enquête, reste, part) |
| `assets/exemple_lot.csv` | petit fichier pour tester le mode lot |
| `models/mouchid_v2.joblib` | ton modèle (copie de ~/Téléchargements) |

## Icônes
Aucun emoji : les widgets Streamlit (onglets, boutons, champs, modes) utilisent les **Material Symbols** intégrés à Streamlit (`:material/nom:`), et le HTML personnalisé (badges, frise, verdict, indices) utilise des **icônes Lucide** en SVG copiées dans `icones.py`. Tout fonctionne hors ligne.

## À savoir
* Le modèle a été entraîné avec **scikit-learn 1.9.1** : garde cette version pour le charger.
* L'appli cherche le modèle dans `models/`, puis dans `~/Téléchargements/`.
* Âge, note réseau et département peuvent rester **inconnus** : le pipeline gère les valeurs manquantes.
* Accuracy ≈ 0,91 au mieux : c'est un outil d'aide à la décision, pas une certitude.
