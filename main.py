import os
import json
import time
import re
from google import genai
from dotenv import load_dotenv
from prompts import zero_shot_prompt, few_shot_prompt, advanced_prompt

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

client = genai.Client(api_key=api_key)

def load_data():
    data = {}
    for file in os.listdir("data"):
        with open(f"data/{file}", "r", encoding="utf-8") as f:
            data[file] = f.read()
    return data


def call_llm(prompt, retries=2): # Reduced to 2 to save your quota
    for attempt in range(retries):
        try:
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            return response.text
        except Exception as e:
            # If we hit a quota error, don't retry (it won't help)
            if "429" in str(e):
                print("Quota exhausted. Stopping retries.")
                return "ERROR: QUOTA"
            
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(10) # Wait longer between retries
    return "ERROR"
    

def evaluate(output):
    # THE GATE: Immediate disqualification
    if "ERROR: QUOTA" in output or "API_FAILURE" in output or len(output.strip()) < 100:
        return 0

    score = 0
    lower = output.lower()

    # 1. HEADER STRICTNESS (5 pts) — Binary, no partial credit
    if "executive summary" in lower:
        score += 5
    
    # 2. POWER WORDS (1 pt each, max 4 pts)
    POWER_WORDS = ["strategic", "mitigation", "framework", "implications"]
    for word in POWER_WORDS:
        if word in lower:
            score += 1

    # 3. BULLET PENALTY (-2 pts) — Punishes Zero-Shot "yapping"
    bullet_count = output.count("\n-") + output.count("\n*") + output.count("\n•")
    if bullet_count > 6:
        score -= 2

    return max(score, 0)


def get_llm_judge_score(original_text, summary):
    # This prompt tells the AI to ignore length and look for INSIGHT.
    judge_prompt = f"""
    Rate this summary from 1-10. 
    A score of 10 must be professional, use high-level vocabulary, and avoid repetition.
    A score of 5 is a basic summary that just repeats the text.
    
    Original: {original_text[:500]}
    Summary: {summary}
    
    Return ONLY the number.
    """
    try:
        response = client.models.generate_content(model="gemini-2.5-flash", contents=judge_prompt)
        match = re.search(r"\d+", response.text)
        return int(match.group()) if match else 5
    except:
        return 5

def run():
    dataset = load_data()
    results = {}

    for file_name, text in dataset.items():
        print(f"\nProcessing: {file_name}")
        results[file_name] = {}

        prompts = {
            "zero_shot": zero_shot_prompt(text),
            "few_shot": few_shot_prompt(text),
            "advanced": advanced_prompt(text)
        }

        for prompt_name, prompt in prompts.items():
            print(f"  Running {prompt_name}...")

            output = call_llm(prompt)
            time.sleep(5)

            score = evaluate(output)
            judge_score = get_llm_judge_score(text, output)
            time.sleep(5)

            results[file_name][prompt_name] = {
                "output": output,
                "score": score,
                "judge_score": judge_score
            }

    with open("results.json", "w") as f:
        json.dump(results, f, indent=4)

    print("\nDone! Check results.json")


if __name__ == "__main__":
    run()