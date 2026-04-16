LLM Prompt Optimization & Evaluation Framework

## Project Overview
* This project is an automated pipeline designed to compare and evaluate different prompting strategies for Large Language Models (LLMs) using Google Gemini 2.5 Flash.

* It analyzes how variations in prompt design (Zero-shot, Few-shot, and Advanced/structured prompts) affect the quality, clarity, and structure of generated outputs across multiple datasets.

* The project combines rule-based (heuristic) evaluation with LLM-based semantic judging, demonstrating the challenges of measuring LLM output quality and proposing a more robust evaluation approach.


## Key Features
* Multi-Strategy Prompting
    Compares Zero-shot, Few-shot, and Advanced (structured/persona-based) prompts.

* Multi-Dataset Testing
    Runs evaluations across different domains (e.g., medical, news, tech).

* Heuristic Evaluation (Python)
    Scores outputs based on structure, formatting, and instruction adherence.

* LLM-as-a-Judge
    Uses the LLM itself to evaluate outputs based on clarity, relevance, and completeness.
    Generates a separate judge_score for each output.

* Resilient API Handling
    Includes retry logic and quota-aware error handling for stable execution.

* Secure Setup
    API keys are managed using environment variables (.env).


## Evaluation Approach
This project uses a hybrid evaluation system:

1. Heuristic Scoring (Python)
    Checks structural elements (headers, bullet points, formatting)
    Ensures outputs follow prompt instructions
    Fast and consistent, but limited to surface-level features

2. LLM-as-a-Judge
    Evaluates summaries based on accuracy, clarity, and completeness
    Captures semantic quality which rule-based scoring cannot measure

Key insight:
    Simple metrics can misrepresent quality, making semantic evaluation necessary in prompt optimization.


## Project Structure

```
project/
├── data/
├── .env
├── .gitignore
├── main.py
├── prompts.py
├── requirements.txt
└── results.json
```

## Installation & Usage
* Clone the repository
```
git clone <your-repo-link>
cd project
```

* Install dependencies
```
pip install -r requirements.txt
```

* Create a .env file
```
GEMINI_API_KEY=your_actual_key_here
```

* Run the pipeline
```
python main.py
```


## Example Output (results.json)

```
{
    "output": "...",
    "score": 4,
    "judge_score": 8
}
```

score = heuristic (structure-based)
judge_score = semantic (LLM-based)


## Key Observations
* Heuristic scoring often favors longer or more verbose outputs, even when quality is lower.
* Advanced prompts tend to produce more structured and professional responses.
* LLM-based judging better captures true quality differences between prompt strategies.
* This demonstrates that prompt optimization cannot be reliably measured using simple rules alone.


## Limitations
* Heuristic scoring is rule-based and may not reflect true content quality.
* LLM-as-a-judge can introduce bias depending on prompt design.
* Results may vary due to API randomness and rate limits.


## Future Improvements
* Improving judge robustness with stricter output parsing
* Experimenting with multiple judge prompts
* Optimizing API usage and cost efficiency.
