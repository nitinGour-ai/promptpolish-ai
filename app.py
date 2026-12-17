
import streamlit as st
from optimizer import optimize_prompt, score_prompt

st.set_page_config(
    page_title="PromptPolish AI",
    page_icon="✨",
    layout="wide"
)

st.title("✨ PromptPolish AI")

st.subheader(
    "Automated Prompt Engineering and Prompt Optimization Engine"
)

st.write(
    "Transform simple prompts into clear and structured instructions."
)

st.divider()

role = st.selectbox(
    "Choose AI Role",
    ["AI Expert", "Teacher", "Programmer", "Writer"]
)

task = st.selectbox(
    "Choose Task",
    ["Explanation", "Summary", "Writing", "Coding", "Study Notes", "General"]
)

audience = st.selectbox(
    "Choose Audience",
    ["Beginner", "College Student", "Professional"]
)

output_format = st.selectbox(
    "Choose Output Format",
    ["Headings and Bullet Points", "Step-by-Step", "Paragraphs", "Table"]
)

prompt = st.text_area(
    "Enter Your Basic Prompt",
    placeholder="Example: Explain Artificial Intelligence",
    height=150
)

if st.button("✨ Optimize Prompt", type="primary"):

    if not prompt.strip():
        st.warning("Please enter a prompt first.")

    else:

        result = optimize_prompt(
            prompt,
            role,
            task,
            audience,
            output_format
        )

        st.success("Your prompt has been optimized!")

        col1, col2 = st.columns(2)

        with col1:
            st.subheader("Original Prompt")
            st.write(prompt)

            st.metric(
                "Original Score",
                score_prompt(prompt)
            )

        with col2:
            st.subheader("Optimized Prompt")
            st.code(result)

            st.metric(
                "Optimized Score",
                score_prompt(result)
            )

st.divider()
st.caption("PromptPolish AI | SIP Project | Python + Streamlit")
