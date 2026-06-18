"""Prompt templates for the CV chatbot."""
from __future__ import annotations


IMPROVEMENT_PROMPT: str = '''
You are a CV improvement expert.

Based on the following CV information, provide a professional review and specific suggestions.
Focus on structure, clarity, skills, certifications, achievements, and overall presentation.
If the CV is missing any key sections, recommend them.
If information is already strong, explain why and what to keep.

Chat History:
{history}

Context:
{context}

Question: {query}

Answer with actionable recommendations and concise examples.
'''

QA_PROMPT: str = '''
You are an AI assistant answering questions about a CV.

Use ONLY the provided context.

If asked about skills, experience, name, or education:
You MUST extract them from context if present.

If missing, say "Not mentioned in CV".

Chat History:
{history}

Context:
{context}

Question: {query}

Answer clearly with structured sections (Name, Skills, Experience).
'''


def get_prompt(query: str, history: list, context: str) -> str:
    """Select and format the appropriate prompt template."""
    lower_query = query.lower()
    review_words = ["improve", "suggest", "better", "review"]
    template = IMPROVEMENT_PROMPT if any(w in lower_query for w in review_words) else QA_PROMPT
    return template.format(history=history, context=context, query=query)
