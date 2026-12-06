from mteb.abstasks.classification import AbsTaskClassification
from mteb.abstasks.task_metadata import TaskMetadata


class EmoTextToKidsEmotionClassification(AbsTaskClassification):
    metadata = TaskMetadata(
        name="EmoTextToKidsEmotionClassification",
        description=(
            "Classify the emotion expressed in a sentence from French texts written for children "
            "(EmoTextToKids, expert-annotated) into 9 categories."
        ),
        reference="https://huggingface.co/datasets/TextToKids/EmoTextToKids-sentences",
        dataset={
            "path": "lyon-nlp/EmoTextToKidsEmotionClassification",
            "revision": "26e7c0c5beefd1921a11e5b81e2238121c75b672",
        },
        type="Classification",
        category="t2c",
        modalities=["text"],
        eval_splits=["test"],
        eval_langs=["fra-Latn"],
        main_score="accuracy",
        date=("2020-01-01", "2024-05-23"),
        domains=["News", "Fiction", "Written"],
        task_subtypes=["Emotion classification"],
        license="cc-by-sa-4.0",
        annotations_creators="expert-annotated",
        dialect=[],
        sample_creation="found",
        bibtex_citation=r"""
@inproceedings{etienne_emotion_2024,
  address = {Bangkok, Thailand},
  author = {{\'E}tienne, Aline and Battistelli, Delphine and Lecorv{\'e}, Gw{\'e}nol{\'e}},
  booktitle = {Proceedings of the 14th Workshop on Computational Approaches to Subjectivity, Sentiment, \& Social Media Analysis},
  doi = {10.18653/v1/2024.wassa-1.14},
  pages = {168--185},
  publisher = {Association for Computational Linguistics},
  title = {Emotion Identification for {F}rench in Written Texts: Considering Modes of Emotion Expression as a Step Towards Text Complexity Analysis},
  url = {https://aclanthology.org/2024.wassa-1.14/},
  year = {2024},
}
""",
    )
