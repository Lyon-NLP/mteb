from mteb.abstasks.classification import AbsTaskClassification
from mteb.abstasks.task_metadata import TaskMetadata


class MediQAlSubjectClassification(AbsTaskClassification):
    metadata = TaskMetadata(
        name="MediQAlSubjectClassification",
        description="Classify French medical-exam questions (MediQAl, MCQU) into their medical subject (28 subjects).",
        reference="https://huggingface.co/datasets/ANR-MALADES/MediQAl",
        dataset={
            "path": "lyon-nlp/MediQAlSubjectClassification",
            "revision": "ed812cb46b0e404e0f2f9b864ba8d34f9e9066c8",
        },
        type="Classification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="accuracy",
        date=("2000-01-01", "2025-07-28"),
        domains=["Medical", "Academic", "Written"],
        task_subtypes=["Topic classification"],
        license="cc-by-4.0",
        annotations_creators="expert-annotated",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@article{bazoge_mediqal_2026,
  author = {Bazoge, Adrien},
  journal = {Scientific Data},
  publisher = {Nature Publishing Group UK London},
  title = {MediQAl: A French Medical Question Answering Dataset for Knowledge and Reasoning Evaluation},
  year = {2026},
}
""",
    )
