import streamlit as st

st.title("📊 Smart Study Analyzer")

st.write("Enter your marks:")

math = st.number_input("Math", 0, 100)
science = st.number_input("Science", 0, 100)
english = st.number_input("English", 0, 100)

if st.button("Analyze"):
    marks = {
        "Math": math,
        "Science": science,
        "English": english
    }

    avg = sum(marks.values()) / 3
    weakest = min(marks, key=marks.get)

    st.subheader("📈 Results")
    st.write(f"Average: {avg}")
    st.write(f"Weakest Subject: {weakest}")

    if avg >= 75:
        st.success("Great performance! 🚀")
    elif avg >= 50:
        st.warning("You can improve 📚")
    else:
        st.error("Needs improvement ⚠️")

    
    # 🔥 AI-like Suggestion
    if st.button("Get AI Suggestion"):
        if avg < 50:
            st.write(f"👉 Focus on {weakest}. Study 1-2 hours daily and revise basics.")
        elif avg < 75:
            st.write(f"👉 You are doing okay. Improving {weakest} can boost your score.")
        else:
            st.write("👉 Excellent work! Try advanced problems or help others.")