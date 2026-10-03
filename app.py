import streamlit as st
import numpy as np
import pickle
from tensorflow.keras.models import load_model
from tensorflow.keras.preprocessing.sequence import pad_sequences


# Load models and assets into cache so they don't reload on every interaction
@st.cache_resource
def load_assets():
    model = load_model("lstm_model.h5")

    with open("tokenizer.pkl", "rb") as f:
        tokenizer = pickle.load(f)

    with open("max_len.pkl", "rb") as f:
        max_len = pickle.load(f)

    return model, tokenizer, max_len


model, tokenizer, max_len = load_assets()


def predict_next_words(seed_text, next_words):
    for _ in range(next_words):
        # Tokenize the current text
        token_list = tokenizer.texts_to_sequences([seed_text])[0]

        # Pad the sequence.
        # Note: Depending on how you trained it, maxlen might be max_len or max_len - 1
        token_list = pad_sequences([token_list], maxlen=max_len - 1, padding="pre")

        # Predict the next word index
        predicted = model.predict(token_list, verbose=0)
        predicted_word_index = np.argmax(predicted, axis=-1)[0]

        # Find the word corresponding to the predicted index
        output_word = ""
        for word, index in tokenizer.word_index.items():
            if index == predicted_word_index:
                output_word = word
                break

        # Append to the seed text
        seed_text += " " + output_word

    return seed_text


# --- Streamlit UI ---
st.set_page_config(page_title="Next Word Predictor", page_icon="📝")

st.title("📝 LSTM Next Word Predictor")
st.write("Enter a starting phrase and let the LSTM model generate the following words.")

# User inputs
input_text = st.text_input("Enter your text:", placeholder="Type something here...")
num_words = st.slider("Number of words to predict:", min_value=1, max_value=20, value=3)

# Prediction execution
if st.button("Predict"):
    if input_text.strip():
        with st.spinner("Generating..."):
            result = predict_next_words(input_text, num_words)
            st.success(result)
    else:
        st.warning("Please enter some text first.")
