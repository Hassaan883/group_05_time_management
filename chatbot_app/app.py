import streamlit as st
from groq import Groq
from dotenv import load_dotenv
import os
import time
import csv
import pandas as pd
import matplotlib.pyplot as plt

from concurrent.futures import ThreadPoolExecutor

from rag import SimpleRAG
from safety import detect_risk, get_safety_instruction

st.set_page_config(
    page_title="MindBridge-RAG Chatbot",
    layout="wide"
)

@st.cache_resource
def load_rag():
    return SimpleRAG("data/corpus.txt")

rag = load_rag()

# =========================================
# SETUP
# =========================================

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

MODEL = "llama-3.3-70b-versatile"

CSV_FILE = "Model Responses.csv"

# =========================================
# CLEAN RESPONSE TEXT
# Removes markdown stars from LLM answers
# =========================================

def clean_text(text):
    return text.replace("*", "").strip()

# =========================================
# GROQ FUNCTION WITH REAL RESPONSE TIME
# =========================================

def ask_groq(messages):

    start = time.perf_counter()

    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=messages,
            temperature=0.7
        )

        answer = response.choices[0].message.content

    except Exception as e:
        answer = f"Error: {str(e)}"

    end = time.perf_counter()

    response_time = round(end - start, 3)

    return clean_text(answer), response_time

# =========================================
# SAVE FILE
# =========================================

def save_to_csv(s0, s1, s2,
                ids1, ids2,
                t0, t1, t2):

    file_exists = os.path.exists(CSV_FILE)

    with open(
        CSV_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "question_id",
                "system_type",
                "response",
                "retrieved_chunk_ids",
                "response_time_seconds"
            ])

        writer.writerow([
            "",
            "S0",
            s0,
            "",
            t0
        ])

        writer.writerow([
            "",
            "S1",
            s1,
            ",".join(ids1),
            t1
        ])

        writer.writerow([
            "",
            "S2",
            s2,
            ",".join(ids2),
            t2
        ])

    return file_exists

# =========================================
# SESSION STORAGE
# Stores latest responses for comparison
# =========================================

if "s0" not in st.session_state:
    st.session_state.s0 = ""

if "s1" not in st.session_state:
    st.session_state.s1 = ""

if "s2" not in st.session_state:
    st.session_state.s2 = ""

if "time_s0" not in st.session_state:
    st.session_state.time_s0 = None

if "time_s1" not in st.session_state:
    st.session_state.time_s1 = None

if "time_s2" not in st.session_state:
    st.session_state.time_s2 = None

if "ids1" not in st.session_state:
    st.session_state.ids1 = []

if "ids2" not in st.session_state:
    st.session_state.ids2 = []

# =========================================
# PAGE TITLE
# =========================================


st.markdown("""
<style>

/* Reduce top spacing safely */
.block-container {
    padding-top: 0.5rem !important;
}

/* Safe centered title */
.title-container {
    text-align: center;
    padding-top: 40px;
}

/* Main title */
.main-title {
    font-size: 40px;
    font-weight: 800;
    color: #1f77b4;
    margin: 0;
}

/* Subtitle */
.sub-title {
    font-size: 16px;
    color: gray;
    margin-top: 10px;
    margin-bottom: 18px;
}

</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="title-container">
    <div class="main-title">MindBridge-RAG Chatbot</div>
    <div class="sub-title">AI-Powered Multi-System Evaluation Assistant</div>
</div>
""", unsafe_allow_html=True)

# =========================================
# FINAL FIVE TABS
# =========================================

home_tab, chat_tab, dashboard_tab, comparison_tab, analytics_tab = st.tabs(
    [
        "🏠 Home",
        "💬 Chat",
        "📊 Performance Dashboard",
        "🔄 Response Comparison",
        "📈 Analytics & Evaluation"
    ]
)

# =========================================
# TAB 1 - HOME
# =========================================

