from mteb.abstasks.classification import AbsTaskClassification
from mteb.abstasks.task_metadata import TaskMetadata


class EuroTenderCPVClassification(AbsTaskClassification):
    metadata = TaskMetadata(
        name="EuroTenderCPVClassification",
        description=(
            "Classify French-language EU public procurement notices (TED, France/Belgium/Switzerland/Luxembourg) "
            "into their CPV division. Temporal split: trained on 2024–2025 notices, tested on 2026 notices."
        ),
        reference="https://huggingface.co/datasets/sinceaihq/eurotender-cpv",
        dataset={
            "path": "lyon-nlp/EuroTenderCPVClassification",
            "revision": "2c04bee2b2ba2a3b4d2dc8552cfcff0dd0fedef7",
        },
        type="Classification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="accuracy",
        date=("2024-01-01", "2026-09-30"),
        domains=["Government", "Financial", "Written"],
        task_subtypes=["Topic classification"],
        license="cc-by-4.0",
        annotations_creators="derived",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@misc{sinceai_eurotender_2026,
  author = {{Since AI}},
  title = {EuroTender CPV: multilingual EU procurement notices with CPV labels},
  url = {https://huggingface.co/datasets/sinceaihq/eurotender-cpv},
  year = {2026},
}
""",
    )
