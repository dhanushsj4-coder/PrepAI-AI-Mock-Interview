# PrepAI – AI Mock Interview Platform

PrepAI is a Streamlit-based mock interview platform that helps candidates practise technical interview questions across multiple subjects and difficulty levels. It uses a locally running Ollama model to evaluate answers and provides feedback, missing concepts, ideal answers, and improvement suggestions.

## Features

- **Five interview topics:** Python, Data Structures and Algorithms (DSA), Machine Learning, DBMS, and Object-Oriented Programming (OOP).
- **Three difficulty levels:** Easy, Medium, and Hard.
- **Random questions:** Each interview presents 10 randomly selected questions from the chosen topic and difficulty level.
- **Answer validation:** Candidates must enter an answer before moving to the next question or submitting the interview.
- **AI-powered evaluation:** Uses the local `qwen2.5:3b` model through Ollama to evaluate each answer.
- **Detailed feedback:** Shows a score out of 10, verdict, feedback, missing points, an ideal answer, and a suggestion for improvement.
- **Dashboard:** Displays completed interview count, overall average score, best interview score, and topic averages.
- **Performance analytics:** Shows topic-wise and difficulty-wise averages, strongest and weakest topics, and interview score trends.
- **Practice history:** Stores and displays previous interview sessions.
- **Local database:** Uses SQLite to save interview details, answers, and evaluation results.

## Technology Stack

- Python
- Streamlit
- Ollama
- Qwen 2.5 3B (`qwen2.5:3b`)
- SQLite
- Python standard-library modules: `random`, `sqlite3`, `json`, `urllib`, and `datetime`

## Requirements

- Python 3.10 or later
- Git (optional, for cloning the repository)
- Ollama
- The Ollama model `qwen2.5:3b`

## Setup and Run

### 1. Install Python

Install Python from [python.org](https://www.python.org/downloads/). During installation on Windows, enable the option to add Python to PATH.

Verify the installation:

```bash
python --version
```

### 2. Install Streamlit

```bash
python -m pip install streamlit
```

### 3. Install Ollama

Download and install Ollama from [ollama.com](https://ollama.com/).

Verify that Ollama is available:

```bash
ollama --version
```

### 4. Download the AI model

Open a terminal and run:

```bash
ollama pull qwen2.5:3b
```

Make sure Ollama is running before starting an interview. PrepAI sends evaluation requests to the local Ollama API at:

```text
http://localhost:11434/api/chat
```

### 5. Run PrepAI

Open a terminal in the project folder and run:

```bash
python -m streamlit run app.py
```

Streamlit will display a local URL, usually:

```text
http://localhost:8501
```

Open that address in your browser if it does not open automatically.

## How to Use

1. Open the **Mock Interview** page.
2. Enter the candidate name.
3. Choose a job role, interview topic, and difficulty.
4. Start the interview.
5. Answer all 10 questions.
6. Submit the interview and wait for automatic AI evaluation.
7. Review the score and question-wise feedback.
8. Visit **Dashboard**, **Performance**, and **Practice History** to review progress.

## Project Files

```text
AI-Mock-Interview/
├── app.py          # Streamlit application and interview logic
└── prepai.db       # SQLite database; created automatically when the app runs
```

The `prepai.db` file stores interview records and evaluation results locally. It is created automatically on first launch.

## Notes

- AI evaluation requires Ollama to be installed and running locally, with `qwen2.5:3b` available.
- The first evaluation may take longer while the local model loads.
- Interview records are stored in the local SQLite database on the machine running PrepAI.
- The app uses a local language model for evaluation; scores and feedback should be treated as practice guidance, not as a formal hiring assessment.

## Future Improvements

Possible future enhancements include user authentication, downloadable interview reports, more question banks, role-specific question sets, and deployment for online access.
