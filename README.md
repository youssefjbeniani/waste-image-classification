# Classification d’images de déchets

Mini-projet IA & Machine Learning — LCE3_IoT3, 2026–2027.

Le notebook compare un k-NN et des forêts aléatoires pour classer des images en trois catégories : plastique, papier et verre. Il contient les explications, les mesures et les résultats obtenus sur un test initial et un lot de contrôle distinct.

## Contenu

- `AKREMI_JBENIANI_ABDEDDAIEM_TLICH_V2_Notebook.ipynb` — notebook exécuté avec l’exploration, les modèles et l’évaluation.
- `donnees.py` — sélection et récupération des images du jeu de données.

## Données

Source : [Garbage Classification v2, sumn2u, Kaggle](https://www.kaggle.com/datasets/sumn2u/garbage-classification-v2), version 12. Le notebook récupère uniquement les images utiles du dossier `original/`. Aucune donnée n’est stockée dans ce dépôt.

## Exécution

Environnement utilisé : Python 3.12, JupyterLab, NumPy 2.5.5, pandas 3.0.1, SciPy 1.18.1, scikit-learn 1.9.1, Pillow 13.0.0 et Matplotlib 3.11.2.

Créer un environnement virtuel, installer les versions indiquées, puis ouvrir le notebook depuis le même dossier que `donnees.py`. Une connexion Internet est nécessaire au premier chargement. En cas de problème réseau, télécharger la version 12 de l’archive Kaggle et la placer à côté du notebook sous le nom `garbage-v12.zip`.

Le modèle propose uniquement l’une des trois classes étudiées et n’a pas été déployé sur une poubelle connectée.

## Membres

Mohamed Naceur Akremi, Youssef Jbeniani, Adem Abdeddaiem et Ihsen Tlich.

