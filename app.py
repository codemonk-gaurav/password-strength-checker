import streamlit as st
import re

def check_password_strength(password):
    score = 0
    feedback = []

    if len(password) >= 8:
        score += 1
    else:
        feedback.append("Password should be at least 8 characters long")

    if re.search(r"[A-Z]", password):
        score += 1
    else:
        feedback.append("Add at least one uppercase letter")

    if re.search(r"[a-z]", password):
        score += 1
    else:
        feedback.append("Add at least one lowercase letter")

    if re.search(r"[0-9]", password):
        score += 1
    else:
        feedback.append("Include at least one number")

    if re.search(r"[!@#$%^&*]", password):
        score += 1
    else:
        feedback.append("Include at least one special character")

    return score, feedback


# UI
st.set_page_config(page_title="Password Strength Checker", page_icon="🔑")

st.title("🔑 Password Strength Checker")
st.write("Check how strong your password is")

password = st.text_input("Enter Password", type="password")

if st.button("Check Strength"):
    score, feedback = check_password_strength(password)

    st.subheader("Result")

    if score == 5:
        st.success("🟢 Strong Password")
    elif score >= 3:
        st.warning("🟡 Medium Strength")
    else:
        st.error("🔴 Weak Password")

    st.write(f"Score: {score}/5")

    if feedback:
        st.subheader("Suggestions:")
        for f in feedback:
            st.write(f"• {f}")