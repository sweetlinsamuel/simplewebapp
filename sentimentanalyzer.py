
import streamlit as st
from textblob import TextBlob

st.title("Sentiment Analyzer")
st.subheader("Customer Feedback Intelligence")
user_text = st.text_area ("Enter your review", height=150)

if st.button("Check result"):
    if user_text:
        blob = TextBlob(user_text)
        score = blob.sentiment.polarity

        st.write("---------------")

        if score > 0:
            st.success(f"Positive feedback, {score:.2f}")
            st.balloons()
        elif score < 0:
            st.error(f"Negative Review, {score:.2f}")

        else:
            st.warning(f"Neutral Review {score:.2f}")

    else:
        st.write("Write something")

st.sidebar.title("About")
st.sidebar.info("This is Basic NLP App")
