# ✨ Generative AI PR-1 — Prompt Lab

## 📌 Project Overview

This project develops a Gemini-powered **Generative AI Prompt Lab** using Python and Streamlit. It studies how prompt-engineering techniques and model sampling parameters influence classification quality, response consistency, diversity and latency. It also includes an AI-tool comparison and a feedback-driven prompt improvement workflow.

| Field | Detail |
|---|---|
| **Student** | Sanika Kale |
| **Institute** | Red & White Skill Education |
| **Subject** | Generative AI |
| **Project** | Practical Report 1 (PR-1) |
| **Project title** | Prompt Lab — Prompt Evaluation, Model Comparison and Streamlit Application |
| **Dataset** | [Twitter US Airline Sentiment — Kaggle](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment) |
| **Total marks** | 10 |

> **Important:** `Tweets.csv` and a Gemini API key are not included in this repository. Download the dataset separately and create your own local `.env` file. Never commit API keys or expose them in screenshots, notebooks, videos or GitHub.

---

## 📺 Presentation Video

**Video link:** Add your Google Drive or unlisted YouTube link here.

The practical video should be 5–10 minutes, include face picture-in-picture throughout, have clear audio, and demonstrate the notebook, experiments and running Streamlit application.

---

## 🎯 Project Objectives

- Understand the relationship between Artificial Intelligence, Machine Learning, Deep Learning and Generative AI.
- Practise zero-shot, one-shot, few-shot, role-based JSON and reasoned prompting.
- Connect to Gemini using the Google GenAI Python SDK.
- Evaluate different prompt techniques on the same held-out tweet dataset.
- Compare accuracy, Macro-F1, invalid-output percentage, token usage and response latency.
- Experiment with temperature, top-P and top-K where supported by the selected model.
- Test response diversity, repeated classification consistency, seed behaviour, output limits and stop sequences.
- Compare AI assistants and explore other AI tools.
- Build a Streamlit Prompt Lab with a feedback collection and dashboard.
- Improve a low-rated prompt and document the before-and-after comparison.

---

## 🧰 Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Pandas and NumPy | Dataset preparation and data handling |
| Google GenAI SDK | Gemini API integration |
| python-dotenv | Load API credentials from `.env` |
| Streamlit | Interactive Prompt Lab web application |
| Scikit-learn | Accuracy and Macro-F1 evaluation |
| Matplotlib | Experiment charts and visualisation |
| Jupyter Notebook | Experiments, evaluation and documentation |
| Git and GitHub | Version control and project submission |

---

## 📂 Dataset and API Configuration

### Dataset

The project uses the **Twitter US Airline Sentiment** dataset. The notebook requires these columns:

| Column | Description |
|---|---|
| `text` | Original airline tweet |
| `airline_sentiment` | Sentiment label: `negative`, `neutral` or `positive` |

Download `Tweets.csv` from the [Kaggle dataset page](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment) and place it in the `data/` folder.

```text
GenAI_PR1_Full_Submission/
├── GenAI_PR1.ipynb
└── data/
    └── Tweets.csv
```

### Held-out evaluation data

The experiment uses 30 held-out tweets: 10 negative, 10 neutral and 10 positive. Use the same 30 tweets for each prompt technique. Few-shot examples must come from the remaining training pool and must not overlap with the held-out tweets.

**Data-splitting note:** Keep the original sampled row indices when creating the held-out set. Do not reset the index before dropping those rows from the training pool.

### Gemini API key

Create an API key in Google AI Studio. Store it in a local `.env` file:

```env
GEMINI_API_KEY=your_api_key_here
MODEL_ID=your_current_supported_gemini_model_id
```

Use a model ID currently supported by your account and SDK. Record the exact model ID and the date checked in the notebook/report. Keep `.env` out of Git.

---

## 🧠 Concepts and Prompt Techniques

### AI, ML, DL and Generative AI
Explain how Artificial Intelligence, Machine Learning, Deep Learning and Generative AI relate, and classify real-world products under the appropriate concepts.

### BI, AGI and Agentic AI
Compare Business Intelligence with Generative AI. Define AGI and Agentic AI, describe an agent workflow, and identify risks such as incorrect actions, privacy exposure and over-reliance.

### Prompt-engineering techniques

1. **Zero-shot:** Ask the model to classify a tweet without providing examples.
2. **One-shot:** Include one labelled example in the prompt.
3. **Few-shot:** Include six labelled examples, two from each sentiment class.
4. **Role + JSON:** Assign the model a role and request a structured JSON response with a valid sentiment label.
5. **Reasoned answer:** Ask for the final label and a concise justification. Do not request or publish private chain-of-thought.

