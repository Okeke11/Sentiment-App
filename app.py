import streamlit as st
from textblob import TextBlob

st.title("🧠 Sentiment Analysis Web App")
st.write("Enter a sentence below to analyze whether the emotion is **Positive**, **Negative**, or **Neutral**.")

user_input = st.text_area("Type your text here:", height=150)

if st.button("Analyze Sentiment"):
    if user_input:
        # Create a TextBlob object
        blob = TextBlob(user_input)
        
        # Get the polarity score (-1 to 1)
        polarity = blob.sentiment.polarity
        
        # Determine the sentiment label based on polarity
        if polarity > 0:
            sentiment = "Positive"
            emoji = "😊"
            color = "success" # Green in Streamlit
        elif polarity < 0:
            sentiment = "Negative"
            emoji = "😠"
            color = "error" # Red in Streamlit
        else:
            sentiment = "Neutral"
            emoji = "😐"
            color = "info" # Blue in Streamlit

        st.subheader("Result:")
        
        if color == "success":
            st.success(f"{emoji} Sentiment: **{sentiment}**")
        elif color == "error":
            st.error(f"{emoji} Sentiment: **{sentiment}**")
        else:
            st.info(f"{emoji} Sentiment: **{sentiment}**")
            
        # Optional: Show the raw score for transparency
        st.write(f"**Polarity Score:** {round(polarity, 2)}")
        
    else:
        st.warning("Please enter some text first!")