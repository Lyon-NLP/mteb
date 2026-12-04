from mteb.abstasks.classification import AbsTaskClassification
from mteb.abstasks.task_metadata import TaskMetadata


class ToxiFrenchClassification(AbsTaskClassification):
    metadata = TaskMetadata(
        name="ToxiFrenchClassification",
        description="Classify native French online comments (2011–2025) as toxic or non-toxic (ToxiFrench benchmark split).",
        reference="https://arxiv.org/abs/2508.11281",
        dataset={
            "path": "lyon-nlp/ToxiFrenchClassification",
            "revision": "49c52da2622cc3842c91ed4d23a6b5bddd4736f0",
        },
        type="Classification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="accuracy",
        date=("2011-01-01", "2025-06-06"),
        domains=["Social", "Web", "Written"],
        task_subtypes=["Sentiment/Hate speech"],
        license="mit",
        annotations_creators="LM-generated and reviewed",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@article{delaval_toxifrench_2025,
  title = {ToxiFrench: Benchmarking and Enhancing Language Models via CoT Fine-Tuning for French Toxicity Detection},
  author = {Delaval, Axel},
  journal = {arXiv preprint arXiv:2508.11281},
  year = {2025},
}
""",
    )
