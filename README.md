# Darija to English machine translation (Latin script)

Translating Moroccan Arabic (Darija), written in Latin letters and digits as people type it
(`chnou mouchkiltek?`), into English.

Student project, Master AIRO, Université Moulay Ismaïl (Faculté des Sciences de Meknès), 2026-2027.
Authors: Omar Chaabit and Driss Lamdarhri.

## Question

For a low-resource language, does a mid-sized translation model fine-tuned on a community corpus
do better than a general-purpose language model guided by a few examples?

| System | Description |
|---|---|
| A | NLLB-200 distilled 600M, as released |
| B | The same model fine-tuned on 38,190 DODa pairs |
| C | Qwen2.5-7B-Instruct (4-bit), instruction only |
| D | Qwen2.5-7B-Instruct (4-bit), instruction and 5 examples |

## Results

Scored with sacreBLEU 2.6.0, case-insensitive
(`nrefs:1|case:lc|eff:no|tok:13a|smooth:exp|version:2.6.0`).

| System | Sentences | BLEU | chrF |
|---|---|---|---|
| Copy the Darija sentence | full test (4,775) | 0.3 | 9.7 |
| A | full test (4,775) | 0.6 | 10.7 |
| **B** | full test (4,775) | **30.3** | **47.4** |
| A | sample of 500 | 0.6 | 10.8 |
| B | sample of 500 | **35.8** | **51.6** |
| C | sample of 500 | 1.4 | 18.2 |
| D | sample of 500 | 2.0 | 17.9 |

System A copies its input unchanged for 51% of the test sentences; system B does so for 3 out of 4,775.

### Human evaluation

Under revision. Results will be added once the ratings have been checked.

## Data quality

Two checks that change how the scores should be read:

- We reviewed 50 random DODa pairs by hand: 27 correct, 10 acceptable but incomplete, 13 wrong
  (`audit/doda_50_pairs_reviewed.csv`). With 50 sentences the margin is about 14 points.
- Spelling is not standardised. The digit `8` stands for the letter *h* (1,264 sentences) and is
  normalised; `4`, used by some contributors for *gh* (175 sentences), is left as is.

## Relation to earlier work

This is not the first work on Darija translation, and we do not claim a new state of the art.

- **DODa** (Outchakoucht and Es-Samaali, [2021](https://arxiv.org/abs/2103.09687),
  [2024](https://arxiv.org/abs/2405.13016)) is the corpus that makes this project possible.
- **Rosca, Issam and Spanakis**,
  [*Low-Resource Machine Translation for Moroccan Arabic*](https://aclanthology.org/2025.lowresnlp-1.5.pdf)
  (LowResNLP 2025), fine-tune NLLB-200 600M, OPUS-MT and a DarijaBERT-based model on DODa, with
  back-translation and paraphrasing. They report BLEU 8.66 before and 26.50 after fine-tuning NLLB
  for Darija to English, and find that the gains do not transfer well to other domains. They name
  human evaluation by native speakers as future work.
- Community models also exist, for example
  [LatinDarija_English](https://huggingface.co/lachkarsalim/LatinDarija_English-v1) and AtlasIA's
  [Terjman](https://huggingface.co/atlasia/Terjman-Large-v1.2) family. We did not evaluate them.

**Their numbers and ours are not comparable**: the data split, cleaning, normalisation and scoring
settings differ.

What this project adds, at the scale of a student project:

1. A comparison between a fine-tuned translation model and a prompted language model on
   Latin-script Darija.
2. A hand review of the reference translations.
3. A documented, reproducible cleaning and split (`scripts/prepare_data.py`).

## Reproduce

```bash
pip install -r requirements.txt

# 1. get the data (see DATA_AND_LICENSES.md)
GIT_LFS_SKIP_SMUDGE=1 git clone https://github.com/darija-open-dataset/dataset
git -C dataset checkout feb88ff

# 2. clean and split: 47,738 pairs -> 38,190 / 4,773 / 4,775
python scripts/prepare_data.py dataset/sentences/sentences.csv data

# 3. understand the metrics on small examples
python scripts/demo_metriques.py
```

`notebooks/Etape5_Suite_GPU.ipynb` runs system B on the test set and systems C and D on 500
sentences (Google Colab, T4 GPU).

### Fine-tuning settings of system B

| Setting | Value |
|---|---|
| Base model | `facebook/nllb-200-distilled-600M`, `ary_Arab` to `eng_Latn` |
| Epochs | 3 (7,161 updates) |
| Batch size | 16 |
| Learning rate | 5e-5 |
| Optimiser | Adafactor, mixed precision (fp16) |
| Maximum length | 64 tokens |
| Seed | 42 |

Training was interrupted during the third epoch and resumed from an earlier checkpoint.
Validation loss: 1.62, 1.49, then 1.48 and 1.46 after resuming.

## Limitations

- A single small language model: nothing here says how larger commercial models would do.
- System B is tested on the same corpus it was trained on; out-of-domain text was not tested.
- In our review, about one reference in four was wrong and another one in five only acceptable,
  which affects both training and scores.
- One training run, one random seed.

## Intended use

Research and teaching only. Translations can be fluent and wrong. Do not use them for medical,
legal or other decisions that matter. Model weights are not distributed here.

## Licences

Code: MIT (`LICENSE`). Data and models keep their own licences, several of them non-commercial:
see [DATA_AND_LICENSES.md](DATA_AND_LICENSES.md).

## References

- NLLB Team, [No Language Left Behind](https://arxiv.org/abs/2207.04672), 2022.
- Qwen Team, [Qwen2.5 Technical Report](https://arxiv.org/abs/2412.15115), 2024.
- Papineni et al., BLEU, ACL 2002. Popović, chrF, WMT 2015. Post, sacreBLEU, WMT 2018.