### Sampling parameters
Test temperature, top-P and top-K values where supported. Record unsupported or rejected parameters as experimental findings. Parameter availability can vary by model and SDK version.

---

## 🔄 Experiment Workflow

The following diagram shows the main evaluation pipeline used in the Prompt Lab.

![Prompt Lab experiment workflow](assets/project_workflow.webp)

**Workflow explanation:**

1. Prepare 30 held-out airline tweets.
2. Apply each prompt technique to the same evaluation examples.
3. Send requests to the Gemini API.
4. Parse model outputs and calculate evaluation metrics.
5. Save experiment records to CSV files.
6. Generate graphs and document the findings.

---

## 🧪 Practical Tasks — Task 1 to Task 7

### Task 1 — Environment, Gemini API and Streamlit setup
Create a virtual environment, install the required packages, configure `.env` and `.gitignore`, make a first Gemini API call, and launch a basic Streamlit page.

**Expected outputs:** Successful API response, response time, token usage where available, working Streamlit page and secure environment configuration.

### Task 2 — Generative AI fundamentals
Explain AI/ML/DL/GenAI, classify real products, compare BI and GenAI, define AGI and Agentic AI, map the project to the course roadmap, and describe a feedback loop.

**Expected outputs:** Concept diagram/table, product classification, agent workflow, risk discussion and feedback-loop plan.

### Task 3 — Gemini and AI Studio exploration
Research Gemini's timeline, compare available model options, record model IDs and date checked, explore AI Studio, perform playground runs and test multimodal input where available.

**Expected outputs:** Sourced timeline, model comparison, AI Studio screenshots, playground runs and model comparison.

### Task 4 — Prompt technique evaluation
Evaluate zero-shot, one-shot, few-shot, role + JSON and reasoned prompts using the same 30 held-out tweets.

**Metrics:** Accuracy, Macro-F1, invalid-output percentage, token usage and mean latency.

**Expected outputs:** Results CSV, comparison table, accuracy/Macro-F1 graph, latency graph, example-order test, error analysis and a before/after prompt improvement.

### Task 5 — Sampling parameters and consistency
Test temperature, top-P and top-K; compare response diversity; repeat classifications; test seed/determinism behaviour, maximum output tokens and stop sequences.

**Expected outputs:** Parameter experiment tables, diversity measures, repeatability results, use-case settings table and notes on unsupported parameters.

### Task 6 — AI assistant and tool comparison
Score at least three accessible assistants on four common prompts. Prepare a Custom GPT Blueprint, test a Gemini system instruction, explore a Gem or skill if available, and complete the assigned mini-labs.

**Expected outputs:** Assistant scorecard, Blueprint, Gem/skill tests, verified mini-lab outputs and an AI tool-selection guide.

> If a tool is inaccessible or requires a paid plan, document the limitation. Do not purchase a subscription solely to complete the comparison.

### Task 7 — Streamlit Prompt Lab and feedback dashboard
The app is organised into four sections:

- **Playground:** Select a prompt technique, adjust supported sampling settings and view response/usage information.
- **Tweet Classifier:** Enter a tweet, receive a sentiment label and inspect the prompt.
- **Feedback Dashboard:** Save ratings to `feedback.csv`, show positive feedback by technique and download the CSV.
- **About:** Describe the project, model and limitations.

**Expected outputs:** Working application, at least 15 feedback ratings including two classmates, lowest-rated prompt revision, eight robustness tests, six screenshots and reflection.

---

## 📊 Experimental Results

### Accuracy and Macro-F1

![Prompt technique accuracy and Macro-F1](assets/prompt_metrics.webp)

**Current chart status:** The uploaded chart shows the axes, technique labels and legend, but no visible bars. This means the plotted accuracy and Macro-F1 values are missing, non-numeric or unavailable in the current `summary_df`. It is included here to document the current notebook output; it must not be interpreted as measured performance.

Before submitting final results:
- Run the Gemini evaluation cells successfully for all five prompt techniques.
- Confirm that `summary_df` contains numeric `accuracy` and `macro_f1` values.
- Check that no metric column is entirely `NaN`.
- Recreate the chart and replace this image with the completed graph.

### Mean response latency

![Mean response latency by technique](assets/prompt_latency.webp)

**Current chart status:** The displayed y-axis is scaled around \(10^{-5}\) seconds, which is unusually small for a Gemini API request. Verify the timing code before reporting these values as API latency. Measure the full request duration with `time.perf_counter()` immediately before and after the API call, and store the elapsed seconds.

Example timing pattern:

```python
import time

start_time = time.perf_counter()
response = client.models.generate_content(
    model=MODEL_ID,
    contents=prompt
)
latency_sec = time.perf_counter() - start_time

print(f"API response time: {latency_sec:.3f} seconds")
```

