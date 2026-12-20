# Chatbot_app.py
import string
import streamlit as st
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

st.set_page_config(
    page_title="CodeAlpha FAQ Assistant",
    page_icon="🤖",
    layout="wide",
)

# Custom CSS for clean modern chat UX
st.markdown(
    """
    <style>
    .hero-card {
        background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
        border: 1px solid #334155;
        border-radius: 14px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
    }
    .hero-card h1 {
        margin: 0;
        font-size: 1.85rem;
        color: #f8fafc;
    }
    .hero-card p {
        margin: 0.35rem 0 0 0;
        color: #94a3b8;
        font-size: 0.95rem;
    }
    .stButton > button {
        border-radius: 10px;
        text-align: left;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


@st.cache_resource
def get_nlp_tools():
    stop_words = set(stopwords.words('english'))
    lemmatizer = WordNetLemmatizer()
    return stop_words, lemmatizer


def preprocess_text(text):
    """Tokenize, lowercase, remove punctuation/stopwords, and lemmatize with NLTK."""
    stop_words, lemmatizer = get_nlp_tools()
    tokens = word_tokenize(text.lower())
    cleaned = [
        lemmatizer.lemmatize(tok)
        for tok in tokens
        if tok not in string.punctuation and tok not in stop_words
    ]
    return " ".join(cleaned) if cleaned else text.lower()


# FAQ Database
faqs = [
    {'question': 'What is CodeAlpha internship?',
     'answer': 'CodeAlpha internship is a program where students work on real-world Artificial Intelligence and software development projects with expert mentorship.'},
    {'question': 'How long is the internship and how many tasks are required?',
     'answer': 'The internship duration is typically 4 weeks. To be eligible for the certificate, you must complete a minimum of 2 or 3 tasks out of the 4 listed tasks.'},
    {'question': 'Do I get a certificate?',
     'answer': 'Yes, you receive a QR-verified Completion Certificate and a Unique ID Certificate upon completing at least 2 tasks (submitting only 1 task is considered incomplete).'},
    {'question': 'What AI projects or tasks can I choose?',
     'answer': 'You can choose from: (1) Language Translation Tool, (2) Chatbot for FAQs, (3) Music Generation with AI, and (4) Object Detection and Tracking.'},
    {'question': 'What are the internship perks and benefits?',
     'answer': 'Perks include an Internship Offer Letter, QR-Verified Completion Certificate, Unique ID Certificate, Letter of Recommendation (based on performance), Job Opportunities / Placement Support, and Resume Building Support.'},
    {'question': 'How should I name my GitHub repository?',
     'answer': 'Upload your complete source code to GitHub in a repository named `CodeAlpha_ProjectName`.'},
    {'question': 'How do I submit my completed tasks?',
     'answer': 'Share your internship status and a video explanation of your project on LinkedIn tagging @CodeAlpha with your GitHub repo link, then submit via the Submission Form shared in your WhatsApp group.'},
    {'question': 'Do I get a letter of recommendation (LOR)?',
     'answer': 'Yes, CodeAlpha provides a Letter of Recommendation (LOR) based on your internship performance.'},
    {'question': 'Does CodeAlpha provide job placement or resume support?',
     'answer': 'Yes, internship perks include Job Opportunities / Placement Support and Resume Building Support.'},
    {'question': 'Where can I find the CodeAlpha internship tasks and instructions?',
     'answer': 'You can view the CodeAlpha Artificial Intelligence Tasks & Instructions in the shared Google Drive folder: https://drive.google.com/drive/folders/19hcFwr3WShODOfR7hXJ1oQogs5LKDX8L'},
    {'question': 'How can I contact CodeAlpha support?',
     'answer': 'You can visit www.codealpha.tech, message WhatsApp at +91 9336576683, or email services@codealpha.tech / services.codealpha@gmail.com.'},
]

# Preprocess FAQs using NLTK and fit TF-IDF
vectorizer = TfidfVectorizer()
faq_questions = [preprocess_text(f['question']) for f in faqs]
faq_vectors = vectorizer.fit_transform(faq_questions)


def get_bot_reply(user_query):
    processed_prompt = preprocess_text(user_query)
    question_vec = vectorizer.transform([processed_prompt])
    similarities = cosine_similarity(question_vec, faq_vectors).flatten()
    best_match = int(np.argmax(similarities))
    score = float(similarities[best_match])

    if score > 0.15:
        return faqs[best_match]['answer'], score
    return "I don't have an exact answer for that. Please contact CodeAlpha support at services@codealpha.tech.", score


# Initialize session state
if 'messages' not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": "Hi! I'm the **CodeAlpha FAQ Assistant**. Ask me anything about the AI internship, tasks, submission, or certificates — or pick a quick question from the sidebar.",
        }
    ]

# Sidebar: Quick Questions & Controls
with st.sidebar:
    st.header("💡 Quick Questions")
    quick_prompts = [
        "What is CodeAlpha internship?",
        "How long is the internship?",
        "Do I get a certificate?",
        "How should I name my GitHub repo?",
        "Where can I find the tasks and instructions?",
        "How can I contact support?",
    ]
    selected_quick = None
    for q in quick_prompts:
        if st.button(q, use_container_width=True):
            selected_quick = q

    st.divider()
    st.caption(f"Knowledge Base: **{len(faqs)} FAQs** · NLP: **NLTK + TF-IDF**")
    st.link_button(
        "📂 Open Tasks & Instructions (Drive)",
        "https://drive.google.com/drive/folders/19hcFwr3WShODOfR7hXJ1oQogs5LKDX8L",
        use_container_width=True,
    )
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "assistant",
                "content": "Chat cleared. Ask a question or pick one from the sidebar!",
            }
        ]
        st.rerun()

# Header Banner
st.markdown(
    """
    <div class="hero-card">
        <h1>🤖 CodeAlpha FAQ Assistant</h1>
        <p>Powered by NLTK preprocessing &amp; TF-IDF cosine similarity</p>
    </div>
    """,
    unsafe_allow_html=True,
)

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])
        if "score" in message and message["score"] > 0.15:
            st.caption(f"Match confidence: {message['score']:.0%}")

# Handle input from either chat box or sidebar quick button
user_input = st.chat_input("Ask about CodeAlpha internship...")
if selected_quick:
    user_input = selected_quick

if user_input:
    st.session_state.messages.append({"role": "user", "content": user_input})
    with st.chat_message("user"):
        st.markdown(user_input)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response, score = get_bot_reply(user_input)
            st.markdown(response)
            if score > 0.15:
                st.caption(f"Match confidence: {score:.0%}")
            st.session_state.messages.append(
                {"role": "assistant", "content": response, "score": score}
            )
