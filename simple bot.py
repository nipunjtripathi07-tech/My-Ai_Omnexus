import streamlit as st
import wikipedia
import re
from ddgs import DDGS
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM

st.set_page_config(page_title="Omnexus AI", page_icon="🤖")
st.title("Omnexus AI – Smart AI Assistant")

@st.cache_resource
def load_nlp():
    model_name = "google/flan-t5-base"
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    return tokenizer, model

tokenizer, model = load_nlp()

def clean_query(text):
    cleaned = re.sub(
        r"^(who is|who was|what is|what are|tell me about|define|explain)\s+",
        "",
        text.strip(),
        flags=re.IGNORECASE,
    )
    return cleaned.rstrip("?!.")

cmd = st.text_input("Ask me anything:")

if cmd:
    with st.spinner("Searching live sources and generating answer..."):
        topic = clean_query(cmd)
        src_parts = []

        # 1. Try Wikipedia first (cleanest, safest source)
        try:
            hits = wikipedia.search(topic)
            if hits:
                try:
                    src_parts.append(wikipedia.summary(hits[0], sentences=3, auto_suggest=False))
                except wikipedia.DisambiguationError as e:
                    if e.options:
                        src_parts.append(wikipedia.summary(e.options[0], sentences=3, auto_suggest=False))
        except Exception:
            pass

        # 2. Only use DuckDuckGo with strict SafeSearch if Wikipedia found nothing
        if not src_parts:
            try:
                results = DDGS().text(cmd, max_results=3, safesearch="on")
                for r in results:
                    url = r.get("href", "").lower()
                    body = r.get("body", "")
                    if body and "reddit.com" not in url:
                        src_parts.append(body)
            except Exception:
                pass

        context = " ".join(src_parts).strip()

        if not context:
            reply = "I couldn't retrieve safe, reliable search results for that query. Try asking another way."
        else:
            prompt = (
                f"Read the context below and write a clear, accurate 2-3 sentence answer to the question.\n\n"
                f"Context: {context[:2000]}\n\n"
                f"Question: {cmd}\n"
                f"Answer:"
            )
            inputs = tokenizer(prompt, return_tensors="pt", truncation=True, max_length=512)
            outputs = model.generate(
                **inputs,
                max_new_tokens=160,
                num_beams=3,
                no_repeat_ngram_size=3,
                early_stopping=True,
            )
            reply = tokenizer.decode(outputs[0], skip_special_tokens=True)

        st.subheader("Answer:")
        st.write(reply)

        with st.expander("View retrieved sources"):
            st.write(context if context else "No external context retrieved.")

