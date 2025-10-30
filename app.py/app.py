import streamlit as st
from emotion_detection import detect_emotion
from summarization import summarize_text

st.set_page_config(page_title="Emotion-Aware Study Assistant", page_icon="🎓")

st.title("🎓 Emotion-Aware Personalized Study Assistant")

st.write("This assistant adapts to your emotional state while helping you study!")

# User input
user_input = st.text_area("Enter your text or study notes here:")

if st.button("Analyze & Respond"):
    if user_input.strip() == "":
        st.warning("Please enter some text!")
    else:
        emotion = detect_emotion(user_input)
        summary = summarize_text(user_input)
        
        st.subheader("Detected Emotion:")
        st.info(emotion)
        
        st.subheader("Personalized Response:")
        if emotion == "confused":
            st.write("It seems you're a bit confused 🤔. Let’s simplify this topic together!")
        elif emotion == "stressed":
            st.write("Take a deep breath 😌. Don’t stress, learning takes time.")
        elif emotion == "motivated":
            st.write("Awesome! Keep the momentum going 💪.")
        else:
            st.write("You're doing great! Let's keep learning 📚.")
        
        st.subheader("Content Summary:")
        st.success(summary)
