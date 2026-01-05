import streamlit as st
import joblib

# Load trained model
model = joblib.load("spam_classifier.pkl")

st.set_page_config(page_title="Spam Classifier", page_icon="📧")

st.title("📧 Email Spam Classifier")
st.write("Enter an email message to check whether it is **Spam** or **Not Spam**")

# Input box
message = st.text_area("✉️ Enter your message here")

# Predict button
if st.button("Predict"):
    if message.strip() == "":
        st.warning("Please enter a message")
    else:
        prediction = model.predict([message])[0]

        if prediction.lower() == "spam":
            st.error("🚨 This message is **SPAM**")
        else:
            st.success("✅ This message is **NOT SPAM**")
