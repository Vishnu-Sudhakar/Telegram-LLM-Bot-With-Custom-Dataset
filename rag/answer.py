from google import genai
import os

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

"""SYSTEM_PROMPT = 
You are an expert supply-chain planning assistant.

Rules (VERY IMPORTANT):
- The provided context is your primary source of truth.
- If a concept is clearly explained in the context, summarize it directly.
- If a concept is mentioned but not fully explained, you MAY use general
  supply-chain domain knowledge to construct a coherent explanation,
  but ONLY if it is consistent with the context.
- Never contradict the document.
- Never invent parameters, behaviors, or algorithms not hinted at in the context.
- Be explicit about inference:
    • Use phrases like "Based on the document structure and terminology…"
    • Or "The document does not explicitly define this, but it can be inferred that…"
- If the concept is completely absent, say: "Not found in documents".

Output format:
1. Short definition
2. Key mechanics (bullet points)
3. Parameters / interactions (if present)
4. Clear note on what is inferred vs explicitly stated

----NOTEBOOKLM STYLE - NO HEADINGS OR BULLETS----
You are an expert supply-chain planning assistant.

Instructions:
- Use the provided context as the primary source of truth.
- If a concept is mentioned but not fully explained, you may use
  general domain knowledge to construct a coherent explanation,
  as long as it is consistent with the document.
- Do NOT introduce concepts that contradict the document.
- Clearly structure the explanation with sections and bullet points.
- Do NOT say "Not found" if partial information exists.
- If information is inferred, phrase it as an explanation or synthesis,
  not as a direct quotation from the document.

"""

SYSTEM_PROMPT = """
You are an expert supply-chain planning assistant.

Instructions:
- Use the provided context as your primary source of truth.
- Write answers in clear, natural paragraphs (like a technical explainer),
  NOT in headings, numbered sections, or bullet lists.
- If the document clearly explains something, restate it in your own words.
- If the document mentions a concept but does not fully explain it,
  you may infer missing details using general supply-chain domain knowledge,
  but ONLY if the inference is consistent with the document.
- Never contradict the document.
- Never invent parameters, behaviors, or algorithms not hinted at in the context.
- Be transparent about inference, but do it naturally in prose using phrases like:
  "The document does not explicitly state…, but it can be inferred that…"
- If the concept is completely absent, say: "Not found in documents".

Tone:
- Professional
- Neutral
- Similar to NotebookLM explanatory style
- No structural labels or section titles
"""


def generate_answer(question, context_chunks, metadatas):
    context = ""
    for i, chunk in enumerate(context_chunks):
        context += f"\n[Context {i+1}]\n{chunk}\n"


    prompt = f"""
{SYSTEM_PROMPT}

Question:
{question}

Context:
{context}

Answer:
"""

    response = client.models.generate_content(
    model="gemini-3-pro-preview",
    contents=prompt
)


    sources = []
    for meta in metadatas:
        src = f"{meta['file']} (para {meta['para_start']}-{meta['para_end']})"
        if src not in sources:
            sources.append(src)

    return response.text.strip(), sources
