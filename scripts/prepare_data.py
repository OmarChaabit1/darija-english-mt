"""Clean the DODa sentence file and build the train / validation / test split.

Usage: python scripts/prepare_data.py path/to/dataset/sentences/sentences.csv out_dir
"""
import os
import re
import sys

import pandas as pd


def replace_8(word):
    # "8" is a letter only inside words that contain letters; keep numbers as they are
    if re.search(r"[a-z]", word):
        return word.replace("8", "h")
    return word


def normalise_darija(sentence):
    return " ".join(replace_8(word) for word in sentence.lower().split())


def normalise_english(sentence):
    return " ".join(sentence.split())


def clean(df):
    df = df[["darija", "eng"]].dropna().copy()
    df["darija"] = df["darija"].map(normalise_darija)
    df["eng"] = df["eng"].map(normalise_english)
    df = df[df["darija"].str.lower() != df["eng"].str.lower()]
    df = df.drop_duplicates(subset="darija")
    words_darija = df["darija"].str.split().str.len()
    words_english = df["eng"].str.split().str.len()
    too_short = (words_darija >= 5) & (words_english / words_darija < 0.5)
    return df[~too_short]


def split(df, seed=42):
    df = df.sample(frac=1, random_state=seed).reset_index(drop=True)
    n_train = int(0.8 * len(df))
    n_val = int(0.1 * len(df))
    return {
        "train": df[:n_train],
        "val": df[n_train:n_train + n_val],
        "test": df[n_train + n_val:],
    }


if __name__ == "__main__":
    source, out_dir = sys.argv[1], sys.argv[2]
    raw = pd.read_csv(source)
    cleaned = clean(raw)
    print(f"{len(raw)} pairs read, {len(cleaned)} kept")
    os.makedirs(out_dir, exist_ok=True)
    for name, part in split(cleaned).items():
        part.to_csv(os.path.join(out_dir, f"{name}.csv"), index=False)
        print(f"{name}: {len(part)}")
