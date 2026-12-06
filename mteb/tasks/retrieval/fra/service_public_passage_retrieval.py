from mteb.abstasks.retrieval import AbsTaskRetrieval
from mteb.abstasks.task_metadata import TaskMetadata


class ServicePublicPassageRetrieval(AbsTaskRetrieval):
    metadata = TaskMetadata(
        name="ServicePublicPassageRetrieval",
        description=(
            "Given a question from a section of a service-public.fr practical sheet (e.g. 'Quel est le montant "
            "du crédit d'impôt pour versement de cotisations syndicales ?'), retrieve the passages that answer "
            "it among about 36k passages from all 3,565 sheets of the French administration's information site. "
            "The other passages of the same sheet are hard negatives."
        ),
        reference="https://huggingface.co/datasets/AgentPublic/service-public",
        dataset={
            "path": "lyon-nlp/ServicePublicPassageRetrieval",
            "revision": "4c379c8c3f31a9563ba16e626fb5df20acbd752c",
        },
        type="Retrieval",
        category="t2t",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="ndcg_at_10",
        date=("2025-05-01", "2026-11-27"),
        domains=["Government", "Web", "Written"],
        task_subtypes=["Question answering"],
        license="https://www.etalab.gouv.fr/licence-ouverte-open-licence/",
        annotations_creators="derived",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@misc{agentpublic_servicepublic_2025,
  author = {{AgentPublic}},
  title = {Service-Public.fr practical sheets dataset (Administrative Procedures)},
  url = {https://huggingface.co/datasets/AgentPublic/service-public},
  year = {2025},
}
""",
    )
