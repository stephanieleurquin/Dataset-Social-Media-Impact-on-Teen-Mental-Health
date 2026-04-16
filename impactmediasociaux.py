# les bibliotheques


import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

 # charger le dataset

df = pd.read_csv (r"C:\Users\leurq\Downloads\archive (2)\Teen_Mental_Health_Dataset.csv")
df.head()
df.info()
df.describe()
#Nettoyage des données ( data cleaning)
#a Vérifier les valeurs manquantes
df.isnull().sum()
#supprimer ou remplir
df = df.dropna() #supprime les lignes vides

#supprimer des doublons
df= df.drop_duplicates()

#reommer les colonnes ( si besoin)
df.columns = df.columns.str.lower().str.replace(" ", "_")
#verifier les types de données
df.dtypes

#Analyse simple
# exemple avec panda
df.groupby("gender")["stress_level"].mean()
#Visualisation avec Matplotlib/seaborn)
#exemple d'histograme
sns.histplot(df["stress_level"])
plt.title("Distribution du stress")
plt.show()
#export CSV propre
df.to_csv("clean_data.csv",index=False)
#ajouter un graphique
sns.scatterplot(
    x= "daily_social_media_hours",
    y= "stress_level",
    data = df

)
plt.title("reseaux sociaux vs stress")
plt.show()

#ajouter des corrélation globale
plt.figure(figsize=(10,6))
sns.heatmap(df.corr(numeric_only= True), annot =True)
plt.title("corrélation des variables")
plt.show()







