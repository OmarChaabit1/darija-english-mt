# Petit test pour comprendre BLEU et chrF sur des exemples simples
# Installation : pip install sacrebleu
# Utilisation  : python demo_metriques.py

import sacrebleu

# (traduction de reference, traduction proposee par un "modele")
exemples = [
    ("she is angry at you", "she is angry at you"),    # identique
    ("she is angry at you", "she is mad at you"),      # bon sens, un mot change
    ("she is angry at you", "you at angry is she"),    # bons mots, ordre absurde
    ("the hotels don't seem very comfortable",
     "the hotel doesn't seem very comfortable"),       # presque pareil
    ("calm down", "calm"),                             # trop court
    ("calm down", "take it easy"),                     # bon sens, autres mots
]

for reference, sortie in exemples:
    bleu = sacrebleu.sentence_bleu(sortie, [reference])
    chrf = sacrebleu.sentence_chrf(sortie, [reference])
    print(f"{sortie:42} BLEU = {bleu.score:5.1f}   chrF = {chrf.score:5.1f}")

# dans le projet on calcule les scores sur tout le jeu de test d'un coup
sorties = [s for _, s in exemples]
references = [r for r, _ in exemples]
print("\nBLEU sur l'ensemble :", round(sacrebleu.corpus_bleu(sorties, [references]).score, 1))
print("chrF sur l'ensemble :", round(sacrebleu.corpus_chrf(sorties, [references]).score, 1))
