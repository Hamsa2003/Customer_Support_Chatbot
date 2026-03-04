import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("data/faq_dataset.csv")

# Load embeddings
embeddings = pickle.load(open("model/embeddings.pkl", "rb"))

# Load transformer model
model = SentenceTransformer("all-MiniLM-L6-v2")


def get_response(user_input):

    user_input = user_input.lower()

    user_embedding = model.encode([user_input])

    similarity = cosine_similarity(user_embedding, embeddings)

    best_score = similarity.max()
    index = similarity.argmax()

    # If similarity too low
    if best_score < 0.5:
        return None, best_score

    return df.iloc[index]["answer"], best_score