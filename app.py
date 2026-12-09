
import streamlit as st
import random
import sqlite3
import json
import urllib.request
import urllib.error
from datetime import datetime

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="PrepAI | Mock Interview",
    page_icon="🎯",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: #0b1020;
    color: white;
}
.block-container {
    padding-top: 2rem;
}
.hero {
    background: linear-gradient(120deg, #512da8, #7b2ff7, #2f80ed);
    padding: 35px;
    border-radius: 20px;
    color: white;
    margin-bottom: 25px;
}
.hero h1 {
    font-size: 42px;
    margin-bottom: 5px;
}
.hero p {
    font-size: 18px;
}
.card {
    background: #171f35;
    padding: 22px;
    border-radius: 15px;
    border: 1px solid #303b58;
    min-height: 125px;
}
.card h3 {
    color: #a78bfa;
}
.stButton button {
    background: linear-gradient(90deg, #7b2ff7, #2f80ed);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: bold;
}
.stTextArea textarea, .stTextInput input {
    background: #171f35;
    color: white;
}
</style>
""", unsafe_allow_html=True)

# ---------------- QUESTION BANK ----------------

questions = {
    "Python": {
        "Easy": [
            "What is Python and what are its main features?",
            "What is the difference between a list and a tuple?",
            "What are variables in Python?",
            "What are Python data types?",
            "What is the difference between == and =?",
            "What is a dictionary in Python?",
            "What is the purpose of the input() function?",
            "What is type casting in Python?",
            "What is the difference between break and continue?",
            "What are functions in Python?",
            "What is indentation in Python?",
            "What is the None value in Python?",
            "What is slicing in Python?",
            "What is a module in Python?",
            "What is the difference between local and global variables?"
        ],
        "Medium": [
            "What is the difference between shallow copy and deep copy?",
            "Explain list comprehension with an example.",
            "What are *args and **kwargs?",
            "What is exception handling in Python?",
            "What is the difference between append() and extend()?",
            "Explain lambda functions in Python.",
            "What are decorators in Python?",
            "What is the difference between a list and a set?",
            "Explain file handling in Python.",
            "What is the difference between an iterator and an iterable?",
            "What are mutable and immutable data types in Python?",
            "What is the purpose of the if __name__ == '__main__' statement?",
            "What is a context manager in Python and why is the with statement used?",
            "What is the difference between a function parameter and an argument?",
            "How does exception handling work with try, except, else and finally?"
        ],
        "Hard": [
            "Explain Python's Global Interpreter Lock (GIL).",
            "What are generators and how do they work?",
            "Explain memory management in Python.",
            "What are metaclasses in Python?",
            "Explain multithreading versus multiprocessing.",
            "How does Python's garbage collection work?",
            "What are closures in Python?",
            "Explain the difference between __new__ and __init__.",
            "What is monkey patching in Python?",
            "How does Python handle variable scope and the LEGB rule?"
        ]
    },

    "DSA": {
        "Easy": [
            "What is a data structure?",
            "What is an array?",
            "What is a linked list?",
            "What is a stack?",
            "What is a queue?",
            "What is linear search?",
            "What is binary search?",
            "What is sorting?",
            "What is recursion?",
            "What is time complexity?",
            "What is an algorithm?",
            "What is space complexity?",
            "What is an index in an array?",
            "What is the difference between linear and binary search?",
            "What is traversal in a data structure?"
        ],
        "Medium": [
            "Explain the two-pointer technique.",
            "What is the sliding window technique?",
            "Explain the difference between a stack and a queue.",
            "How does a hash table work?",
            "What is the time complexity of binary search and why?",
            "Explain merge sort.",
            "What is a circular linked list?",
            "What is the difference between BFS and DFS?",
            "What is dynamic programming?",
            "How can you detect a cycle in a linked list?",
            "What is the difference between an array and a linked list in terms of access and insertion?",
            "How does a hash table handle collisions?",
            "What is a stable sorting algorithm? Give an example.",
            "How can you find the middle node of a singly linked list efficiently?",
            "What is the difference between time complexity and space complexity?"
        ],
        "Hard": [
            "Explain Dijkstra's shortest path algorithm.",
            "What is a segment tree and where is it used?",
            "Explain the difference between greedy algorithms and dynamic programming.",
            "How does a trie data structure work?",
            "Explain topological sorting.",
            "What is the difference between a minimum and maximum spanning tree?",
            "Explain the Floyd-Warshall algorithm.",
            "What is amortized time complexity?",
            "How does the union-find data structure work?",
            "Explain the concept of backtracking with an example."
        ]
    },

    "Machine Learning": {
        "Easy": [
            "What is Machine Learning?",
            "What are the types of Machine Learning?",
            "What is supervised learning?",
            "What is unsupervised learning?",
            "What is a dataset?",
            "What is a feature in Machine Learning?",
            "What is a label?",
            "What is classification?",
            "What is regression?",
            "What is model training?"
        ],
        "Medium": [
            "Explain the bias-variance tradeoff.",
            "What is overfitting and how can it be prevented?",
            "What is underfitting?",
            "Explain the difference between classification and regression.",
            "What is cross-validation?",
            "What is feature engineering?",
            "Explain the confusion matrix.",
            "What is the difference between precision and recall?",
            "What is gradient descent?",
            "Explain the difference between bagging and boosting.",
            "What is the difference between training, validation and test datasets?",
            "Why is feature scaling important in Machine Learning?",
            "What is one-hot encoding and when is it used?",
            "What is a learning rate in gradient descent?",
            "What is the difference between parametric and non-parametric models?",
        ],
        "Hard": [
            "Explain backpropagation in neural networks.",
            "What is the vanishing gradient problem?",
            "Explain how a Transformer model works.",
            "What is regularization and how does it work?",
            "Explain the mathematical intuition behind gradient descent.",
            "What is the difference between CNNs and RNNs?",
            "Explain attention mechanisms in deep learning.",
            "What are ensemble learning methods?",
            "How does the Adam optimizer work?",
            "Explain the difference between generative and discriminative models."
        ]
    },

    "DBMS": {
        "Easy": [
            "What is a DBMS?",
            "What is a database?",
            "What is a primary key?",
            "What is a foreign key?",
            "What is SQL?",
            "What is a table in DBMS?",
            "What is a record?",
            "What is normalization?",
            "What is a candidate key?",
            "What is the difference between DELETE and DROP?"
        ],
        "Medium": [
            "Explain the different types of SQL joins.",
            "What are ACID properties?",
            "What is the difference between WHERE and HAVING?",
            "Explain first, second and third normal forms.",
            "What is an index in DBMS?",
            "What is a subquery?",
            "What is the difference between clustered and non-clustered indexes?",
            "What is a transaction?",
            "Explain the difference between UNION and UNION ALL.",
            "What is database concurrency control?",
            "What are the different types of constraints in SQL?",
            "What is a view in DBMS and why is it used?",
            "What is the difference between a primary key and a unique key?",
            "What is a stored procedure in a database?",
            "What is referential integrity in DBMS?",
        ],
        "Hard": [
            "Explain different transaction isolation levels.",
            "What is the CAP theorem?",
            "Explain deadlock detection and prevention in DBMS.",
            "What is query optimization?",
            "Explain two-phase locking.",
            "What is database sharding?",
            "Explain the difference between horizontal and vertical partitioning.",
            "What is MVCC?",
            "Explain distributed database architecture.",
            "How does a B+ tree index work?"
        ]
    },

    "OOP": {
        "Easy": [
            "What is Object-Oriented Programming?",
            "What is a class?",
            "What is an object?",
            "What is inheritance?",
            "What is polymorphism?",
            "What is encapsulation?",
            "What is abstraction?",
            "What is a constructor?",
            "What is a method?",
            "What is the difference between a class and an object?"
        ],
        "Medium": [
            "Explain the four pillars of OOP.",
            "What is method overriding?",
            "What is method overloading?",
            "What is multiple inheritance?",
            "What is the difference between abstraction and encapsulation?",
            "What is the super() function in Python?",
            "What are instance and class variables?",
            "What is the difference between composition and inheritance?",
            "What is an abstract class?",
            "Explain the method resolution order (MRO) in Python.",
            "What is the difference between a class method and a static method in Python?",
            "What are getter and setter methods?",
            "What are constructors and destructors in object-oriented programming?",
            "What is the difference between an instance method and a class method?",
            "What are magic methods in Python? Give one example.",
        ],
        "Hard": [
            "Explain SOLID principles in object-oriented design.",
            "What are design patterns? Explain Singleton.",
            "Explain dependency injection.",
            "What is the diamond problem in multiple inheritance?",
            "Explain the Liskov Substitution Principle.",
            "What is the difference between composition and aggregation?",
            "Explain factory and observer design patterns.",
            "What is dynamic method dispatch?",
            "How does Python implement multiple inheritance?",
            "Explain the Open-Closed Principle with an example."
        ]
    }
}


# ---------------- SQLITE DATABASE ----------------

DB_NAME = "prepai.db"
OLLAMA_URL = "http://localhost:11434/api/chat"
OLLAMA_MODEL = "qwen2.5:3b"


def get_db_connection():
    connection = sqlite3.connect(DB_NAME)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database():
    with get_db_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS interviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                candidate TEXT NOT NULL,
                role TEXT NOT NULL,
                topic TEXT NOT NULL,
                difficulty TEXT NOT NULL,
                created_at TEXT NOT NULL,
                total_score REAL DEFAULT 0,
                average_score REAL DEFAULT 0
            )
        """)
        connection.execute("""
            CREATE TABLE IF NOT EXISTS interview_answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                interview_id INTEGER NOT NULL,
                question_number INTEGER NOT NULL,
                question TEXT NOT NULL,
                answer TEXT NOT NULL,
                score REAL,
                verdict TEXT,
                feedback TEXT,
                missing_points TEXT,
                ideal_answer TEXT,
                suggestion TEXT,
                FOREIGN KEY (interview_id) REFERENCES interviews(id)
            )
        """)


def save_interview_to_database():
    """Save one completed interview and its answers; return its database ID."""
    with get_db_connection() as connection:
        cursor = connection.execute(
            """
            INSERT INTO interviews
                (candidate, role, topic, difficulty, created_at)
            VALUES (?, ?, ?, ?, ?)
            """,
            (
                st.session_state.candidate,
                st.session_state.role,
                st.session_state.topic,
                st.session_state.level,
                datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ),
        )
        interview_id = cursor.lastrowid

        for index, question in enumerate(st.session_state.selected_questions):
            connection.execute(
                """
                INSERT INTO interview_answers
                    (interview_id, question_number, question, answer)
                VALUES (?, ?, ?, ?)
                """,
                (
                    interview_id,
                    index + 1,
                    question,
                    st.session_state.answers.get(index, ""),
                ),
            )
    return interview_id


def save_evaluation_to_database(interview_id, question_number, evaluation):
    with get_db_connection() as connection:
        connection.execute(
            """
            UPDATE interview_answers
            SET score = ?, verdict = ?, feedback = ?, missing_points = ?,
                ideal_answer = ?, suggestion = ?
            WHERE interview_id = ? AND question_number = ?
            """,
            (
                float(evaluation.get("score", 0)),
                str(evaluation.get("verdict", "")),
                str(evaluation.get("feedback", "")),
                json.dumps(evaluation.get("missing_points", []), ensure_ascii=False),
                str(evaluation.get("ideal_answer", "")),
                str(evaluation.get("suggestion", "")),
                interview_id,
                question_number,
            ),
        )


def update_interview_score(interview_id, evaluations):
    scores = [float(item.get("score", 0)) for item in evaluations.values()]
    total_score = sum(scores)
    average_score = total_score / len(scores) if scores else 0
    with get_db_connection() as connection:
        connection.execute(
            """
            UPDATE interviews
            SET total_score = ?, average_score = ?
            WHERE id = ?
            """,
            (total_score, average_score, interview_id),
        )


def evaluate_answer(question, answer, topic, difficulty):
    """Strictly evaluate an answer with Ollama and enforce score/verdict limits."""
    clean_answer = (answer or "").strip()

    # Reject blank, one-character, and one-word responses before calling the AI.
    # Every question in this interview bank asks the candidate to explain a concept;
    # a single character or isolated word cannot demonstrate that understanding.
    if not clean_answer or len(clean_answer) <= 2 or len(clean_answer.split()) < 2:
        reason = (
            "No answer was provided."
            if not clean_answer
            else "The response is too short to demonstrate understanding of the question."
        )
        return {
            "score": 0.0,
            "verdict": "Incorrect",
            "feedback": reason + " No marks can be awarded for this response.",
            "missing_points": ["Provide a relevant explanation that addresses the question."],
            "ideal_answer": "A valid explanation is required to demonstrate understanding.",
            "suggestion": "Write at least a short, relevant explanation using the key concept."
        }

    prompt = f"""
You are a STRICT technical interviewer grading a placement interview.
Your job is to judge factual correctness, not politeness, effort, confidence,
answer length, or use of technical-sounding words.

INTERVIEW DETAILS
Topic: {topic}
Difficulty: {difficulty}
Question: {question}
Candidate answer: {clean_answer}

GRADING PROCESS — FOLLOW IN THIS ORDER
1. Determine what the question is specifically asking.
2. Identify the minimum essential facts/concepts a correct answer must contain.
3. Compare the candidate's answer with those essential facts.
4. Check whether the answer contains factual errors or contradicts the correct concept.
5. Award marks ONLY for relevant, factually correct information.

STRICT SCORING RUBRIC
- 0/10: Blank, irrelevant, nonsense, or completely incorrect answer.
- 1–2/10: Mostly wrong; at most one small relevant fact is correct.
- 3–4/10: Some relevant understanding, but the central concept is wrong or major essentials are missing.
- 5–6/10: Partly correct; the central idea is present but important required details are missing or errors remain.
- 7–8/10: Correct central answer with only minor omissions relevant to what was asked.
- 9–10/10: Accurate and sufficiently complete answer that directly addresses the question.

MANDATORY RULES
- If the candidate gives an answer that is unrelated to the question, score 0.
- If the candidate states the opposite of the correct core concept, score at most 2.
- If the candidate does not communicate the central concept, score at most 4.
- If the answer contains a major factual error, do not label it Correct.
- Do NOT give 7/10 merely because the answer mentions the topic or sounds plausible.
- Do NOT demand extra details that the question did not ask for.
- Do NOT require examples, complexity analysis, use cases, or advanced details unless
  they are essential to answering this specific question.
- Accept equivalent wording and simple beginner-level language when the meaning is correct.
- Be honest and strict. Do not inflate scores to encourage the candidate.

Return ONLY valid JSON using exactly these keys:
{{
  "score": number from 0 to 10,
  "verdict": "Correct", "Partially Correct", or "Incorrect",
  "feedback": "explain exactly what was correct or incorrect",
  "missing_points": ["relevant missing concept or correction"],
  "ideal_answer": "a concise, factually correct answer to the question",
  "suggestion": "one practical improvement tip"
}}

Before returning JSON, verify that the score matches the rubric and the verdict.
"""

    payload = {
        "model": OLLAMA_MODEL,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are an objective examiner. Follow the grading rubric exactly. "
                    "Never inflate marks and never reward irrelevant answers."
                )
            },
            {"role": "user", "content": prompt}
        ],
        "stream": False,
        "format": "json",
        "options": {"temperature": 0, "top_p": 0.2},
        "keep_alive": "30m",
    }
    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )

    try:
        with urllib.request.urlopen(request, timeout=180) as response:
            result = json.loads(response.read().decode("utf-8"))

        content = result.get("message", {}).get("content", "")
        evaluation = json.loads(content)

        score = max(0.0, min(10.0, float(evaluation.get("score", 0))))
        verdict = str(evaluation.get("verdict", "Incorrect")).strip().lower()

        # Enforce score ceilings so a contradictory verdict cannot retain a
        # high score because of inconsistent model output.
        if verdict in {"incorrect", "wrong"}:
            score = min(score, 2.0)
            evaluation["verdict"] = "Incorrect"
        elif verdict in {"partially correct", "partially_correct", "partial"}:
            score = min(score, 6.0)
            evaluation["verdict"] = "Partially Correct"
        elif verdict == "correct":
            evaluation["verdict"] = "Correct"
        else:
            # Unknown labels should not accidentally produce a high score.
            score = min(score, 4.0)
            evaluation["verdict"] = "Partially Correct"

        if score <= 2.0:
            evaluation["verdict"] = "Incorrect"
        elif score <= 6.0 and evaluation["verdict"] == "Correct":
            evaluation["verdict"] = "Partially Correct"

        evaluation["score"] = round(score, 1)
        evaluation.setdefault("feedback", "Answer evaluated against the question.")
        evaluation.setdefault("missing_points", [])
        evaluation.setdefault("ideal_answer", "No ideal answer was returned.")
        evaluation.setdefault("suggestion", "Review the ideal answer and try again.")

        if not isinstance(evaluation["missing_points"], list):
            evaluation["missing_points"] = [str(evaluation["missing_points"])]

        return evaluation

    except urllib.error.URLError as error:
        raise RuntimeError(
            "Could not connect to Ollama. Make sure Ollama is running and "
            "the qwen2.5:3b model is installed."
        ) from error
    except (json.JSONDecodeError, KeyError, TypeError, ValueError) as error:
        raise RuntimeError(
            "The AI returned an unexpected response. Please try evaluating again."
        ) from error


