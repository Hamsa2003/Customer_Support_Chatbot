import pandas as pd
import pickle
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data/faq_dataset.csv")

embeddings = pickle.load(open("model/embeddings.pkl","rb"))

model = SentenceTransformer("all-MiniLM-L6-v2")

correct = 0
total = len(df)

for question in df["question"]:

    user_embedding = model.encode([question])

    similarity = cosine_similarity(user_embedding, embeddings)

    index = similarity.argmax()

    predicted_answer = df.iloc[index]["answer"]

    actual_answer = df[df["question"] == question]["answer"].values[0]

    if predicted_answer == actual_answer:
        correct += 1

accuracy = correct / total

print("Model Accuracy:", accuracy)