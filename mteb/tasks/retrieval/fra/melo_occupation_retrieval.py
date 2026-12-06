from mteb.abstasks.retrieval import AbsTaskRetrieval
from mteb.abstasks.task_metadata import TaskMetadata


class MELOOccupationRetrieval(AbsTaskRetrieval):
    metadata = TaskMetadata(
        name="MELOOccupationRetrieval",
        description=(
            "Link a French job title (as used in France) to its ESCO occupation. Each document is one ESCO "
            "occupation with all its French labels; job titles that are verbatim one of the gold occupation's "
            "labels are removed (MELO benchmark, France / French configuration)."
        ),
        reference="https://huggingface.co/datasets/Avature/MELO-Benchmark",
        dataset={
            "path": "lyon-nlp/mteb-fr-retrieval-melo-occupation-s2s",
            "revision": "15145f642d7fbd1fca349eb3798a1f915159a642",
        },
        type="Retrieval",
        category="t2t",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="ndcg_at_10",
        date=("2024-01-01", "2026-01-04"),
        domains=["Government", "Written"],
        task_subtypes=[],
        license="mit",
        annotations_creators="human-annotated",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@inproceedings{retyk_melo_2024,
  author = {Federico Retyk and Luis Gasco and Casimiro Pio Carrino and Daniel Deniz and Rabih Zbib},
  booktitle = {Proceedings of the 4th Workshop on Recommender Systems for Human Resources (RecSys in {HR} 2024), in conjunction with the 18th {ACM} Conference on Recommender Systems},
  title = {{MELO}: An Evaluation Benchmark for Multilingual Entity Linking of Occupations},
  url = {https://recsyshr.aau.dk/wp-content/uploads/2024/10/RecSysHR2024-paper_2.pdf},
  year = {2024},
}
""",
    )
