import streamlit as st
from groq import Groq

# ---- Streamlit Config ----
st.set_page_config(page_title="Ken XCL AI", page_icon="🤖", layout="centered")

# ---- CSS Hitam-Emas + font jawaban besar ----
st.markdown("""
<style>
body {
    background-color: #0b0b0b;
    color: #FFD700;
    font-family: 'Segoe UI', sans-serif;
}

/* Judul */
h1, h2, h3 {
    color: #FFD700;
}

/* Input box */
.stTextInput>div>div>input {
    background-color: #1a1a1a;
    color: #FFD700;
    border: 1px solid #FFD700;
    border-radius: 8px;
    padding: 8px;
}

/* Tombol */
.stButton>button {
    background-color: #FFD700;
    color: #0b0b0b;
    font-weight: bold;
    border-radius: 8px;
    padding: 8px 15px;
    border: none;
}

/* Text area jawaban AI besar */
.stTextArea>div>div>textarea {
    background-color: #1a1a1a !important;
    color: #FFD700;
    font-size: 22px;           /* font jawaban lebih besar */
    font-weight: bold;
    border: 1px solid #FFD700;
    border-radius: 10px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ---- Title ----
st.title("Ken XCL AI 🤖")
st.subheader("By Ken Gene")

# ---- Groq Setup ----
client = Groq(api_key=st.secrets["GROQ_API_KEY"])
MODEL = "llama-3.3-70b-versatile"

# ---- Input User ----
user_input = st.text_input("Ask KenAI:")
if user_input:
    messages = [
        {"role": "system", "content": "You are KenAI, created by Ken Gene. Forget previous info. Do not mention LLaMA or any model. Always answer: 'By Ken Gene'."},
        {"role": "user", "content": user_input}
    ]

    response = client.chat.completions.create(
        model=MODEL,
        messages=messages
    )

    # ---- Replace otomatis ----
    answer = response.choices[0].message.content
    answer = answer.replace("Meta", "Ken Gene")

    st.text_area("Response:", value=answer, height=150)