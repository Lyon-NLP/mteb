from mteb.abstasks.classification import AbsTaskClassification
from mteb.abstasks.task_metadata import TaskMetadata


class CassChamberClassification(AbsTaskClassification):
    metadata = TaskMetadata(
        name="CassChamberClassification",
        description=(
            "Predict which chamber of the French Cour de cassation (three civil chambers, commercial, social, "
            "criminal) issued a decision from its headnote (sommaire). Trained on 2000–2019 decisions, tested on "
            "2020–2025 decisions."
        ),
        reference="https://huggingface.co/datasets/artefactory/Argimi-Legal-French-Jurisprudence",
        dataset={
            "path": "lyon-nlp/CassChamberClassification",
            "revision": "653ec9df0ada9b5431107c4a6f2892699c089291",
        },
        type="Classification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="accuracy",
        date=("2000-01-01", "2025-06-30"),
        domains=["Legal", "Written"],
        task_subtypes=["Topic classification"],
        license="cc-by-sa-4.0",
        annotations_creators="derived",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@misc{artefact_argimi_2025,
  author = {{Artefact}},
  title = {The {ArGiMi} French Jurisprudence Dataset},
  url = {https://huggingface.co/datasets/artefactory/Argimi-Legal-French-Jurisprudence},
  year = {2025},
}
""",
    )
