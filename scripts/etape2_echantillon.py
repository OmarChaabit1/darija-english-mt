# Etape 2 - tirer au hasard 50 phrases de DODa pour les verifier a la main
# Utilisation :
#   python3 code/etape2_echantillon.py data/dataset/sentences/sentences.csv
# Resultat : data/echantillon_50.csv, a ouvrir avec LibreOffice et a remplir
#   colonne "jugement" : C = correcte, A = approximative, F = fausse

import sys

import pandas as pd

chemin = sys.argv[1] if len(sys.argv) > 1 else "data/dataset/sentences/sentences.csv"
df = pd.read_csv(chemin)

# random_state fixe : on retombe toujours sur les memes 50 phrases
echantillon = df.sample(n=50, random_state=42)
echantillon.insert(0, "ligne", echantillon.index + 2)  # numero de ligne dans le CSV
echantillon["jugement"] = ""
echantillon["commentaire"] = ""

echantillon.to_csv("data/echantillon_50.csv", index=False)
print("Fichier cree : data/echantillon_50.csv")
