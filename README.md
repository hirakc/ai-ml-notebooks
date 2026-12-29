# AI/ML notebooks

Small, runnable notebooks that go with the [AI/ML notes](https://hirak.dev/ai-ml-notes/) on hirak.dev. Each takes about 5 minutes: a working example, a slider to play with, and a few "now change this" prompts.

| Notebook | Goes with | Run it |
|---|---|---|
| [Overfitting](notebooks/overfitting.ipynb) | [Card](https://hirak.dev/ai-ml-notes/core-ideas/#overfitting) | [Open in Colab](https://colab.research.google.com/github/hirakc/ai-ml-notebooks/blob/main/notebooks/overfitting.ipynb) |
| [Measuring a model](notebooks/measuring-a-model.ipynb) | [Card](https://hirak.dev/ai-ml-notes/core-ideas/#measuring-a-model) | [Open in Colab](https://colab.research.google.com/github/hirakc/ai-ml-notebooks/blob/main/notebooks/measuring-a-model.ipynb) |

Running code in Colab needs a Google account. The data in every notebook is made up.

## Run them on your computer

```bash
pip install -r requirements.txt jupyterlab
jupyter lab notebooks
```

## Checks

Every notebook is run from top to bottom on each change and once a week, with the latest libraries, so a broken one is noticed early. To run the same check yourself:

```bash
python check.py
```