### Results table

Populate this table from the actual experiment output. Do not type estimated or invented scores.

| Prompt technique | Accuracy | Macro-F1 | Invalid % | Mean latency (s) | Tokens |
|---|---:|---:|---:|---:|---:|
| Zero-shot | Pending valid run | Pending | Pending | Pending | Pending |
| One-shot | Pending valid run | Pending | Pending | Pending | Pending |
| Few-shot (6) | Pending valid run | Pending | Pending | Pending | Pending |
| Role + JSON | Pending valid run | Pending | Pending | Pending | Pending |
| Reasoned answer | Pending valid run | Pending | Pending | Pending | Pending |

**Evaluation limitations:**
- The test set contains only 30 tweets, with 10 examples per class.
- One correct/incorrect tweet changes overall accuracy by about 3.3 percentage points.
- Small score differences should not be over-interpreted.
- Use identical held-out tweets across techniques.
- Keep few-shot examples outside the held-out set.
- Record API errors, invalid outputs and missing metrics.
- Record the exact model ID, date checked and parameter support.

---

## 📈 Graphs and Generated Outputs

The current graph images are stored in the `assets/` directory and embedded above. After rerunning the experiments, replace the images with the final valid charts.

| File | Description |
|---|---|
| `assets/project_workflow.webp` | Prompt Lab experiment workflow |
| `assets/prompt_metrics.webp` | Accuracy and Macro-F1 chart — currently missing bars |
| `assets/prompt_latency.webp` | Mean latency chart — timing scale requires verification |
| `results/temperature_sweep.png` | Temperature experiment |
| `results/top_p_sweep.png` | Top-P experiment |
| `results/top_k_sweep.png` | Top-K experiment |
| `results/diversity_comparison.png` | Unique outputs/Jaccard diversity |

Suggested screenshots:

| Screenshot | Description |
|---|---|
| `screenshots/ai_studio.png` | Google AI Studio |
| `screenshots/playground_runs.png` | Prompt playground experiments |
| `screenshots/streamlit_playground.png` | Streamlit Playground tab |
| `screenshots/streamlit_classifier.png` | Tweet Classifier tab |
| `screenshots/feedback_dashboard.png` | Feedback Dashboard tab |
| `screenshots/feedback_results.png` | Feedback ratings and prompt revision |

Only add screenshots after capturing the actual application or experiment output.

---

## 📁 Project Folder Structure

```text
GenAI_PR1_Full_Submission/
│
├── GenAI_PR1.ipynb
├── app.py
├── llm_utils.py
├── requirements.txt
├── .gitignore
├── .env.example
├── .env                    # Local only — never commit
├── README.md
├── Summary_Report.docx
├── Summary_Report.html
│
├── data/
│   ├── Tweets.csv          # Download separately
│   └── heldout_30_tweets.csv
│
├── assets/
│   ├── project_workflow.webp
│   ├── prompt_metrics.webp
│   └── prompt_latency.webp
│
├── results/
│   ├── temperature_sweep.png
│   ├── top_p_sweep.png
│   ├── top_k_sweep.png
│   └── diversity_comparison.png
│
└── screenshots/
    ├── ai_studio.png
    ├── playground_runs.png
    ├── streamlit_playground.png
    ├── streamlit_classifier.png
    ├── feedback_dashboard.png
    └── feedback_results.png
```

The `assets/` directory is required for the three embedded images to display in GitHub. Keep the relative folder structure when uploading the README.

---

## 📦 Installation and How to Run

### 1. Open the project folder
Open `GenAI_PR1_Full_Submission` in VS Code.

### 2. Create and activate a virtual environment

**Windows PowerShell:**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### 4. Configure Gemini API credentials
Copy `.env.example` to `.env`, then add your API key and a currently supported model ID:

```env
GEMINI_API_KEY=your_api_key_here
MODEL_ID=your_current_supported_gemini_model_id
```

Never share or commit `.env`.

### 5. Add the dataset
Download `Tweets.csv` from [Kaggle](https://www.kaggle.com/datasets/crowdflower/twitter-airline-sentiment) and place it at `data/Tweets.csv`.

### 6. Run the notebook

```bash
jupyter notebook
```

Open `GenAI_PR1.ipynb` and run all cells from top to bottom. Confirm that the dataset loads, Gemini calls succeed and valid numeric results are generated before interpreting the graphs.

### 7. Run the Streamlit app

```bash
streamlit run app.py
```

The app requires a valid local `.env` file and internet access to call Gemini.

---


## 👩‍💻 Author

**Sanika Kale**  
MCA Student | AI/ML & Data Science  
Red & White Skill Education
