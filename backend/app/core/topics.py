from __future__ import annotations

TOPIC_CATALOG: dict[str, dict[str, str]] = {
    "cs.AI": {
        "name": "Artificial Intelligence",
        "group": "Computer Science",
        "description": "Search, planning, knowledge representation, reasoning, and autonomous agents.",
    },
    "cs.CL": {
        "name": "Computation & Language (NLP)",
        "group": "Computer Science",
        "description": "Natural language processing, transformers, machine translation, and LLMs.",
    },
    "cs.CR": {
        "name": "Cryptography & Security",
        "group": "Computer Science",
        "description": "Encryption, adversarial defense, privacy-preserving protocols, and cybersecurity.",
    },
    "cs.CV": {
        "name": "Computer Vision & Pattern Recognition",
        "group": "Computer Science",
        "description": "Image classification, object detection, segmentation, and visual representation.",
    },
    "cs.HC": {
        "name": "Human-Computer Interaction",
        "group": "Computer Science",
        "description": "Usability, interface design, collaborative systems, and human-AI interaction.",
    },
    "cs.IR": {
        "name": "Information Retrieval",
        "group": "Computer Science",
        "description": "Search engines, ranking algorithms, recommender systems, and document indexing.",
    },
    "cs.LG": {
        "name": "Machine Learning",
        "group": "Computer Science",
        "description": "Supervised/unsupervised learning, optimization, generalization, and neural networks.",
    },
    "cs.NE": {
        "name": "Neural & Evolutionary Computing",
        "group": "Computer Science",
        "description": "Genetic algorithms, neuroevolution, swarm optimization, and spiking networks.",
    },
    "cs.RO": {
        "name": "Robotics",
        "group": "Computer Science",
        "description": "SLAM, motion planning, robotic manipulation, autonomous navigation, and control.",
    },
    "cs.SE": {
        "name": "Software Engineering",
        "group": "Computer Science",
        "description": "Software architecture, automated testing, static analysis, and code generation.",
    },
    "stat.ME": {
        "name": "Methodology (Statistics)",
        "group": "Statistics",
        "description": "Statistical inference, Bayesian methods, causal estimation, and hypothesis testing.",
    },
    "stat.ML": {
        "name": "Machine Learning (Statistics)",
        "group": "Statistics",
        "description": "Statistical learning theory, probabilistic graphical models, and kernel methods.",
    },
}

SAMPLE_PRESETS: list[dict[str, str]] = [
    {
        "id": "cv_lecture",
        "label": "Computer Vision (cs.CV)",
        "title": "Residual Convolutional Networks for Real-Time Object Detection and Semantic Segmentation",
        "abstract": "We study deep convolutional feature pyramids for multi-scale object detection and pixel-level semantic segmentation in urban driving scenes. By combining dilated convolutions with lightweight anchor-free bounding box regression, our vision backbone improves mean average precision while maintaining real-time inference on edge cameras.",
    },
    {
        "id": "nlp_lecture",
        "label": "NLP & LLMs (cs.CL)",
        "title": "Retrieval-Augmented Transformer Models for Multilingual Question Answering",
        "abstract": "Large language models often hallucinate factual knowledge when answering domain-specific questions. This lecture examines dense passage retrieval combined with cross-attention transformer decoders to ground token generation in verified corpora, evaluating BLEU, ROUGE, and exact-match accuracy across multilingual benchmarks.",
    },
    {
        "id": "robotics_lecture",
        "label": "Robotics & SLAM (cs.RO)",
        "title": "Visual-Inertial SLAM and Trajectory Optimization for Autonomous Quadrotor Navigation",
        "abstract": "Autonomous mobile robots operating in GPS-denied indoor corridors require accurate pose estimation and collision-free trajectory planning. We formulate a tightly coupled visual-inertial odometry estimator paired with model predictive control for agile quadrotor manipulation and obstacle avoidance.",
    },
    {
        "id": "ir_lecture",
        "label": "Search & RecSys (cs.IR)",
        "title": "Neural Collaborative Filtering and Learning-to-Rank for E-Commerce Search",
        "abstract": "Modern search engines and recommender systems must balance lexical BM25 relevance with personalized user click-through behavior. We introduce a two-stage retrieval and cross-encoder reranking architecture evaluated on NDCG@10 and Mean Reciprocal Rank over millions of query-document pairs.",
    },
    {
        "id": "security_lecture",
        "label": "Security & Crypto (cs.CR)",
        "title": "Differential Privacy and Homomorphic Encryption in Federated Learning Systems",
        "abstract": "Training distributed models across sensitive institutional databases exposes gradients to membership inference and reconstruction attacks. This module analyzes formal differential privacy budgets, secure multi-party computation, and lattice-based homomorphic encryption for resilient cryptographic defense.",
    },
]


def describe_topic(code: str) -> dict[str, str]:
    meta = TOPIC_CATALOG.get(code)
    if meta:
        return {"code": code, **meta}
    return {
        "code": code,
        "name": code,
        "group": "Academic",
        "description": "Academic subject classification category.",
    }
