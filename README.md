# Iris Flower Classification Web App

Ce projet met en place une application de machine learning de bout en bout pour classifier une fleur d’iris à partir de ses caractéristiques morphologiques :

- longueur du sépale
- largeur du sépale
- longueur du pétale
- largeur du pétale

Le projet comprend :
- l’entraînement d’un modèle de classification avec TensorFlow/Keras
- la normalisation des données avec un scaler
- la sauvegarde du modèle et du scaler
- une application web Flask permettant de saisir les données utilisateur
- l’affichage de la prédiction dans une interface HTML

## Objectif

L’objectif est de démontrer un pipeline complet de déploiement simple d’un modèle de machine learning :
1. préparation des données
2. entraînement du modèle
3. sauvegarde des artefacts
4. chargement du modèle dans une application Flask
5. prédiction via interface utilisateur

## Structure du projet

```bash
project/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── load_data.py
│   ├── load_model.py
│   ├── load_scaler.py
│   └── predictions.py
│
├── templates/
│   ├── home.html
│   └── prediction.html
│
├── notebooks/
│   ├── 01_model.ipynb
│   ├── 02_api_call.ipynb
│   ├── model.h5
│   └── scaler.pkl
│
└── data/
    └── iris.csv