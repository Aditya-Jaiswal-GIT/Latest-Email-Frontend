import streamlit as st
import requests
from url import url

API_URL =  url

st.set_page_config(page_title="Email Spam Detector", layout="centered")

st.title("📧 Email Spam Detection")
st.write("Enter email details below:")

# Inputs
subject = st.text_input("Subject")

email_text = st.text_area("Email Content")

sender_email = st.text_input("Sender Email")
sender_domain = st.text_input("Sender Domain")

# 🔥 Auto-fix function (important)
def format_text(text):
    return text.replace("\n", "\\n")

# Submit button
if st.button("Check Email"):

    if not subject or not email_text or not sender_email or not sender_domain:
        st.warning("⚠️ Please fill all fields")
    else:
        try:
            # Format email text
            formatted_text = format_text(email_text)

            data = {
                "subject": subject,
                "email_text": formatted_text,
                "sender_email": sender_email,
                "sender_domain": sender_domain
            }

            response = requests.post(API_URL, json=data)

            if response.status_code == 200:
                result = response.json()["message"]

                label = result["label"]
                confidence = result["confidence"]

                # UI Display
                if label == "spam":
                    st.error(f"🚨 Spam Detected ({confidence*100:.2f}% confidence)")
                elif label == "Not spam":
                    st.success(f"✅ Not Spam ({confidence*100:.2f}% confidence)")
                # else:
                #     st.warning(f"⚠️ Uncertain ({confidence*100:.2f}% confidence)")

            else:
                st.error(f"API Error: {response.status_code}")
                st.json(response.json())

        except Exception as e:
            st.error(f"Error: {str(e)}")