import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load FAQ data
faq = pd.read_csv("data/faq.csv")

# Convert FAQ questions into vectors
vectorizer = TfidfVectorizer(stop_words='english')
question_vectors = vectorizer.fit_transform(faq["question"])

# Page title
st.title("🤖 FAQ Chatbot")
st.title("🎓 College FAQ Assistant")
st.write("Ask any question related to admissions, academics, hostel facilities, scholarships, and campus services.")

# User input
user_question = st.text_input("Ask a question:")

if user_question:
    # Convert user's question into a vector
    user_vector = vectorizer.transform([user_question])

    # Compare with FAQ questions
    similarity = cosine_similarity(
        user_vector,
        question_vectors
    )

    # Find best match
    best_match_index = similarity.argmax()

    # Similarity score
    score = similarity.max()

    # Debug information
    st.write("Score:", float(score))
    st.write("Best Match:", faq.iloc[best_match_index]["question"])

    # Fallback logic
    if score < 0.75:
        st.error("Sorry, I couldn't find an answer to that question.")
    else:
        answer = faq.iloc[best_match_index]["answer"]
        st.success(answer)