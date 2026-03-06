import streamlit as st
import secrets
import string

st.set_page_config(page_title="Password Generator")

st.title("🔐 Secure Password Generator")

# ---- User Controls ----
length = st.slider("Password Length", min_value=4, max_value=32, value=12)

use_upper = st.checkbox("Include Uppercase Letters", value=True)
use_lower = st.checkbox("Include Lowercase Letters", value=True)
use_digits = st.checkbox("Include Numbers", value=True)
use_special = st.checkbox("Include Special Characters", value=True)


def generate_password(length, use_upper, use_lower, use_digits, use_special):
    characters = ""

    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_special:
        characters += string.punctuation

    if not characters:
        return None

    password = "".join(secrets.choice(characters) for _ in range(length))
    return password


# ---- Generate Button ----
if st.button("Generate Password"):

    password = generate_password(
        length,
        use_upper,
        use_lower,
        use_digits,
        use_special
    )

    if password:
        st.success("Password Generated!")
        st.code(password)

        # Simple strength indicator
        strength_score = 0
        if length >= 8:
            strength_score += 1
        if use_upper:
            strength_score += 1
        if use_lower:
            strength_score += 1
        if use_digits:
            strength_score += 1
        if use_special:
            strength_score += 1

        st.subheader("Strength Indicator")
        st.progress(strength_score / 5)

        if strength_score <= 2:
            st.error("Weak Password")
        elif strength_score <= 4:
            st.warning("Moderate Password")
        else:
            st.success("Strong Password")

    else:
        st.error("Please select at least one character type.")