from mteb.abstasks.retrieval import AbsTaskRetrieval
from mteb.abstasks.task_metadata import TaskMetadata


class CassRapprochementsRetrieval(AbsTaskRetrieval):
    metadata = TaskMetadata(
        name="CassRapprochementsRetrieval",
        description=(
            "Given the headnote (sommaire) of a French Cour de cassation decision, retrieve the headnotes of "
            "the decisions that the court's documentation service linked to it as related case law "
            "(rapprochements de jurisprudence)."
        ),
        reference="https://huggingface.co/datasets/Cour-de-cassation/ccass_rapprochements_sommaires_with_sources",
        dataset={
            "path": "lyon-nlp/CassRapprochementsRetrieval",
            "revision": "7325a434adb8b3f190a3e8d1a87af1014162276f",
        },
        type="Retrieval",
        category="t2t",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="ndcg_at_10",
        date=("1960-01-01", "2025-09-29"),
        domains=["Legal", "Written"],
        task_subtypes=["Article retrieval"],
        license="apache-2.0",
        annotations_creators="expert-annotated",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@misc{courdecassation_rapprochements_2024,
  author = {{Cour de cassation}},
  title = {Training dataset for semantic textual similarity of French Court of cassation summaries},
  url = {https://huggingface.co/datasets/Cour-de-cassation/ccass_rapprochements_sommaires_with_sources},
  year = {2024},
}
""",
    )

    ignore_identical_ids = True
