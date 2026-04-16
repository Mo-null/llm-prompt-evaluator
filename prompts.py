# prompts.py

def zero_shot_prompt(text):
    return f"""
Summarize the text and provide key points:

{text}
"""

def few_shot_prompt(text):
    return f"""
Example:

Text:
A multinational retail corporation reported a decline in quarterly profits due to rising supply chain costs and decreased consumer spending. The company cited inflation and global economic uncertainty as major contributing factors. In response, executives announced cost-cutting measures, including workforce reductions and operational restructuring. Analysts warn that while these actions may improve short-term financial performance, they could negatively impact employee morale and long-term growth.

Executive Summary:
The company experienced declining profits due to increased costs and reduced consumer spending, prompting cost-cutting measures such as layoffs and restructuring. While these steps may stabilize finances in the short term, they raise concerns about long-term growth and employee morale.

Key Points:
- Profit decline driven by supply chain costs and lower consumer spending
- Inflation and economic uncertainty are major contributing factors
- Company plans layoffs and restructuring to reduce costs
- Potential negative impact on employee morale and long-term growth

---

Now perform the same task:

Text:
{text}

Executive Summary:
...

Key Points:
- ...
"""

def advanced_prompt(text):
    return f"""
### Role:
You are an Expert AI Research Analyst.

### Task:
Analyze and summarize the text.

### Instructions:
1. Identify main themes
2. Identify risks or implications
3. Write an Executive Summary (max 3 sentences)
4. Provide Key Points as bullet list

### Constraints:
- Professional tone
- Clear structure

### Input:
{text}

### Output Format:

Executive Summary:
...

Key Points:
- ...
"""