def get_recent_interviews(limit=10):
    with get_db_connection() as connection:
        return connection.execute(
            """
            SELECT id, candidate, role, topic, difficulty, created_at,
                   total_score, average_score
            FROM interviews
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()



def get_performance_data():
    """Return saved interview records and grouped performance statistics."""
    with get_db_connection() as connection:
        interviews = connection.execute(
            """
            SELECT id, candidate, role, topic, difficulty, created_at,
                   total_score, average_score
            FROM interviews
            ORDER BY id ASC
            """
        ).fetchall()

    completed = [
        dict(row) for row in interviews
        if row["average_score"] is not None
    ]

    topic_scores = {}
    difficulty_scores = {}
    for row in completed:
        topic_scores.setdefault(row["topic"], []).append(float(row["average_score"] or 0))
        difficulty_scores.setdefault(row["difficulty"], []).append(float(row["average_score"] or 0))

    topic_averages = {
        topic: round(sum(scores) / len(scores), 2)
        for topic, scores in topic_scores.items()
    }
    difficulty_averages = {
        level: round(sum(scores) / len(scores), 2)
        for level, scores in difficulty_scores.items()
    }

    return completed, topic_averages, difficulty_averages


# Create the database and its tables automatically when the app starts.
initialize_database()


# ---------------- SESSION STATE ----------------

defaults = {
    "started": False,
    "index": 0,
    "answers": {},
    "finished": False,
    "selected_questions": [],
    "evaluations": {},
    "evaluation_attempted": False,
    "interview_db_id": None
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# ---------------- SIDEBAR ----------------

with st.sidebar:
    st.title("🎯 PrepAI")
    st.caption("Your AI Mock Interview Platform")
    st.divider()
    st.markdown("### Navigation")
    selected_page = st.radio(
        "Choose a page",
        ["Dashboard", "Mock Interview", "Performance", "Practice History"],
        label_visibility="collapsed",
    )
    st.divider()
    st.caption("Version 1.1")

# ---------------- HERO SECTION ----------------

st.markdown("""
<div class="hero">
    <h1>Welcome to PrepAI ✨</h1>
    <p>Your next opportunity starts with better preparation.</p>
    <p>Practice technical interviews and improve your confidence.</p>
</div>
""", unsafe_allow_html=True)

# ---------------- MAIN DASHBOARD ----------------

if selected_page == "Dashboard":
    st.header("🏠 Your PrepAI Dashboard")
    st.write("Your interview preparation workspace at a glance.")

    try:
        all_interviews, topic_averages, difficulty_averages = get_performance_data()
        interview_count = len(all_interviews)
        overall_average = (
            sum(float(item["average_score"] or 0) for item in all_interviews) / interview_count
            if interview_count else 0
        )
        best_score = max(
            (float(item["average_score"] or 0) for item in all_interviews),
            default=0,
        )

        metric1, metric2, metric3 = st.columns(3)
        metric1.metric("Interviews Completed", interview_count)
        metric2.metric("Overall Average", f"{overall_average:.1f}/10")
        metric3.metric("Best Interview Score", f"{best_score:.1f}/10")

        st.divider()
        st.subheader("🚀 Quick Start")
        st.write("Head to **Mock Interview** to practise Python, DSA, Machine Learning, DBMS or OOP.")
        st.info("Complete mock interviews to populate your performance statistics and charts.")

        if topic_averages:
            st.subheader("📊 Your Average Score by Topic")
            st.bar_chart({"Topic": list(topic_averages.keys()), "Average score": list(topic_averages.values())}, x="Topic", y="Average score")
        else:
            st.caption("Your topic performance chart will appear after your first evaluated interview.")

    except sqlite3.Error as error:
        st.error(f"Could not load dashboard statistics: {error}")

elif selected_page == "Performance":
    st.header("📊 Performance Dashboard")
    st.write("Track your interview scores and identify topics to improve.")

    try:
        all_interviews, topic_averages, difficulty_averages = get_performance_data()

        if not all_interviews:
            st.info("No completed interviews yet. Complete your first mock interview to see your performance here.")
        else:
            count = len(all_interviews)
            average = sum(float(item["average_score"] or 0) for item in all_interviews) / count
            best = max(float(item["average_score"] or 0) for item in all_interviews)

            metric1, metric2, metric3 = st.columns(3)
            metric1.metric("Total Interviews", count)
            metric2.metric("Overall Average", f"{average:.1f}/10")
            metric3.metric("Highest Average", f"{best:.1f}/10")

            st.divider()
            left, right = st.columns(2)

            with left:
                st.subheader("📚 Average Score by Topic")
                if topic_averages:
                    st.bar_chart({"Topic": list(topic_averages.keys()), "Average score": list(topic_averages.values())}, x="Topic", y="Average score")
                else:
                    st.caption("Topic scores will appear after evaluation.")

            with right:
                st.subheader("🎚️ Average Score by Difficulty")
                if difficulty_averages:
                    st.bar_chart({"Difficulty": list(difficulty_averages.keys()), "Average score": list(difficulty_averages.values())}, x="Difficulty", y="Average score")
                else:
                    st.caption("Difficulty scores will appear after evaluation.")

            st.divider()
            st.subheader("💪 Strengths and Improvement Areas")
            if topic_averages:
                strongest_topic = max(topic_averages, key=topic_averages.get)
                weakest_topic = min(topic_averages, key=topic_averages.get)
                strength_col, improve_col = st.columns(2)
                with strength_col:
                    st.success(f"Strongest topic: **{strongest_topic}** ({topic_averages[strongest_topic]:.1f}/10)")
                with improve_col:
                    st.warning(f"Needs more practice: **{weakest_topic}** ({topic_averages[weakest_topic]:.1f}/10)")
                st.caption("These insights are based on your average interview scores for each topic.")

            st.divider()
            st.subheader("📈 Interview Score Trend")
            trend_data = {
                "Interview": [f"Interview {index + 1}" for index in range(len(all_interviews))],
                "Average score": [float(item["average_score"] or 0) for item in all_interviews],
            }
            st.line_chart(trend_data, x="Interview", y="Average score")

    except sqlite3.Error as error:
        st.error(f"Could not load performance data: {error}")

elif selected_page == "Practice History":
    st.header("📚 Practice History")
    st.write("Review your previously completed mock interviews.")

    try:
        history = get_recent_interviews(limit=50)
        if history:
            for record in history:
                with st.container(border=True):
                    st.markdown(f"**{record['candidate']}** · {record['role']}")
                    st.write(
                        f"Topic: {record['topic']} | Difficulty: {record['difficulty']}"
                    )
                    st.caption(f"Date: {record['created_at']}")
                    st.metric("Average Score", f"{float(record['average_score'] or 0):.1f}/10")
        else:
            st.info("Your completed interviews will appear here.")
    except sqlite3.Error as error:
        st.error(f"Could not load interview history: {error}")

if selected_page == "Mock Interview":

    # ---------------- INTERVIEW SETUP ----------------

    st.header("🎤 Start Your Mock Interview")
    st.write("Customize your interview experience below.")

    name = st.text_input("Candidate Name", placeholder="Enter your name")

    col1, col2 = st.columns(2)

    with col1:
        role = st.selectbox(
            "Select Job Role",
            ["Python Developer", "Data Scientist", "AI/ML Engineer", "Web Developer"]
        )

        topic = st.selectbox(
            "Select Interview Topic",
            ["Python", "DSA", "Machine Learning", "DBMS", "OOP"]
        )

    with col2:
        level = st.selectbox(
            "Select Difficulty",
            ["Easy", "Medium", "Hard"]
        )

        st.selectbox(
            "Interview Type",
            ["Technical Interview"]
        )

    st.info("Each interview contains 10 questions. Questions will appear in random order.")

    if st.button("🚀 Start Interview", use_container_width=True):
        if not name.strip():
            st.warning("Please enter your name before starting.")
        else:
            st.session_state.candidate = name.strip()
            st.session_state.role = role
            st.session_state.topic = topic
            st.session_state.level = level

            # Randomize the order of all 10 questions
            st.session_state.selected_questions = random.sample(
                questions[topic][level], 10
            )

            st.session_state.started = True
            st.session_state.index = 0
            st.session_state.answers = {}
            st.session_state.finished = False
            st.session_state.evaluations = {}
            st.session_state.evaluation_attempted = False
            st.session_state.interview_db_id = None
            st.rerun()

    # ---------------- INTERVIEW QUESTIONS ----------------

    if st.session_state.started and not st.session_state.finished:

        st.divider()
        st.header("📝 Your Interview")

        q_list = st.session_state.selected_questions
        total = len(q_list)
        index = st.session_state.index

        st.progress((index + 1) / total)

        st.caption(f"Question {index + 1} of {total}")

        st.markdown(f"### {q_list[index]}")

        answer = st.text_area(
            "Your Answer",
            value=st.session_state.answers.get(index, ""),
            height=180,
            key=f"answer_{index}",
            placeholder="Type your answer here..."
        )

        col1, col2 = st.columns(2)

        with col1:
            if index < total - 1:
                if st.button("Next Question ➡️", use_container_width=True):
                    if not answer.strip():
                        st.warning("Please enter your answer before continuing.")
                    else:
                        st.session_state.answers[index] = answer.strip()
                        st.session_state.index += 1
                        st.rerun()

        with col2:
            if index == total - 1:
                if st.button("Submit Interview ✅", use_container_width=True):
                    if not answer.strip():
                        st.warning("Please enter your answer before submitting.")
                    else:
                        st.session_state.answers[index] = answer.strip()
                        st.session_state.finished = True
                        try:
                            st.session_state.interview_db_id = save_interview_to_database()
                        except sqlite3.Error as error:
                            st.error(f"Could not save this interview to the database: {error}")
                        st.rerun()

    # ---------------- COMPLETION PAGE ----------------

    if st.session_state.finished:

        st.balloons()

        st.success("🎉 Interview Completed Successfully!")

        st.header("Your Interview Summary")

        st.write(f"**Candidate:** {st.session_state.candidate}")
        st.write(f"**Job Role:** {st.session_state.role}")
        st.write(f"**Topic:** {st.session_state.topic}")
        st.write(f"**Difficulty:** {st.session_state.level}")

        st.metric(
            "Questions Answered",
            f"{len(st.session_state.answers)} / {len(st.session_state.selected_questions)}"
        )

        # ---------------- AUTOMATIC AI EVALUATION ----------------
        # Evaluation begins automatically the first time the results page loads.
        st.divider()
        st.header("🤖 AI Answer Evaluation")
        total_questions = len(st.session_state.selected_questions)

        if not st.session_state.evaluation_attempted:
            st.session_state.evaluation_attempted = True
            progress = st.progress(0)
            status = st.empty()
            evaluations = dict(st.session_state.evaluations)

            for i, question in enumerate(st.session_state.selected_questions):
                if i in evaluations:
                    progress.progress((i + 1) / total_questions)
                    continue

                status.write(
                    f"Evaluating answer {i + 1} of {total_questions}..."
                )
                try:
                    result = evaluate_answer(
                        question,
                        st.session_state.answers.get(i, ""),
                        st.session_state.topic,
                        st.session_state.level,
                    )
                    evaluations[i] = result
                    st.session_state.evaluations = evaluations

                    if st.session_state.interview_db_id is not None:
                        save_evaluation_to_database(
                            st.session_state.interview_db_id, i + 1, result
                        )

                except (RuntimeError, sqlite3.Error) as error:
                    st.error(f"Could not evaluate Question {i + 1}: {error}")
                    break

                progress.progress((i + 1) / total_questions)

            if st.session_state.interview_db_id is not None and evaluations:
                try:
                    update_interview_score(
                        st.session_state.interview_db_id, evaluations
                    )
                except sqlite3.Error as error:
                    st.warning(f"Could not update the saved interview score: {error}")

            status.write(
                "Evaluation finished."
                if len(evaluations) == total_questions
                else "Some answers still need evaluation."
            )

        evaluations = st.session_state.evaluations
        evaluated_scores = [
            float(item.get("score", 0))
            for item in evaluations.values()
        ]

        if evaluated_scores:
            total_score = sum(evaluated_scores)
            average_score = total_score / len(evaluated_scores)
            score_col1, score_col2 = st.columns(2)
            score_col1.metric("Total Score", f"{total_score:.1f} / 100")
            score_col2.metric("Average Score", f"{average_score:.1f} / 10")

            for i in sorted(evaluations):
                evaluation = evaluations[i]
                with st.expander(
                    f"Question {i + 1} — {evaluation.get('score', 0)}/10 · "
                    f"{evaluation.get('verdict', 'Evaluated')}",
                    expanded=(i == 0),
                ):
                    st.write("**Question:**", st.session_state.selected_questions[i])
                    st.write("**Your answer:**", st.session_state.answers.get(i, ""))
                    st.write("**Feedback:**", evaluation.get("feedback", ""))
                    st.write("**Missing points:**")
                    missing = evaluation.get("missing_points", [])
                    if isinstance(missing, list) and missing:
                        for point in missing:
                            st.write(f"- {point}")
                    else:
                        st.write("No major missing points identified.")
                    st.write("**Ideal answer:**", evaluation.get("ideal_answer", ""))
                    st.write("**Suggestion:**", evaluation.get("suggestion", ""))
        else:
            st.info("AI evaluation has not produced any results yet.")

        if len(evaluations) < total_questions:
            if st.button("🔁 Retry Remaining Evaluations", use_container_width=True):
                st.session_state.evaluation_attempted = False
                st.rerun()

        # ---------------- SUBMITTED ANSWERS ----------------
        st.divider()
        st.header("📝 Your Submitted Answers")

        for i, question in enumerate(st.session_state.selected_questions):
            st.markdown(f"**Q{i + 1}. {question}**")
            st.write(st.session_state.answers.get(i, "Not answered"))
            st.divider()

        # ---------------- INTERVIEW HISTORY ----------------
        st.divider()
        st.header("🗂️ Saved Interview History")
        try:
            history = get_recent_interviews()
            if history:
                for record in history:
                    st.write(
                        f"**{record['candidate']}** · {record['role']} · "
                        f"{record['topic']} ({record['difficulty']}) · "
                        f"{record['created_at']} · Average: "
                        f"{record['average_score']:.1f}/10"
                    )
            else:
                st.caption("Your completed interviews will appear here.")
        except sqlite3.Error as error:
            st.warning(f"Could not load interview history: {error}")

        if st.button("🔄 Start Another Interview", use_container_width=True):
            st.session_state.started = False
            st.session_state.index = 0
            st.session_state.answers = {}
            st.session_state.finished = False
            st.session_state.selected_questions = []
            st.session_state.evaluations = {}
            st.session_state.evaluation_attempted = False
            st.session_state.interview_db_id = None
            st.rerun()
