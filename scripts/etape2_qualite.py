# Etape 2 - qualite des donnees : le chiffre 8 et notre echantillon de 50 phrases
# Utilisation (depuis le dossier Projet_Darija) :
#   python3 code/etape2_qualite.py data/dataset/sentences/sentences.csv data/echantillon_50.csv

import sys

import pandas as pd

df = pd.read_csv(sys.argv[1]).fillna("")
ech = pd.read_csv(sys.argv[2]).fillna("")

# 1) le chiffre 8 : dans DODa il remplace la lettre "ha", pas "gh"
avec_8 = df[df["darija"].str.contains(r"[a-zA-Z]8|8[a-zA-Z]")]
print("Phrases ou 8 sert de lettre :", len(avec_8))
print("  dont la colonne arabe contient un ha :", avec_8["darija_ar"].str.contains("ه").sum())

# phrases ou la colonne arabe a mis un ghayn a la place du 8
suspectes = avec_8[avec_8["darija_ar"].str.contains("غ")
                   & ~avec_8["darija_ar"].str.contains("ه")
                   & ~avec_8["darija"].str.lower().str.contains("gh")]
print("  ou le 8 a ete lu comme un ghayn :", len(suspectes))
print(suspectes.head(6).to_string(index=False))

# la plupart des gens ecrivent "h" et pas "8"
mots = df["darija"].str.lower().str.findall(r"[a-z0-9]+").explode().value_counts()
for h, huit in [("hna", "8na"), ("hadchi", "8adchi")]:
    print(f"  {h} : {mots.get(h, 0)} fois, {huit} : {mots.get(huit, 0)} fois")

# le chiffre 4 : pas dans le README, mais utilise pour "gh"
avec_4 = df[df["darija"].str.contains(r"[a-zA-Z]4|4[a-zA-Z]")]
print("Phrases ou 4 sert de lettre :", len(avec_4))
print("  dont la colonne arabe contient un ghayn :", avec_4["darija_ar"].str.contains("غ").sum())
for mot in ["4adi", "4da", "4lt"]:
    print(f"  {mot} : {mots.get(mot, 0)} fois")

# 2) notre echantillon : combien de C, A et F
print("\nNos notes sur l'echantillon :")
notes = ech["jugement"].str.strip().str.upper().value_counts()
for note, nb in notes.items():
    print(f"  {note} : {nb} ({nb / len(ech) * 100:.0f} %)")

# 3) une regle automatique sur la longueur trouve-t-elle les erreurs ?
mots_darija = ech["darija"].str.split().str.len()
mots_eng = ech["eng"].str.split().str.len()
rapport = mots_eng / mots_darija
reperees = ech[(rapport < 0.7) | (rapport > 2.5)]
erreurs = ech["jugement"].str.strip().str.upper().isin(["A", "F"])
print(f"\nRegle de longueur : {len(reperees)} phrases reperees,"
      f" sur {erreurs.sum()} traductions notees A ou F")
print(reperees[["darija", "eng", "jugement"]].to_string(index=False))
