# Etape 1 - quelques chiffres sur le fichier sentences.csv de DODa
# (ce sont les chiffres utilises dans la definition du probleme)
#
# Recuperer les donnees :
#   git clone --depth 1 https://github.com/darija-open-dataset/dataset
# Utilisation :
#   python etape1_stats.py dataset/sentences/sentences.csv

import re
import sys
from collections import Counter

import pandas as pd

chemin = sys.argv[1] if len(sys.argv) > 1 else "dataset/sentences/sentences.csv"
df = pd.read_csv(chemin)

print("Nombre de phrases :", len(df))
print("Colonnes :", list(df.columns))

# valeurs manquantes et doublons
print("Traductions anglaises vides :", df["eng"].isna().sum())
print("Phrases Darija en double :", df["darija"].duplicated().sum())

# longueur moyenne des phrases (en mots)
for col in ["darija", "eng"]:
    nb_mots = df[col].dropna().str.split().str.len()
    print(f"Longueur moyenne ({col}) : {nb_mots.mean():.1f} mots")

# un meme mot ecrit de plusieurs facons : "beaucoup"
variantes = ["bezzaf", "bzaf", "bzzaf", "bezaf", "bzf", "bzaaf"]
compteur = Counter()
for phrase in df["darija"].str.lower():
    for mot in re.findall(r"[a-z0-9']+", phrase):
        if mot in variantes:
            compteur[mot] += 1
print("Ecritures de 'beaucoup' :", dict(compteur.most_common()))

# phrases qui utilisent un chiffre comme une lettre (3, 7, 9, 5 ...)
avec_chiffre = df["darija"].str.contains(r"[a-zA-Z][2-9]|[2-9][a-zA-Z]")
print(f"Phrases avec un chiffre-lettre : {avec_chiffre.mean() * 100:.0f} %")
