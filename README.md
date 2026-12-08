# Mini AI Text Analyzer

A lightweight Python command-line application powered by the Google GenAI SDK (`gemini-3.5-flash-lite`) and Pydantic. It accepts multi-line text input from the user and returns a structured analysis containing a concise summary, three key takeaways, and overall sentiment classification.

## Features

* **Short Summary:** Generates a concise 1–2 sentence overview of the input text.
* **Key Point Extraction:** Identifies and lists the 3 most important takeaways.
* **Sentiment Analysis:** Classifies the overall tone as `Positive`, `Negative`, or `Neutral`.
* **Structured Output:** Uses Pydantic schemas (`response_schema`) to guarantee reliable, consistent formatting.

## Prerequisites

* **Python 3.10+** installed on your system.
* A **Gemini API Key** from [Google AI Studio](https://aistudio.google.com/).

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/kvishwa-dev/Mini-AI-Text-Analyzer.git
cd Mini-AI-Text-Analyzer
```

### 2. Create and Activate a Virtual Environment

**Windows (Git Bash / MINGW64):**

```bash
python -m venv .venv
source .venv/Scripts/activate
```

**Windows (PowerShell):**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install Dependencies

With your virtual environment activated, install the required packages using `requirements.txt`:

```bash
pip install -r requirements.txt
```

### 4. Configure Your Gemini API Key

#### Option A: Using a `.env` File (Recommended)

1. Create a file named `.env` in the root of your project folder.
2. Add your API key to the file:

   ```env
   GEMINI_API_KEY=your_actual_api_key_here
   ```

3. Ensure `load_dotenv()` is called at the top of `text_analyzer.py` before initializing `genai.Client()`.
4. Keep `.env` listed in your `.gitignore` file so your key is never committed to GitHub.

#### Option B: Using Terminal Environment Variables

**Git Bash / Linux / macOS:**

```bash
export GEMINI_API_KEY="your_actual_api_key_here"
```

**Windows (PowerShell):**

```powershell
$env:GEMINI_API_KEY="your_actual_api_key_here"
```

**Windows (Command Prompt):**

```cmd
set GEMINI_API_KEY=your_actual_api_key_here
```

## Usage

1. Run the script from your activated virtual environment:

   ```bash
   python text_analyzer.py
   ```

2. Type or paste the text you want to analyze into the terminal.
3. Signal the end of your input:

   * **Windows:** Press `Enter`, then `Ctrl + Z`, then `Enter`
   * **macOS / Linux:** Press `Enter`, then `Ctrl + D`

### Example Output

```text
=== Mini AI Text Analyzer ===
Paste or type your text below.
When finished, press Enter, then Ctrl+D (Linux/macOS) or Ctrl+Z + Enter (Windows):

Hello, Today is December 4, 2026. I am Vishwajeet Kumar, working on Mini AI text analyzer project.
^Z

Analyzing text...

----------------------------------------
SENTIMENT: Neutral
----------------------------------------

SUMMARY:
Vishwajeet Kumar introduces himself on December 4, 2026, and notes that he is currently working on a Mini AI text analyzer project.

KEY POINTS:
  1. The statement is dated December 4, 2026.
  2. The speaker is Vishwajeet Kumar.
  3. He is developing a Mini AI text analyzer project.
----------------------------------------
```

## Project Structure

```text
Mini-AI-Text-Analyzer/
├── .venv/              # Python virtual environment (ignored by Git)
├── .env                # API key configuration (ignored by Git)
├── .gitignore          # Git ignore rules
├── requirements.txt    # Python dependencies
├── text_analyzer.py    # Main application script
└── README.md           # Project documentation
```