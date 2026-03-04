import streamlit as st
import pandas as pd
import subprocess
from chatbot import get_response
from collections import Counter
import matplotlib.pyplot as plt

st.set_page_config(page_title="AI Chatbot", page_icon="🤖")

# Sidebar Navigation
page = st.sidebar.selectbox(
    "Select Page",
    ["Chatbot", "Analytics Dashboard"]
)

# ======================
# CHATBOT PAGE
# ======================

if page == "Chatbot":

    st.title("🤖 AI Customer Support Chatbot")

    if "messages" not in st.session_state:
        st.session_state.messages = []

    for message in st.session_state.messages:
        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input("Ask your question")

    if prompt:

        with st.chat_message("user"):
            st.markdown(prompt)

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        # log query
        with open("queries_log.txt", "a") as f:
            f.write(prompt + "\n")

        response, score = get_response(prompt)

        if response is None:

            with st.chat_message("assistant"):
                st.markdown("I don't know the answer yet. Please teach me.")

            new_answer = st.text_input("Enter the correct answer:")

            if st.button("Teach Chatbot"):

                df = pd.read_csv("data/faq_dataset.csv")

                new_row = pd.DataFrame({
                    "question": [prompt],
                    "answer": [new_answer]
                })

                df = pd.concat([df, new_row], ignore_index=True)

                df.to_csv("data/faq_dataset.csv", index=False)

                subprocess.run(["python", "create_embeddings.py"])

                st.success("Thanks! I learned something new.")

        else:

            with st.chat_message("assistant"):
                st.markdown(response)
                st.caption(f"Similarity Score: {score:.2f}")

            st.session_state.messages.append({
                "role": "assistant",
                "content": response
            })


# ======================
# ANALYTICS DASHBOARD
# ======================

if page == "Analytics Dashboard":

    st.title("📊 Chatbot Analytics Dashboard")

    try:
        with open("queries_log.txt") as f:
            queries = [q.strip() for q in f.readlines()]
    except:
        queries = []

    if len(queries) == 0:

        st.warning("No queries logged yet.")

    else:

        st.metric("Total Questions Asked", len(queries))

        counts = Counter(queries)

        df = pd.DataFrame(counts.items(), columns=["Question", "Count"])

        st.subheader("🔥 Most Asked Questions")

        st.dataframe(df.sort_values("Count", ascending=False))

        st.subheader("📈 Question Frequency Chart")

        fig, ax = plt.subplots()

        ax.bar(df["Question"], df["Count"])

        plt.xticks(rotation=45)

        st.pyplot(fig)