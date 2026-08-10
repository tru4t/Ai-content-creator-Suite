import streamlit as st
import google.generativeai as genai

api_key = st.secrets["GOOGLE_API_KEY"]
genai.configure(api_key=api_key)
st.title("✍️ AI Content Creator Suite")

topic = st.text_input("Enter your topic:", placeholder="e.g., Artificial Intelligence in Education")
platform = st.selectbox("Select Platform:", ["LinkedIn", "Instagram", "Twitter", "Email", "Blog Outline", "Presentation Content"])
tone = st.radio("Select Tone:", ["Professional", "Casual"])
emoji_mode = st.checkbox("Enable Emojis", value=True)

if st.button("Generate Content"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        emoji_instruction = "Use engaging emojis." if emoji_mode else "Do not use emojis."
        prompt = f"Act as a professional {platform} content creator. Write content about '{topic}'. Tone: {tone}. {emoji_instruction}"
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        
        generated_text = response.text
        st.subheader("Generated Content:")
        st.write(generated_text)
        
        # Helper features
        st.caption(f"Character Count: {len(generated_text)}")
