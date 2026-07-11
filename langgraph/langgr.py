import streamlit as st
from app import run_langgraph

st.set_page_config(
    page_title="AI Software Development Assistant",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Software Development Assistant")

st.write("Generate a complete Software Development Plan using LangGraph.")

problem = st.text_area(
    "Enter Project Idea",
    height=180,
    placeholder="Example: AI Career Mentor using RAG..."
)

if st.button("🚀 Generate"):

    if not problem.strip():
        st.warning("Please enter a project idea.")
        st.stop()

    with st.spinner("Running LangGraph Workflow..."):

        result = run_langgraph(problem)

    st.success("Completed Successfully!")

    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📋 Project Plan",
        "📑 Requirements",
        "🏗 Architecture",
        "💻 Development",
        "🔍 Review",
        "📖 Documentation"
    ])

    with tab1:
        st.markdown(result["project_plan"])

    with tab2:
        st.markdown(result["requirements"])

    with tab3:
        st.markdown(result["architecture"])

    with tab4:
        st.markdown(result["development"])

    with tab5:
        st.markdown(result["review"])

    with tab6:
        st.markdown(result["documentation"])