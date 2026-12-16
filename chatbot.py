"""Retrieval-based FAQ assistant. This is not a generative or diagnostic system."""
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from content import FAQ_KNOWLEDGE

class HealthAssistant:
    def __init__(self):
        self.questions = [item["question"] for item in FAQ_KNOWLEDGE]
        self.vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
        self.matrix = self.vectorizer.fit_transform(self.questions)

    def answer(self, user_question):
        query = (user_question or "").strip()
        if not query:
            return ("Please enter a general health-awareness question.", 0.0, None)
        query_vector = self.vectorizer.transform([query])
        scores = cosine_similarity(query_vector, self.matrix).flatten()
        best_index = int(scores.argmax())
        confidence = float(scores[best_index])
        if confidence < 0.08:
            return (
                "I could not find a close match in my educational library. "
                "Try asking about hand hygiene, sleep, physical activity, vaccination, "
                "food safety, hydration, oral health or balanced eating. "
                "For personal health concerns, speak with a qualified healthcare professional.",
                confidence, None
            )
        item = FAQ_KNOWLEDGE[best_index]
        answer = (
            f"**{item['topic']}**\\n\\n{item['answer']}\\n\\n"
            "**Why it matters:** Reliable everyday health information can help people "
            "make informed choices and recognise when professional guidance is needed.\\n\\n"
            "🩺 *Educational information only — not a diagnosis, treatment recommendation or prescription.*"
        )
        return answer, confidence, item["topic"]
