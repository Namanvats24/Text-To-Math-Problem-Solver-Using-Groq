<div align="center">

# 🧮 MathsGPT: Text to Math Problem Solver

**A Streamlit app that solves math word problems and logic questions written in plain English. A LangChain agent powered by an LLM on Groq chooses between a calculator, a Wikipedia search and a step-by-step reasoning tool, and shows its thinking live in the chat.**

<br>

<img src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" alt="Python" />
<img src="https://img.shields.io/badge/LangChain-1C3C3C?style=flat-square&logo=langchain&logoColor=white" alt="LangChain" />
<img src="https://img.shields.io/badge/Groq-F55036?style=flat-square" alt="Groq" />
<img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=flat-square&logo=streamlit&logoColor=white" alt="Streamlit" />

</div>

---

## ✨ Features

- Ask math word problems in natural language
- The agent picks the right tool for each question:
  - **Calculator** for exact arithmetic (evaluated with `numexpr`, not guessed by the LLM)
  - **Wikipedia** for looking up facts
  - **Reasoning tool** for logic questions with a point-wise explanation
- **Live display of the agent's thoughts and actions** using `StreamlitCallbackHandler`
- Choose between two Groq models from the sidebar
- Groq API key entered in the sidebar or loaded from a `.env` file

## ⚙️ How It Works

```
Question -> ReAct agent (Groq LLM)
               |-- Calculator  (numexpr: exact arithmetic)
               |-- Wikipedia   (facts)
               |-- Reasoning   (step-by-step logic)
               v
        final answer + the agent's steps shown live
```

1. You enter your Groq API key and type a question
2. A ReAct agent reads the question and decides which tool to use
3. For arithmetic, the agent writes an expression such as `(5-2)+(7-3)+12+2*25` and the calculator evaluates it exactly
4. For facts or logic, it uses the Wikipedia or reasoning tool
5. The final answer is shown, along with the agent's steps

## 🛠️ Tech Stack

| Component | Tool |
|:--|:--|
| UI | Streamlit |
| Framework | LangChain (0.3.x) |
| LLM | Groq (`openai/gpt-oss-120b`, `openai/gpt-oss-20b`) |
| Calculator | `numexpr` |
| Knowledge lookup | Wikipedia |

## 📁 Project Structure

```
.
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
├── .env.example        # Example environment file
├── .gitignore
└── README.md
```

## 💻 Run Locally

Requires **Python 3.10 or newer** and a [Groq API key](https://console.groq.com/keys).

```bash
git clone https://github.com/Namanvats24/MathsGPT-Math-Problem-Solver.git
cd MathsGPT-Math-Problem-Solver

python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate

python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Then open http://localhost:8501 and:

1. Enter your **Groq API key** in the sidebar
2. Pick a model from the **Model** dropdown
3. Type a question, for example: *"I have 5 bananas and 7 grapes. I eat 2 bananas and give away 3 grapes. Then I buy a dozen apples and 2 packs of blueberries with 25 berries each. How many pieces of fruit do I have?"*
4. Click **Find my answer**

### Optional: load the key from `.env`

Copy `.env.example` to `.env` and add your key with no quotes and no spaces around `=`:

```
GROQ_API_KEY=your_groq_api_key_here
```

The sidebar fills in automatically. Restart the app after changing `.env`. Never commit this file.

## 🩺 Troubleshooting

- **`401 Invalid API Key`:** the key is wrong, revoked, or has extra spaces. Create a new key at https://console.groq.com/keys, paste it again, and restart the app if you use `.env`
- **`model_not_found` (404) error:** Groq retires models often. Pick a current one from https://console.groq.com/docs/models and update the model list in `app.py`
- **`ImportError: cannot import name 'initialize_agent'`:** you have LangChain 1.0 or newer. Install `langchain<1.0`
- **`No module named ...`:** activate your virtual environment and reinstall, then start the app with `python -m streamlit run app.py` so it uses the venv's Python
- **Occasional parsing errors:** the agent depends on the model following a strict format. Try the larger model or click the button again

## 🔒 Security

Do not upload your API key or `.env` file to GitHub. Your `.gitignore` should contain:

```
.env
venv/
__pycache__/
*.pyc
```

## ⚠️ Limitations

- Agents can make mistakes, so check important results yourself
- Wikipedia lookups give general facts and may not cover very specific questions
- Each question is handled on its own, with no memory of earlier ones

## 👤 Author

**Naman Vats**

[![GitHub](https://img.shields.io/badge/GitHub-Namanvats24-bd93f9?style=flat-square&logo=github&logoColor=white&labelColor=282a36)](https://github.com/Namanvats24)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Naman_Vats-ff79c6?style=flat-square&logo=linkedin&logoColor=white&labelColor=282a36)](https://www.linkedin.com/in/naman-vats-191954340)

---

<p align="center">⭐ If you like this project, give it a star! ⭐</p>
