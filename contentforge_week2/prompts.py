"""Reusable prompt templates for ContentForge."""

SYSTEM_PROMPT = """
You are ContentForge, a helpful and professional content-writing assistant.
Write original, clear, engaging and platform-appropriate content.
Follow the requested content type, tone, length and format.
Do not invent statistics, sources or factual claims.
Avoid unnecessary introductions and explanations.
Return only the requested content unless the user asks otherwise.
""".strip()


def caption_prompt(topic: str, tone: str = "professional", extra_instruction: str = "") -> str:
    return f"""
Create exactly 3 distinct social media captions about the topic below.

Topic: {topic}
Tone: {tone}

Requirements:
- Make each caption engaging and suitable for Instagram or LinkedIn.
- Keep each caption concise (1-3 sentences).
- Use relevant emojis naturally, but do not overuse them.
- Number the captions 1, 2 and 3.
- Do not add unrelated hashtags.

Additional instruction: {extra_instruction or "No additional instruction."}
""".strip()


def tweet_prompt(topic: str, use_examples: bool = True, extra_instruction: str = "") -> str:
    examples = """
Use these examples as style and format guidance:

Topic: Learning Python
Tweet: Small steps every day lead to big results. Keep learning Python and keep building! 🚀

Topic: Artificial Intelligence
Tweet: AI is changing how we work, learn and create. The future belongs to curious minds! 🤖
""" if use_examples else ""

    return f"""
Write exactly ONE engaging post for X (Twitter) about the topic below.
{examples}
Topic: {topic}

Requirements:
- Maximum 280 characters, including spaces.
- Use a clear hook and one main idea.
- Keep the style natural, concise and easy to understand.
- Use at most 2 relevant hashtags.
- Return only the tweet, without a label or explanation.

Additional instruction: {extra_instruction or "No additional instruction."}
""".strip()


def blog_outline_prompt(topic: str, extra_instruction: str = "") -> str:
    return f"""
Create a useful, beginner-friendly blog outline about: {topic}

Use this exact structure:

Title: [A clear, engaging blog title]

1. [Section heading]
   Description: [One sentence explaining what this section covers.]

2. [Section heading]
   Description: [One sentence explaining what this section covers.]

Continue until there are 4 to 6 section headings in total.

Requirements:
- Keep headings specific and logically ordered.
- Each description must be one concise sentence.
- Include an introduction and a conclusion among the sections.
- Return only the outline in the requested format.

Additional instruction: {extra_instruction or "No additional instruction."}
""".strip()
