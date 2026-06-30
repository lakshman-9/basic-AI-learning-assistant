import streamlit as st
from workflows import (run_learning_chain,
                       run_notes_chain,
                       run_interview_chain
                       )

st.title('Edutech Mentor Assistance')
st.write('An AI powered chatbot which can assist you through learning, Notes and Interview Preparation')

tab1,tab2, tab3 = st.tabs(['Learning Assistance','Notes Summraizer','Interview Prep Helper'])

with tab1:
    st.header('Learning Assistant')

    topic = st.text_input('Enter The Topics Name',key = 'learning')

    if st.button('Get Information'):
        if topic:
            with st.spinner('Generating......'):
                results = run_learning_chain(topic)

                st.subheader('Summary')
                st.markdown(results['summary'])

                st.subheader('Keypoints')
                st.markdown(results['key_points'])

                st.subheader('quiz')
                st.markdown(results['quiz'])

                st.subheader('Analogy')
                st.markdown(results['analogies'])    

with tab2:
    st.subheader('Notes Analyzer')
    notes = st.text_area('Paste the Notes here', height = 250)

    if st.button('Analyse'):
        if notes:
            with st.spinner('Generating......'):
                results = run_notes_chain(notes)

                st.subheader('Summary')
                st.markdown(results['summary'])

                st.subheader('Gaps')
                st.markdown(results['gaps'])

                st.subheader('Flashcards')
                st.markdown(results['flashcards'])

                st.subheader('Mind Map')
                st.markdown(results['mind_map'])

with tab3:
    st.subheader('Interview Prep Helper')
    topic = st.text_area('Select the job role')

    if st.button('Help to prepare'):
        if topic:
            with st.spinner('Generating......'):
                results = run_interview_chain(topic)

                st.subheader('Questions')
                st.markdown(results['questions'])

                st.subheader('Answers')
                st.markdown(results['answers'])

                st.subheader('Tips')
                st.markdown(results['tips'])

                st.subheader('Road Map')
                st.markdown(results['roadmap'])
                    
