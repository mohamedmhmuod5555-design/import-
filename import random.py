import random
import streamlit as st

# إعداد عنوان التطبيق الرسومي
st.title("🎮 لعبة تخمين الأرقام (GUI App)")

# تهيئة المتغيرات في ذاكرة التطبيق (Session State) لضمان عدم إعادة تصفير اللعبة مع كل ضغطة زر
if "number" not in st.session_state:
    st.session_state.number = random.randint(1, 20)
    st.session_state.attempts = 0
    st.session_state.game_over = False

# خانة إدخال الاسم (بديل لـ input)
name = st.text_input("What is your name?")

if name:
    st.write(f"Well, **{name}**, guess a number between 1 to 20. You have 5 attempts.")

    # خانة اختيار الرقم (بديل لـ int(input))
    guess = st.number_input(
        "Take a guess:", min_value=1, max_value=20, step=1, key="guess_input"
    )

    # زر تأكيد التخمين (بديل لضغط Enter في الكود القديم)
    if st.button("Submit Guess") and not st.session_state.game_over:
        st.session_state.attempts += 1

        # الجمل الشرطية لمعالجة التخمين (بديل لـ if/elif القديمة)
        if guess < st.session_state.number:
            st.warning(
                f"Your guess is too low. (Attempt {st.session_state.attempts}/5)"
            )
        elif guess > st.session_state.number:
            st.warning(
                f"Your guess is too high. (Attempt {st.session_state.attempts}/5)"
            )
        else:
            st.success(
                f"🎉 Good job, {name}! You guessed my number in {st.session_state.attempts} guesses."
            )
            st.session_state.game_over = True

        # التحقق من نفاذ المحاولات والخسارة
        if st.session_state.attempts >= 5 and guess != st.session_state.number:
            st.error(
                f"❌ Game over, the number was {st.session_state.number}."
            )
            st.session_state.game_over = True

    # إظهار زر إعادة اللعب عند انتهاء الجيم
    if st.session_state.game_over:
        if st.button("Play Again 🔄"):
            del st.session_state.number
            del st.session_state.attempts
            del st.session_state.game_over
            st.rerun()