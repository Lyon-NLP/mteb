from mteb.abstasks.multilabel_classification import (
    AbsTaskMultilabelClassification,
)
from mteb.abstasks.task_metadata import TaskMetadata


class MORFITTMultilabelClassification(AbsTaskMultilabelClassification):
    metadata = TaskMetadata(
        name="MORFITTMultilabelClassification",
        description="Assign one or more of 12 medical specialties to French biomedical abstracts (MORFITT, DrBenchmark).",
        reference="https://huggingface.co/datasets/DrBenchmark/MORFITT",
        dataset={
            "path": "lyon-nlp/MORFITTMultilabelClassification",
            "revision": "3d36eae0a1d96165cc660cc6e7820500efa1cf77",
        },
        type="MultilabelClassification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="f1",
        date=("2000-01-01", "2023-04-27"),
        domains=["Medical", "Academic", "Written"],
        task_subtypes=["Topic classification"],
        license="cc-by-4.0",
        annotations_creators="expert-annotated",
        dialect=[],
        sample_creation="machine-translated and verified",
        bibtex_citation=r"""
@inproceedings{labrak_morfitt_2023,
  author = {Labrak, Yanis and Rouvier, Micka{\"e}l and Dufour, Richard},
  booktitle = {Actes de CORIA-TALN 2023},
  pages = {66--70},
  title = {MORFITT : Un corpus multi-labels d'articles scientifiques fran{\c{c}}ais dans le domaine biom{\'e}dical},
  url = {https://hal.science/hal-04131591},
  year = {2023},
}
""",
    )
