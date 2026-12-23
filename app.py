import streamlit as st
from google import genai
from google.genai import types

# Page configuration
st.set_page_config(
    page_title="Comparative Legal Analyzer: Common vs. Civil Law",
    page_icon="⚖️",
    layout="wide"
)

st.title("⚖️ Comparative Legal & Contract Analyzer")
st.subheader("Analyze clauses under both Common Law and European Continental (Civil) Law")

# Sidebar for setup and system selection
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("Enter your Gemini API Key", type="password")
    st.caption("Generate a free key at Google AI Studio.")
    
    st.divider()
    
    analysis_mode = st.radio(
        "Select Legal Framework:",
        [
            "Side-by-Side Comparison (Both Systems)",
            "Common Law Only (US / UK)",
            "European Continental Law Only (Civil Code / EU)"
        ]
    )
    
    st.divider()
    st.info(
        "**Key Doctrinal Differences:**\n"
        "- **Common Law:** Relies on binding precedent (*stare decisis*), strict literal interpretation, and broad freedom of contract.\n"
        "- **Continental Law:** Relies on codified statutes (Civil Codes), mandatory good faith (*bona fides*), and stronger statutory protections against unfair terms."
    )
    st.warning("**Disclaimer:** Educational and comparative research tool only. Not formal legal advice.")

# Main input area
legal_text = st.text_area(
    "Paste your contract clause, agreement, or legal notice below:",
    height=220,
    placeholder="Example: 'The Employee agrees not to work for any competing business in Europe for 3 years after termination without additional compensation, and waives all rights to claim damages...'"
)

# Analyze button
if st.button("Run Legal Analysis", type="primary"):
    if not api_key:
        st.error("Please enter your Gemini API key in the sidebar.")
    elif not legal_text.strip():
        st.warning("Please paste some legal text first.")
    else:
        with st.spinner("Analyzing text across legal traditions..."):
            try:
                client = genai.Client(api_key=api_key)
                
                system_instruction = """
                You are an expert comparative law scholar specializing in both Anglo-American Common Law and European Continental (Civil) Law. 
                Analyze the user's legal text clearly, objectively, and in plain language for law students and practitioners.
                """

                if analysis_mode == "Side-by-Side Comparison (Both Systems)":
                    prompt = f"""
                    Analyze the following legal text and structure your response into these exact sections:

                    ### 1. Plain-Language Summary
                    - Explain what the text does in 2-3 simple sentences.

                    ### 2. Common Law Perspective (US / UK Principles)
                    - **Enforceability & Validity:** How would a Common Law court view this? (Address consideration, freedom of contract, literal interpretation, and unconscionability).
                    - **Key Risks & Red Flags:** What happens if a dispute goes to litigation under Common Law?

                    ### 3. European Continental Law Perspective (Civil Code / EU Principles)
                    - **Enforceability & Validity:** How would a Civil Law court view this? (Address statutory limits, mandatory good faith / *bona fides*, proportionality, and EU consumer/labor directives where relevant).
                    - **Key Risks & Red Flags:** Are any parts automatically void or overridden by mandatory statutory law?

                    ### 4. Key Comparative Takeaway
                    - Highlight the single biggest difference in how these two legal systems treat this specific text.

                    Legal Text:
                    {legal_text}
                    """
                elif analysis_mode == "Common Law Only (US / UK)":
                    prompt = f"""
                    Analyze the following legal text strictly from a Common Law (US/UK) perspective:
                    1. **Plain-Language Summary**
                    2. **Enforceability & Doctrinal Analysis** (Freedom of contract, consideration, precedent, literal wording, remedies like damages vs. specific performance)
                    3. **Red Flags & Drafting Improvements**

                    Legal Text:
                    {legal_text}
                    """
                else:
                    prompt = f"""
                    Analyze the following legal text strictly from a European Continental (Civil) Law perspective:
                    1. **Plain-Language Summary**
                    2. **Enforceability & Codified Law Analysis** (Statutory compliance, principle of good faith / *bona fides*, abuse of rights, mandatory statutory protections vs. freedom of contract)
                    3. **Red Flags & Void Clauses** (Identify terms likely to be struck down by a Civil Code or EU regulations)

                    Legal Text:
                    {legal_text}
                    """

                response = client.models.generate_content(
                    model="gemini-2.5-flash",
                    contents=prompt,
                    config=types.GenerateContentConfig(
                        system_instruction=system_instruction,
                        temperature=0.2,
                    )
                )
                
                st.success("Comparative Analysis Complete!")
                st.markdown(response.text)
                
            except Exception as e:
                st.error(f"Error: {e}")
