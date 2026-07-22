import streamlit as st
from groq import generate
import re

def looksincomp(text:str)->bool:
    if not text or len(text.strip()) < 10:
        return True
    
    t = text.strip()

    if t.endswith(("**", "*", "-", "—", ":", ",", "(", "[", "{")):
        return True

    if re.search(r"\d+\.\s*\*\*$", t):
        return True

    if not re.search(r"[.!?]\s*$", t):
        return True

    return False

def lookscomp(question:str, max_rounds:int=2)->str:
    baseprompt = ("Answer clearly in numbered points." "Do not cut sentences. Finish each point fully.\n\n"f"Question: {question}")

    ans = generate(baseprompt, temperature = 0.3, max_tokens = 1024)

    rounds = 0

    while rounds < max_rounds and looksincomp(ans):
        tprompt = ("Continue EXACTLY from where you stopped. ""Do NOT repeat earlier text. ""Finish the incomplete point and complete the answer.\n\n"f"Question: {question}\n\n"f"Answer so far:\n{ans}\n\nContinue:")

        var = generate(tprompt, temperature = 0.3, max_tokens = 1010)

        if not var or var.strip() in ans:
            break

        ans = (ans.rstrip()+"\n"+var.lstrip()).strip()
        rounds += 1

    return ans

def main():
    st.title("Teaching Assistant")
    st.write("WELCOME! I am your personal AI assistant")
    inp = st.text_input("Enter your question: ")
    if inp:
        st.write(f"**Your question** {inp}")
        response = lookscomp(inp)
        st.write(f"**Answer** ")
        st.markdown(response)

    else:
        st.info("Please enter a question to ask!")

main()