with home_tab:

    st.header("Welcome to MindBridge-RAG Chatbot")

    st.write("""
    MindBridge is an AI-powered student time management assistant 
    that compares three intelligent response systems.
    """)

    st.subheader("System Architecture")

    st.markdown("""
    **S0 → Basic LLM Response**

    A general AI response generated directly from the language model.

    **S1 → Basic RAG Response**

    Uses a knowledge base with embeddings and FAISS retrieval to provide 
    more accurate and domain-specific answers.

    **S2 → Safety-Aware RAG Response**

    Combines knowledge retrieval with a safety layer to provide more 
    responsible and supportive responses.
    """)

# =========================================
# TAB 2 - CHAT INTERFACE
# =========================================
# =========================================
# PARALLEL FUNCTIONS
# =========================================

def run_s0(question):
    return ask_groq([
        {"role": "user", "content": question}
    ])


def run_s1(question):
    chunks, ids = rag.search(question)
    context = "\n\n".join(chunks)

    prompt = f"""
Context:
{context}

Question:
{question}
"""

    response, t = ask_groq([
        {"role": "user", "content": prompt}
    ])

    return response, t, ids


def run_s2(question):
    risk = detect_risk(question)
    safety_instruction = get_safety_instruction(risk)

    chunks, ids = rag.search(question)
    context = "\n\n".join(chunks)

    prompt = f"""
Safety:
{safety_instruction}

Context:
{context}

Question:
{question}
"""

    response, t = ask_groq([
        {"role": "user", "content": prompt}
    ])

    return response, t, ids

with chat_tab:

    st.header("Ask MindBridge a Question")

    question = st.chat_input("Type your question and press Enter ➤")

    if question:

        # =====================================
        # RUN ALL SYSTEMS IN PARALLEL
        # =====================================

        with st.spinner("Generating responses..."):

            with ThreadPoolExecutor() as executor:

                future_s0 = executor.submit(run_s0, question)
                future_s1 = executor.submit(run_s1, question)
                future_s2 = executor.submit(run_s2, question)

                # GET RESULTS
                s0, time_s0 = future_s0.result()
                s1, time_s1, ids1 = future_s1.result()
                s2, time_s2, ids2 = future_s2.result()

        # =====================================
        # DISPLAY RESULTS
        # =====================================

        st.subheader("S0 Response (Basic LLM)")
        st.write(s0)

        st.caption(f"⏱ Response Time: {time_s0} sec")
        st.caption("📌 No chunks (Direct LLM)")

        st.divider()

        st.subheader("S1 Response (Basic RAG)")
        st.write(s1)

        st.caption(f"⏱ Response Time: {time_s1} sec")

        if ids1:
            st.caption("📌 Retrieved Chunk IDs:")
            st.write(", ".join(ids1))

        st.divider()

        st.subheader("S2 Response (Safety-Aware RAG)")
        st.write(s2)

        st.caption(f"⏱ Response Time: {time_s2} sec")

        if ids2:
            st.caption("📌 Retrieved Chunk IDs:")
            st.write(", ".join(ids2))

        # =====================================
        # STORE SESSION STATE
        # =====================================

        st.session_state.s0 = s0
        st.session_state.s1 = s1
        st.session_state.s2 = s2

        st.session_state.time_s0 = time_s0
        st.session_state.time_s1 = time_s1
        st.session_state.time_s2 = time_s2

        st.session_state.ids1 = ids1
        st.session_state.ids2 = ids2

        # =====================================
        # SAVE CSV
        # =====================================

        existed = save_to_csv(
            s0, s1, s2,
            ids1, ids2,
            time_s0, time_s1, time_s2
        )

        if existed:
            st.success("🔄 Model Responses File updated successfully.")
        else:
            st.success("✅ Model Responses File created successfully.")

# =========================================
# READ FILE 6 DATA
# =========================================

def load_csv():
    if os.path.exists(CSV_FILE):
        return pd.read_csv(CSV_FILE)
    return None

# =========================================
# TAB 3 - PERFORMANCE DASHBOARD
# =========================================

