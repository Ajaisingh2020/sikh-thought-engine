import os
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

st.set_page_config(
    page_title="Indigenous Sikh Thought Engine",
    page_icon="◈",
    layout="wide"
)

# ---------- Load our intellectual framework ----------

def read_file(path):
    try:
        return Path(path).read_text(encoding="utf-8")
    except FileNotFoundError:
        return ""

constitution = read_file("constitution.md")

concept_files = Path("concepts").glob("*.md")
concept_memory = "\n\n".join(
    read_file(file) for file in concept_files
)

# ---------- Interface ----------

st.title("Indigenous Sikh Thought Engine")

st.caption(
    "Research • Conceptual Analysis • Coloniality Analysis • Narrative Analysis"
)

st.sidebar.header("Analysis Settings")

language = st.sidebar.selectbox(
    "Language",
    ["English", "Punjabi"]
)

mode = st.sidebar.selectbox(
    "Mode",
    [
        "Indigenous Sikh Analysis",
        "Coloniality Analysis",
        "Panth vs Electoral Politics",
        "Narrative Analysis",
        "Counterargument / Debate",
        "Facebook Explanation",
        "Long-form Article"
    ]
)

st.subheader("Material to Analyse")

source = st.text_area(
    "Paste a statement, article, political claim, speech or argument:",
    height=300
)

question = st.text_input(
    "What specifically do you want to investigate?"
)

# ---------- AI ----------

if st.button("Analyse"):

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        st.error(
            "OPENAI_API_KEY has not been configured yet."
        )

    elif not source.strip():
        st.warning("Please paste some material first.")

    else:

        client = OpenAI(api_key=api_key)

        system_prompt = f"""
You are the analytical component of the
Indigenous Sikh Thought Engine.

ENGINE CONSTITUTION:

{constitution}

CONCEPT MEMORY:

{concept_memory}

Your task is NOT to produce propaganda.

Your task is to investigate Sikh political and philosophical
questions using evidence and indigenous Sikh conceptual
categories.

Always distinguish:

PRIMARY SOURCE
HISTORICAL EVIDENCE
SCHOLARLY INTERPRETATION
MODERN POLITICAL CLAIM
OUR ANALYSIS
DISPUTED OR UNCERTAIN

Do not invent Gurbani quotations, historical events,
citations or sources.

Do not assume that modern categories such as religion,
democracy, nationalism, secularism, minority, majority,
left/right or nation-state automatically correspond to
Sikh concepts.

When relevant, investigate conceptual relationships involving:

Panth
Khalsa
Guru Panth
Sangat
Gurmata
Sarbat Khalsa
Miri-Piri
Patshahi
Dharam
Hukam

Always provide the strongest reasonable counterargument
to the interpretation being developed.

Output language: {language}
Analysis mode: {mode}
"""

        user_prompt = f"""
MATERIAL:

{source}

RESEARCH QUESTION:

{question if question else "Analyse the material comprehensively."}

Analyse using this structure:

1. What is actually being claimed?
2. Facts versus interpretation
3. Underlying political/philosophical framework
4. Indigenous Sikh conceptual analysis
5. Relevant historical context
6. Possible colonial conceptual inheritance
7. Modern Indian constitutional/electoral framework
8. Where the frameworks agree
9. Where the frameworks conflict
10. Evidence supporting the argument
11. Evidence still required
12. Strongest counterargument
13. Response to that counterargument
14. Uncertainties
15. Overall assessment

Never manufacture evidence.
"""

        with st.spinner("Analysing..."):

            try:
                response = client.responses.create(
                    model="gpt-5.2",
                    instructions=system_prompt,
                    input=user_prompt
                )

                st.subheader("Analysis")
                st.markdown(response.output_text)

            except Exception as e:
                st.error(f"Error: {e}")
