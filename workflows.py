from langchain_core.runnables import RunnableParallel

from utils import(
    get_llm,
    get_str_parser,
    format_parallel_output
)

from prompts import(
    LEARNING_SUMMARY_PROMPT,
    LEARNING_KEYPOINTS_PROMPT,
    LEARNING_QUIZ_PROMPT,
    LEARNING_ANALOGY_PROMPT,
    NOTES_SUMMARY_PROMPT,
    NOTES_GAPS_PROMPT,
    NOTES_FLASHCARDS_PROMPT,
    NOTES_MINDMAP_PROMPT,
    INTERVIEW_QUESTIONS_PROMPT,
    INTERVIEW_ANSWERS_PROMPT,
    INTERVIEW_TIPS_PROMPT,
    INTERVIEW_ROADMAP_PROMPT,  
)

def build_learning_chain():
    llm = get_llm()
    parser = get_str_parser()

    return RunnableParallel(summary = LEARNING_SUMMARY_PROMPT | llm | parser,
                            key_points = LEARNING_KEYPOINTS_PROMPT | llm |parser,
                            quiz = LEARNING_QUIZ_PROMPT | llm | parser,
                            analogies = LEARNING_ANALOGY_PROMPT | llm |parser)

def build_notes_chain():
    llm = get_llm()
    parser = get_str_parser()

    return RunnableParallel(summary = NOTES_SUMMARY_PROMPT | llm |parser,
                            gaps = NOTES_GAPS_PROMPT | llm |parser,
                            flashcards = NOTES_FLASHCARDS_PROMPT | llm | parser,
                            mind_map = NOTES_MINDMAP_PROMPT | llm | parser)

def build_interview_chain():
    llm = get_llm()
    parser = get_str_parser()
    return RunnableParallel(questions = INTERVIEW_QUESTIONS_PROMPT | llm | parser,
                            answers = INTERVIEW_ANSWERS_PROMPT | llm | parser,
                            tips = INTERVIEW_TIPS_PROMPT | llm | parser,
                            roadmap = INTERVIEW_ROADMAP_PROMPT | llm |parser)

def run_learning_chain(topic):
    chain = build_learning_chain()
    results = chain.invoke({'topic':{topic}})
    return format_parallel_output(results)

def run_notes_chain(notes):
    chain = build_notes_chain()
    results = chain.invoke({'notes':{notes}})
    return format_parallel_output(results)

def run_interview_chain(topic):
    chain = build_interview_chain()
    results = chain.invoke({'topic':{topic}})
    return format_parallel_output(results)

