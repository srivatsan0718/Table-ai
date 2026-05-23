# Table-ai
import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(
    page_title="Table AI - Personalized Study Timetable",
    page_icon="📅",
    layout="centered"
)

st.title("📅 Table AI")
st.markdown("**Personalized Study Schedule Based on Your Interest & Scores**")
st.markdown("---")

# Session State
if 'step' not in st.session_state:
    st.session_state.step = 1

# Step 1: Basic Info
if st.session_state.step == 1:
    st.subheader("1. Basic Information")
    
    name = st.text_input("Your Name", placeholder="Harikrishna")
    
    col1, col2 = st.columns(2)
    with col1:
        class_level = st.selectbox("Class", ["10", "11", "12"])
    with col2:
        board = st.selectbox("Board", ["Tamil Nadu State Board", "CBSE", "ICSE"])
    
    if st.button("Next →", type="primary"):
        if name and class_level:
            st.session_state.name = name
            st.session_state.class_level = int(class_level)
            st.session_state.board = board
            st.session_state.step = 2
            st.rerun()
        else:
            st.error("Please enter your name and class")

# Step 2: Group Selection
elif st.session_state.step == 2:
    st.subheader("2. Your Group")
    
    if st.session_state.class_level == 10:
        st.session_state.group = "Class 10"
        st.success("Class 10 - All Subjects")
        if st.button("Next →", type="primary"):
            st.session_state.step = 3
            st.rerun()
    else:
        group = st.radio("Select your Group:", 
                        ["PCM (Physics, Chemistry, Maths)", 
                         "PCB (Physics, Chemistry, Biology)", 
                         "Commerce"])
        
        if st.button("Next →", type="primary"):
            st.session_state.group = group
            st.session_state.step = 3
            st.rerun()

# Step 3: Subjects, Scores & Interest
elif st.session_state.step == 3:
    st.subheader("3. Subjects - Scores & Interest")
    
    if st.session_state.class_level == 10:
        subjects = ["Tamil", "English", "Mathematics", "Science", "Social Science"]
    elif "PCM" in st.session_state.group:
        subjects = ["Physics", "Chemistry", "Mathematics", "Computer Science", "English"]
    elif "PCB" in st.session_state.group:
        subjects = ["Physics", "Chemistry", "Biology", "English"]
    else:  # Commerce
        subjects = ["Accountancy", "Commerce", "Economics", "Business Maths", "English"]
    
    st.session_state.subjects = subjects
    
    data = []
    for sub in subjects:
        col1, col2, col3 = st.columns([3, 2, 3])
        with col1:
            st.write(f"**{sub}**")
        with col2:
            score = st.number_input(f"{sub} Score", 0, 100, 75, key=f"score_{sub}")
        with col3:
            interest = st.select_slider(f"Interest Level", 
                                      options=["Low", "Medium", "High", "Very High"], 
                                      value="High",
                                      key=f"int_{sub}")
        data.append({"Subject": sub, "Score": score, "Interest": interest})
    
    if st.button("Next →", type="primary"):
        st.session_state.subject_data = pd.DataFrame(data)
        st.session_state.step = 4
        st.rerun()

# Step 4: Study Hours
elif st.session_state.step == 4:
    st.subheader("4. Study Hours")
    
    hours = st.slider("How many hours do you plan to study per day?", 3, 12, 6)
    days = st.slider("How many days per week?", 5, 7, 6)
    
    if st.button("Generate Timetable 🚀", type="primary"):
        st.session_state.hours = hours
        st.session_state.days = days
        st.session_state.step = 5
        st.rerun()

# Final Result
elif st.session_state.step == 5:
    st.success(f"Hello {st.session_state.name}! 👋")
    st.subheader("📅 Your Personalized Weekly Timetable")
    
    # Prioritize subjects: High interest + Low score = Higher priority
    df = st.session_state.subject_data.copy()
    interest_map = {"Low": 1, "Medium": 2, "High": 3, "Very High": 4}
    df["Priority"] = df["Interest"].map(interest_map) * 10 + (100 - df["Score"])
    df = df.sort_values("Priority", ascending=False)
    
    subjects_list = df["Subject"].tolist()
    
    # Create Timetable
    days_list = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    time_slots = ["6:00 AM - 7:00 AM", "7:00 AM - 8:00 AM", "4:00 PM - 5:00 PM", 
                  "5:00 PM - 6:00 PM", "6:00 PM - 7:00 PM", "7:00 PM - 8:00 PM"]
    
    timetable = []
    for time in time_slots:
        row = {"Time": time}
        for i, day in enumerate(days_list[:st.session_state.days]):
            subject = subjects_list[(i + len(timetable)) % len(subjects_list)]
            row[day] = subject
        timetable.append(row)
    
    timetable_df = pd.DataFrame(timetable)
    
    st.dataframe(timetable_df, use_container_width=True, hide_index=True)
    
    st.info(f"**Total:** {st.session_state.hours} hours / day × {st.session_state.days} days")
    
    col1, col2 = st.columns(2)
    with col1:
        if st.button("🔄 Create New Timetable"):
            for key in list(st.session_state.keys()):
                del st.session_state[key]
            st.rerun()
    with col2:
        if st.button("📥 Download as PDF (Soon)"):
            st.info("PDF Export coming soon!")

st.caption("Made with ❤️ for Tamil Nadu Students | Class 10, 11 & 12")
