import pytest

from minisearch.indexer import build
from minisearch.search import Index

ML_TEXT = (
    "Machine learning is a field of study in artificial intelligence concerned with the development of statistical "
    "algorithms that can learn from data and generalise to unseen data, and thus perform tasks without explicit "
    "instructions. Advances in deep learning have allowed neural networks to surpass many previous approaches in "
    "performance. Machine learning approaches have been applied to many fields including natural language "
    "processing, computer vision, speech recognition, email filtering, agriculture, and medicine. The application "
    "of machine learning to business problems is known as predictive analytics. Statistical and mathematical "
    "optimisation methods comprise the foundations of machine learning. Data mining is a related field of study, "
    "focusing on exploratory data analysis via unsupervised learning."
)

PAGES = [
    {
        "title": "Binary search tree",
        "url": "https://en.wikipedia.org/wiki/Binary_search_tree",
        "text": "A binary search tree is a rooted binary tree data structure in which the key of each internal node is "
        "greater than all the keys in the left subtree and less than the keys in the right subtree. Searching a "
        "binary search tree for a key takes time proportional to the height of the tree.",
        "links": ["Tree (data structure)", "Binary search algorithm", "Binary search"],
    },
    {
        "title": "Binary search algorithm",
        "url": "https://en.wikipedia.org/wiki/Binary_search",
        "requested": "https://en.wikipedia.org/wiki/Binary_search_algorithm",
        "text": "Binary search is a search algorithm that finds the position of a target value within a sorted array. "
        "Binary search compares the target value to the middle element of the array and halves the search interval.",
        "links": ["Binary search tree", "Sorting algorithm"],
    },
    {
        "title": "Tree (data structure)",
        "url": "https://en.wikipedia.org/wiki/Tree_(data_structure)",
        "text": "In computer science, a tree is a widely used abstract data type that represents a hierarchical tree "
        "structure with a set of connected nodes. Each node in the tree can be connected to many children.",
        "links": ["Binary search tree", "Graph theory"],
    },
    {
        "title": "Graph theory",
        "url": "https://en.wikipedia.org/wiki/Graph_theory",
        "text": "Graph theory is the study of graphs, which are mathematical structures used to model pairwise "
        "relations between objects. A graph is made up of vertices which are connected by edges.",
        "links": ["Tree (data structure)"],
    },
    {
        "title": "Python (programming language)",
        "url": "https://en.wikipedia.org/wiki/Python_(programming_language)",
        "text": "Python is a high-level, general-purpose programming language. Its design philosophy emphasizes code "
        "readability. Python is dynamically typed and garbage-collected, unlike C++ which is compiled.",
        "links": ["Java (programming language)", "C++"],
    },
    {
        "title": "Java (programming language)",
        "url": "https://en.wikipedia.org/wiki/Java_(programming_language)",
        "text": "Java is a high-level, class-based, object-oriented programming language. Java applications are "
        "compiled to bytecode that can run on any Java virtual machine regardless of the computer architecture.",
        "links": ["Python (programming language)"],
    },
    {
        "title": "Machine learning",
        "url": "https://en.wikipedia.org/wiki/Machine_learning",
        "text": ML_TEXT,
        "links": ["Graph theory", "Python (programming language)"],
    },
    {
        "title": "Machine learning (mirror)",
        "url": "https://en.wikipedia.org/wiki/Machine_learning_mirror",
        "text": ML_TEXT,
        "links": [],
    },
    {
        "title": "Theory of computation",
        "url": "https://en.wikipedia.org/wiki/Theory_of_computation",
        "text": "In theoretical computer science, the theory of computation is the branch that deals with what "
        "problems can be solved on a model of computation using an algorithm, how efficiently they can be solved.",
        "links": ["Graph theory", "Machine learning (mirror)"],
    },
    {
        "title": "Computability",
        "url": "https://en.wikipedia.org/wiki/Computability",
        "text": "Computability is the ability to solve a problem in an effective manner. It is a key topic of "
        "computability theory within mathematical logic and of the computation part of computer science.",
        "links": ["Theory of computation"],
    },
]


@pytest.fixture(scope="session")
def index_path(tmp_path_factory):
    path = tmp_path_factory.mktemp("index") / "index.sqlite"
    build(PAGES, path, source="tests", log=lambda *_: None)
    return path


@pytest.fixture(scope="session")
def index(index_path):
    return Index(index_path)


def titles(results):
    return [h.title for h in results.hits]
