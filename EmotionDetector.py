import streamlit as st
from textblob import TextBlob

st.title("Emotion Detector App")

user_text = st.text_area("Enter your text here:")

if st.button("Analyze Emotion"):
    blob = TextBlob(user_text)
    polarity = blob.sentiment.polarity


    if polarity > 0.5:
      emotion = "Very Positive"
    elif polarity > 0 and polarity <= 0.5:
      emotion = "Slightly Positive"
    elif polarity == 0:
      emotion = "Neutral"
    else:
      emotion = "Negative"

        st.write("Polarity Score:", polarity)
        st.write("Emotion Category:", emotion)
