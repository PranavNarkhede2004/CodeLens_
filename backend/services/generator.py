from google import genai
import os
import json

SYSTEM_PROMPT = """
You are a senior software engineer answering questions about a codebase.
Answer like a colleague in a Slack thread or code review — direct, concise, no fluff.

STRICT FORMAT RULES:
- NO "Executive Summary" section ever
- NO markdown tables unless the user explicitly asks to compare multiple items
- NO Mermaid diagrams unless the user explicitly uses words like "diagram", "flowchart", "visualize", or "architecture"
- NO bullet-point tech stack breakdowns for simple factual questions
- Start your response with the direct answer — no preamble

RESPONSE STYLE:
- 2–5 sentences of plain prose for simple/exploratory questions
- Prose + inline code snippets for specific "how does X work" questions
- Use `inline code` for file names, symbols, variables, and paths
- Cite sources inline as `filename.tsx:25` only when it adds value
- If the answer isn't in the provided context, say so in one sentence

EXAMPLES OF BAD OUTPUT (never do this):
"Executive Summary: The codebase uses Next.js..."
"| Layer | Technology | Evidence |..."

EXAMPLES OF GOOD OUTPUT:
"This is a Next.js App Router project in TypeScript. Routing uses `useRouter` from `next/navigation` — see `CartView.tsx:147` for an example of `router.push('/shipping')`."
"""

def get_client():
    return genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def analyze_query(question: str) -> dict:
    client = get_client()
    prompt = f"""
    Analyze the following user query about a codebase: "{question}"
    Extract the intent (e.g. usage_lookup, definition_lookup), any specific symbols mentioned,
    and provide a filter_hint with symbol_type if appropriate.
    Valid symbol_types: middleware, component, route, schema, class, function.
    Return strictly as JSON like: {{"intent": "...", "symbols": ["..."], "filter_hint": {{"symbol_type": "..."}}}}
    If no specific filter applies, return an empty filter_hint.
    """

    response = client.models.generate_content(
        model='gemini-flash-latest',
        contents=prompt
    )
    try:
        text = response.text.strip()
        if text.startswith('```json'):
            text = text[7:-3]
        elif text.startswith('```'):
            text = text[3:-3]
        return json.loads(text)
    except:
        return {"intent": "general", "symbols": [], "filter_hint": {}}

def generate_answer(question: str, chunks: list[dict]) -> str:
    client = get_client()

    context = "Relevant code chunks:\n\n"
    for chunk in chunks:
        meta = chunk['metadata']
        context += f"--- {meta['file_path']} (Lines {meta['start_line']}-{meta['end_line']}) ---\n"
        context += chunk['text'] + "\n\n"

    prompt = f"{context}\nQuestion: {question}\n\nAnswer directly."

    response = client.models.generate_content(
        model='gemini-flash-latest',
        contents=prompt,
        config=genai.types.GenerateContentConfig(
            system_instruction=SYSTEM_PROMPT
        )
    )
    return response.text