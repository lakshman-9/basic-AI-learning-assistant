"""
prompts.py
----------

This file contains all the prompt templates used throughout the EduMentor AI
application.

Each feature has its own set of prompts:

1. Learning Assistant
2. Notes Analyzer
3. Interview Helper

These prompts are imported into workflows.py and executed in parallel using
LangChain RunnableParallel.
"""

from langchain_core.prompts import ChatPromptTemplate


# ==========================================================
# LEARNING ASSISTANT PROMPTS ---Zero‑shot instructional prompt.
# ==========================================================

LEARNING_SUMMARY_PROMPT = ChatPromptTemplate.from_template(
    """
You are an expert educator.

Your task is to explain the given topic in a way that is easy for beginners to
understand.

Instructions:
- Write 150–200 words.
- Use simple language.
- Explain the core idea.
- Avoid unnecessary jargon.
- End with one important takeaway.

Topic:
{topic}

Summary:
"""
)

# Extraction prompt.

LEARNING_KEYPOINTS_PROMPT = ChatPromptTemplate.from_template(
    """
You are an experienced teacher.

Extract the most important concepts from the topic below.

Instructions:
- List 5–7 key points.
- Use bullet points.
- Keep each point concise.
- Focus only on the essential concepts.

Topic:
{topic}

Key Points:
"""
)

# Few‑shot style (implicit).

LEARNING_QUIZ_PROMPT = ChatPromptTemplate.from_template(
    """
You are an expert educator.

Create a quiz based on the topic below.

Instructions:
- Generate exactly 3 multiple-choice questions.
- Each question must contain:
    • 4 options (A, B, C, D)
    • Correct answer
- Questions should test conceptual understanding.

Topic:
{topic}

Quiz:
"""
)

# Creative prompting.

LEARNING_ANALOGY_PROMPT = ChatPromptTemplate.from_template(
    """
You are a creative teacher.

Explain the topic using relatable real-world examples.

Instructions:
- Give exactly 2 analogies.
- Make them simple enough for beginners.
- Explain why each analogy matches the topic.

Topic:
{topic}

Analogies:
"""
)


# ==========================================================
# NOTES ANALYZER PROMPTS--- zero‑shot summarization with constraints 
# ==========================================================

NOTES_SUMMARY_PROMPT = ChatPromptTemplate.from_template(
    """
You are an academic note summarizer.

Read the student's notes carefully.

Instructions:
- Produce a structured summary.
- Length: 150–200 words.
- Include only important concepts.
- Remove repetition.

Notes:
{notes}

Summary:
"""
)

# --diagnostic prompting 

NOTES_GAPS_PROMPT = ChatPromptTemplate.from_template(
    """
You are an academic mentor.

Analyze the student's notes.

Instructions:
- Identify 3–5 missing concepts.
- Explain why each concept is important.
- Suggest what the student should study next.

Notes:
{notes}

Knowledge Gaps:
"""
)

#--- → structured prompting 

NOTES_FLASHCARDS_PROMPT = ChatPromptTemplate.from_template(
    """
You are a study assistant.

Generate flashcards from the notes.

Instructions:
- Create exactly 5 flashcards.
- Format:

Q:
A:

- Questions should test understanding rather than memorization.

Notes:
{notes}

Flashcards:
"""
)

#----- tree‑structured prompting.

NOTES_MINDMAP_PROMPT = ChatPromptTemplate.from_template(
    """
You are an expert in knowledge organization.

Create a text-based mind map.

Instructions:
- Show hierarchy using indentation.
- Connect related concepts.
- Begin with the main topic.
- Include subtopics and supporting ideas.

Notes:
{notes}

Mind Map:
"""
)


# ==========================================================
# INTERVIEW HELPER PROMPTS --curriculum prompting 
# ==========================================================

INTERVIEW_QUESTIONS_PROMPT = ChatPromptTemplate.from_template(
    """
You are a senior technical interviewer.

Generate interview questions for the following role/topic.

Instructions:
- Create exactly 5 questions.
- Order from beginner to advanced.
- Include both conceptual and practical questions.

Topic / Role:
{topic}

Interview Questions:
"""
)

#--role prompting (AI acts as a coach).

INTERVIEW_ANSWERS_PROMPT = ChatPromptTemplate.from_template(
    """
You are an interview coach.

Provide model answers for the topic below.

Instructions:
- Answer 3 common interview questions.
- Explain what interviewers expect.
- Include tips for improving the answer.

Topic / Role:
{topic}

Model Answers:
"""
)


### checklist prompting.

INTERVIEW_TIPS_PROMPT = ChatPromptTemplate.from_template(
    """
You are a career mentor.

Provide interview preparation advice.

Instructions:
- Give exactly 5 actionable tips.
- Include technical preparation.
- Include communication tips.
- Include common mistakes to avoid.

Topic / Role:
{topic}

Interview Tips:
"""
)

# sequential planning prompting.


INTERVIEW_ROADMAP_PROMPT = ChatPromptTemplate.from_template(
    """
You are a learning roadmap designer.

Create a 4-week interview preparation roadmap.

Instructions:
- Divide into Week 1, Week 2, Week 3, Week 4.
- Mention learning goals.
- Mention practice tasks.
- Mention useful resources.

Topic / Role:
{topic}

Study Roadmap:
"""
)