# 🧠 Impact des réseaux sociaux sur la santé mentale des adolescents

## 📊 Présentation du projet
Ce projet analyse l’impact de l’utilisation des réseaux sociaux sur la santé mentale des adolescents à partir d’un dataset de 140 individus.

L’objectif est d’explorer les relations entre le temps passé sur les réseaux sociaux, le stress, le sommeil, l’anxiété et les indicateurs de dépression.

Ce projet a été réalisé avec Python dans un contexte d’apprentissage Data Engineering / Data Analysis junior.

---

## 🎯 Objectifs
- Charger et explorer un dataset CSV
- Nettoyer et préparer les données
- Réaliser une analyse exploratoire (EDA)
- Visualiser les relations entre variables
- Exporter un dataset propre

---

## 📂 Dataset
Le dataset contient 140 lignes et les variables suivantes :

- âge
- genre
- heures quotidiennes sur les réseaux sociaux
- plateformes utilisées
- heures de sommeil
- temps d’écran avant le coucher
- performance académique
- activité physique
- niveau d’interaction sociale
- niveau de stress
- niveau d’anxiété
- niveau d’addiction
- indicateur de dépression

---

## 🛠️ Technologies utilisées
- Python 🐍
- Pandas
- NumPy
- Matplotlib
- Seaborn

---

## 🔄 Pipeline de données (ETL)

### 1. Extraction
- Chargement du fichier CSV avec Pandas

### 2. Transformation
- Gestion des valeurs manquantes
- Suppression des doublons
- Standardisation des noms de colonnes
- Analyse exploratoire des données

### 3. Chargement
- Export du dataset nettoyé en CSV

---

## 📊 Visualisations principales

- Distribution du niveau de stress (histogramme)
- Relation entre usage des réseaux sociaux et stress (nuage de points)
- Matrice de corrélation entre les variables (heatmap)

---

## 📈 Résultats et observations
- Une utilisation plus élevée des réseaux sociaux peut être associée à un niveau de stress plus élevé
- Le temps d’écran avant le coucher semble influencer la qualité du sommeil
- Plusieurs variables liées au mode de vie montrent des corrélations avec la santé mentale

---

## 📁 Fichier généré
- clean_data.csv (dataset nettoyé)

---

## 🚀 Comment exécuter le projet

```bash
pip install pandas numpy matplotlib seaborn
python impactmediasociaux.py
