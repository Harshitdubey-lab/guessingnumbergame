import streamlit as st
import random

st.title("🎯 Guess the Number Game")

if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 100)
    st.session_state.tries = 0
    st.session_state.win = False

guess = st.number_input(
    "Guess a number between 1 and 100",
    min_value=1,
    max_value=100,
    step=1
)

if st.button("Submit Guess") and not st.session_state.win:
    st.session_state.tries += 1

    if guess == st.session_state.number:
        st.success(f"🎉 You won in {st.session_state.tries} tries!")
        st.session_state.win = True
    elif guess < st.session_state.number:
        st.warning("Go a bit higher ⬆️")
    else:
        st.warning("Go a bit lower ⬇️")

if st.session_state.win:
    if st.button("Play Again"):
        st.session_state.number = random.randint(1, 100)
        st.session_state.tries = 0
        st.session_state.win = False