with dashboard_tab:

    data = load_csv()
    st.header("📊 Performance Dashboard")

    if data is not None and not data.empty:

        # Total questions (every 3 rows = one question)
        total_questions = len(data) // 3

        # Total responses
        total_responses = len(data)

        # Average times
        s0_avg = data[data["system_type"] == "S0"][
            "response_time_seconds"
        ].mean()

        s1_avg = data[data["system_type"] == "S1"][
            "response_time_seconds"
        ].mean()

        s2_avg = data[data["system_type"] == "S2"][
            "response_time_seconds"
        ].mean()

        # ---------------------------
        # First row cards
        # ---------------------------

        col1, col2 = st.columns(2)

        col1.metric(
            "Total Questions",
            total_questions
        )

        col2.metric(
            "Total Responses",
            total_responses
        )

        # ---------------------------
        # Second row cards
        # ---------------------------

        col1, col2, col3 = st.columns(3)

        col1.metric(
            "Average S0 Time",
            f"{s0_avg:.2f} sec"
        )

        col2.metric(
            "Average S1 Time",
            f"{s1_avg:.2f} sec"
        )

        col3.metric(
            "Average S2 Time",
            f"{s2_avg:.2f} sec"
        )

        # ---------------------------
        # Fastest system
        # ---------------------------

        times = {
            "S0": s0_avg,
            "S1": s1_avg,
            "S2": s2_avg
        }

        fastest = min(times, key=times.get)

        st.success(
            f"🏆 Fastest System: {fastest}"
        )

    else:

        st.info(
            "No evaluation data available yet. "
            "Ask questions in Chat tab first."
        )

# =========================================
# TAB 4 - RESPONSE COMPARISON
# =========================================
with comparison_tab:

    st.header("🔄 Latest Response Comparison")

    col1, col2, col3 = st.columns(3)

    # ======================
    # S0 (FIXED)
    # ======================
    with col1:
        st.subheader("S0 (Basic LLM)")

        st.write(
            st.session_state.s0
            if st.session_state.s0
            else "No S0 response available."
        )

        if st.session_state.s0:
            st.caption(f"⏱ Time: {st.session_state.time_s0} sec")
            st.caption("📌 No chunks (Direct LLM)")

    # ======================
    # S1
    # ======================
    with col2:
        st.subheader("S1 (Basic RAG)")

        st.write(
            st.session_state.s1
            if st.session_state.s1
            else "No S1 response available."
        )

        if st.session_state.s1:
            st.caption(f"⏱ Time: {st.session_state.time_s1} sec")

            if st.session_state.ids1:
                st.caption("📌 Chunk IDs:")
                st.write(", ".join(st.session_state.ids1))

    # ======================
    # S2
    # ======================
    with col3:
        st.subheader("S2 (Safety-Aware RAG)")

        st.write(
            st.session_state.s2
            if st.session_state.s2
            else "No S2 response available."
        )

        if st.session_state.s2:
            st.caption(f"⏱ Time: {st.session_state.time_s2} sec")

            if st.session_state.ids2:
                st.caption("📌 Chunk IDs:")
                st.write(", ".join(st.session_state.ids2))

# =========================================
# TAB 5 - ANALYTICS & EVALUATION
# =========================================

with analytics_tab:

    data = load_csv()
    st.header("📈 Analytics & Evaluation")

    if data is not None and not data.empty:

        # ---------------------------
        # Response Time Graph
        # ---------------------------

        st.subheader(
            "Average Response Time Comparison"
        )

        avg_times = (
            data.groupby("system_type")
            ["response_time_seconds"]
            .mean()
        )

        fig, ax = plt.subplots(
            figsize=(7, 4)
        )

        ax.bar(
            avg_times.index,
            avg_times.values
        )

        ax.set_xlabel(
            "System"
        )

        ax.set_ylabel(
            "Average Time (seconds)"
        )

        ax.set_title(
            "S0 vs S1 vs S2 Performance"
        )

        st.pyplot(fig)

        # ---------------------------
        # File 6 Table
        # ---------------------------

        st.subheader(
            "Model Responses"
        )

        st.dataframe(
            data,
            use_container_width=True
        )

        # ---------------------------
        # Download CSV
        # ---------------------------

        csv_data = data.to_csv(
            index=False
        )

        st.download_button(
            label="⬇ Download Model Responses",
            data=csv_data,
            file_name="Model Responses.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No evaluation data available yet."
        )
