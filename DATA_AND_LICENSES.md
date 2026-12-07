# Data and licences

The MIT licence in this repository covers **our code only**.

| Component | Licence | What it means here |
|---|---|---|
| [Darija Open Dataset (DODa)](https://github.com/darija-open-dataset/dataset), © 2024 Aissam Outchakoucht and Hamza Es-Samaali | [CC BY-NC 4.0](https://creativecommons.org/licenses/by-nc/4.0/) | Credit the authors, no commercial use. The corpus is not copied here; we used commit `feb88ff`. |
| `audit/doda_50_pairs_reviewed.csv` | CC BY-NC 4.0 | 50 DODa pairs. Changes: we added a row number and a judgement column. |
| Sentences quoted in the notebook and documentation | CC BY-NC 4.0 | Short DODa excerpts. |
| [NLLB-200 distilled 600M](https://huggingface.co/facebook/nllb-200-distilled-600M), Meta | CC BY-NC 4.0 | Described by its authors as a research model, not released for production deployment. |
| Our fine-tuned model (system B) | Not distributed | Derived from NLLB and trained on DODa, so non-commercial use only. |
| [Qwen2.5-7B-Instruct](https://huggingface.co/Qwen/Qwen2.5-7B-Instruct), Alibaba | Apache 2.0 | Used only through prompting, not modified. |

For commercial use of DODa, its authors ask to be contacted.

## Citation of the dataset

```bibtex
@misc{outchakoucht2021moroccan,
  title  = {Moroccan Dialect -Darija- Open Dataset},
  author = {Aissam Outchakoucht and Hamza Es-Samaali},
  year   = {2021},
  eprint = {2103.09687}, archivePrefix = {arXiv}
}
@misc{outchakoucht2024evolution,
  title  = {The Evolution of Darija Open Dataset: Introducing Version 2},
  author = {Aissam Outchakoucht and Hamza Es-Samaali},
  year   = {2024},
  eprint = {2405.13016}, archivePrefix = {arXiv}
}
```
