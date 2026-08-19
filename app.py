import random
import streamlit as st

st.set_page_config(page_title="Number Guesser", page_icon="🎯")

st.title("🎯 Number Guessing Game")

# Difficulty Configurations: (max_number, max_attempts)
DIFFICULTIES = {
    "Easy (1-20, 10 attempts)": (20, 10),
    "Normal (1-50, 8 attempts)": (50, 8),
    "Hard (1-70, 7 attempts)": (70, 7),
}

# Select difficulty level
selected_diff = st.selectbox("Choose difficulty:", list(DIFFICULTIES.keys()))
max_num, max_attempts = DIFFICULTIES[selected_diff]


# Function to initialize or reset game state
def reset_game():
    st.session_state.number = random.randint(1, max_num)
    st.session_state.attempts = 0
    st.session_state.game_over = False
    st.session_state.message = ""


# Reset game state if difficulty changes or game isn't initialized yet
if (
    "number" not in st.session_state
    or st.session_state.get("current_diff") != selected_diff
):
    st.session_state.current_diff = selected_diff
    reset_game()

# Display game progress
st.info(
    f"Attempts remaining: **{max_attempts - st.session_state.attempts} / {max_attempts}**"
)

# Guess input and actions
if not st.session_state.game_over:
    user_guess = st.number_input(
        f"Guess a number between 1 and {max_num}:",
        min_value=1,
        max_value=max_num,
        step=1,
    )

    if st.button("Submit Guess", use_container_width=True):
        st.session_state.attempts += 1
        i = st.session_state.attempts

        if user_guess < st.session_state.number:
            st.session_state.message = f"higher! attempt: {i}"
        elif user_guess > st.session_state.number:
            st.session_state.message = f"lower! attempt: {i}"
        else:
            st.balloons()
            st.session_state.message = f"nice one after {i} attempt/s!"
            st.session_state.game_over = True

        # Check for loss condition
        if (
            st.session_state.attempts >= max_attempts
            and user_guess != st.session_state.number
        ):
            st.session_state.message = f"hard luck zero attempts left\nThe number was {st.session_state.number}"
            st.session_state.game_over = True

        st.rerun()

# Feedback message display
if st.session_state.message:
    if "nice one" in st.session_state.message:
        st.success(st.session_state.message)
    elif "hard luck" in st.session_state.message:
        st.error(st.session_state.message)
    else:
        st.warning(st.session_state.message)

# Play Again Button
if st.session_state.game_over:
    if st.button("Play Again?", use_container_width=True):
        reset_game()
        st.rerun()
        