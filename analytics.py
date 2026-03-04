import streamlit as st
from collections import Counter

st.title("📊 Chatbot Analytics Dashboard")

# read user queries
with open("queries_log.txt") as f:
    queries = f.readlines()

queries = [q.strip() for q in queries]

counts = Counter(queries)

st.subheader("Most Asked Questions")

for q, c in counts.most_common(5):
    st.write(f"{q}  —  {c} times")

# create chart data
questions = []
values = []

for q, c in counts.most_common(5):
    questions.append(q)
    values.append(c)

st.subheader("Top Questions Chart")

st.bar_chart(values)