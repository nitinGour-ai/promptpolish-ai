
def optimize_prompt(prompt, role, task, audience, output_format):

    prompt = prompt.strip()

    instructions = {
        "Explanation": "Explain the topic clearly with examples.",
        "Summary": "Summarize the important information.",
        "Writing": "Write clear and meaningful content.",
        "Coding": "Provide working code with explanations.",
        "Study Notes": "Prepare organized notes with definitions and examples.",
        "General": "Complete the task accurately."
    }

    optimized = f"""
Role: Act as a {role}.

Audience: {audience}

Task:
{prompt}

Instructions:
{instructions.get(task, instructions["General"])}

Output Format: {output_format}

Ensure the answer is clear, relevant, accurate and well organized.
"""

    return optimized.strip()


def score_prompt(prompt):

    text = prompt.lower()
    score = 20

    if len(text) >= 40:
        score += 15

    if "act as" in text:
        score += 15

    if "format" in text:
        score += 15

    if "example" in text:
        score += 15

    if "audience" in text:
        score += 10

    if "clear" in text:
        score += 10

    return min(score, 100)
