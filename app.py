import streamlit as st
import requests
from url import url

# 🔗 Replace with your deployed FastAPI URL
API_URL = url

st.set_page_config(
    page_title="Email Spam Detector",
    page_icon="📧",
    layout="centered"
)

st.title("📧 Email Spam Detection")
st.markdown("Detect whether an email is **Spam or Not Spam** using AI 🚀")

# -------------------------
# Input Fields
# -------------------------
subject = st.text_input("Subject")

email_text = st.text_area("Email Content")

sender_email = st.text_input("Sender Email")

# -------------------------
# Helper: Format text safely
# -------------------------
def format_text(text):
    return text.replace("\n", "\\n")

# -------------------------
# Button Action
# -------------------------
if st.button("Check Email", use_container_width=True):

    if not subject or not email_text or not sender_email:
        st.warning("⚠️ Please fill all fields")
    else:
        try:
            # Format input
            data = {
                "subject": subject,
                "email_text": format_text(email_text),
                "sender_email": sender_email
            }

            # API Call
            response = requests.post(API_URL, json=data)

            if response.status_code == 200:
                result = response.json()["message"]

                label = result["label"].lower()
                confidence = result["confidence"]

                # -------------------------
                # UI Output
                # -------------------------
                st.markdown("### 📊 Result")

                # Progress bar
                st.progress(confidence)

                if label == "spam":
                    st.error(f"🚨 Spam ({confidence*100:.2f}% confidence)")

                elif label in ["ham", "not spam"]:
                    st.success(f"✅ Not Spam ({confidence*100:.2f}% confidence)")

                else:
                    st.warning(f"⚠️ Uncertain ({confidence*100:.2f}% confidence)")

            else:
                st.error(f"API Error: {response.status_code}")
                st.json(response.json())

        except Exception as e:
            st.error(f"Error: {str(e)}")