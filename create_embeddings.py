import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer

df = pd.read_csv("data/faq_dataset.csv")

questions = df["question"].tolist()

model = SentenceTransformer("all-MiniLM-L6-v2")

embeddings = model.encode(questions)

pickle.dump(embeddings, open("model/embeddings.pkl", "wb"))

print("Embeddings created successfully")