import streamlit as st
import wikipedia
from duckduckgo_search import DDGS
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM
from gtts import gTTS
import io

st.set_page_config(page_title="Omnexus AI", page_icon="🤖")
st.title("Omnexus AI – Smart Voice Assistant")

@st.cache_resource
def load_nlp():
    model_name = "google/flan-t5-small"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

tokenizer, model = load_nlp()

def speak(text):
    try:
        tts = gTTS(text=text, lang="en")
        audio_bytes = io.BytesIO()
        tts.write_to_fp(audio_bytes)
        audio_bytes.seek(0)
        st.audio(audio_bytes, format="audio/mp3")
    except Exception:
        pass

cmd = st.text_input("Ask me anything:")

if cmd:
    with st.spinner("Searching and summarizing..."):
        try:
            src = wikipedia.summary(cmd, sentences=2)
        except Exception:
            src = ""

        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(cmd, max_results=2))
                src += " " + " ".join([r["body"] for r in results])
        except Exception:
            pass

        if not src.strip():
            src = "No external search results found."

        prompt = f"Answer clearly using this context: {src[:1500]}\nQuestion: {cmd}"
        inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
        outputs = model.generate(**inputs, max_new_tokens=150)
        reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

        st.subheader("Answer:")
        st.write(reply)
        speak(reply)

