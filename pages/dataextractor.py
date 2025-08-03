import streamlit as st
import PyPDF2
import re
import pandas as pd
from datetime import datetime, timedelta
import sqlite3

st.set_page_config(page_title="Your App")

# Hide the multipage sidebar/nav
hide_sidebar_style = """
<style>
/* Hide the multipage navigation sidebar */
[data-testid="stSidebarNav"] {
    display: none !important;
}

/* If you want to hide the entire sidebar container as well, include: */
[data-testid="stSidebar"] {
    display: none !important;
}
</style>
"""

st.markdown(hide_sidebar_style, unsafe_allow_html=True)
# Check if user is logged in
if "username" not in st.session_state or st.session_state.username is None:
    st.switch_page("login.py")

# Hardcoded username (replace with session state)
USERNAME = st.session_state.username

# Logout button
# if st.button("LOGOUT", key="logout"):
#     st.session_state.username = None
#     st.session_state.page = "login"
#     st.switch_page("login.py")

# Navigation buttons
# st.sidebar.title("Navigation")
if st.button("Main"):
    st.switch_page("pages/main.py")
# if st.sidebar.button("Summary"):
#     st.switch_page("main_summary.py")

# Function to extract text from a PDF file
def extract_text_from_pdf(uploaded_file):
    reader = PyPDF2.PdfReader(uploaded_file)
    text = "\n".join([page.extract_text() for page in reader.pages if page.extract_text()])
    return text

# Function to extract course information (course name and instructor)
def extract_course_info(text):
    course_name_match = re.search(r'(?P<course>[A-Z]+ \d{3} - [\w ]+)', text)
    instructor_match = re.search(r'Instructor: (?P<instructor>[\w ]+)', text)
    return {
        "Course Name": course_name_match.group("course") if course_name_match else "Unknown",
        "Instructor": instructor_match.group("instructor") if instructor_match else "Unknown",
    }

# Function to extract explicit deadlines from the text
def extract_explicit_deadlines(text, course_name):
    deadlines = []
    # Regex pattern for midterm and final exams
    exam_patterns = [
        (r'Midterm exam 1\s+(\w+ \d{1,2}, \d{4})', "Midterm Exam 1"),
        (r'Midterm exam 2\s+(\w+ \d{1,2}, \d{4})', "Midterm Exam 2"),
        (r'Final exam\s+(\w+ \d{1,2}, \d{4})', "Final Exam"),
    ]
    for pattern, name in exam_patterns:
        match = re.search(pattern, text)
        if match:
            deadlines.append({"Task": name, "Due Date": match.group(1), "Category": course_name, "Priority": "high"})
    
    # Regex pattern for assignments
    assignment_patterns = [
        (r'Assignment \d+ due (\w+ \d{1,2}, \d{4})', "Assignment"),
    ]
    for pattern, name in assignment_patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            deadlines.append({"Task": f"{name} {match[0]}", "Due Date": match[1], "Category": course_name, "Priority": "mid"})
    
    return deadlines

# Function to extract relative deadlines (e.g., "due one week after the lecture")
def extract_relative_deadlines(text, course_name):
    deadlines = []
    relative_patterns = [
        (r'Assignment \d+ due (\d+) week[s]? after the lecture', "Assignment"),
    ]
    for pattern, name in relative_patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            weeks = int(match[0])
            due_date = datetime.now() + timedelta(weeks=weeks)
            deadlines.append({"Task": f"{name} {match[0]}", "Due Date": due_date.strftime("%Y-%m-%d"), "Category": course_name, "Priority": "mid"})
    return deadlines

# Function to add tasks to the database
def add_tasks_to_db(tasks, username):
    conn = sqlite3.connect("hackathon.db")
    cursor = conn.cursor()
    for task in tasks:
        cursor.execute(
            "INSERT INTO tasks (username, task_description, task_deadline, category, priority, status) VALUES (?, ?, ?, ?, ?, ?)",
            (username, task["Task"], task["Due Date"], task["Category"], task["Priority"], "due")
        )
    conn.commit()
    conn.close()

# Main function
def main():
    st.title("Syllabus Deadline Extractor")
    uploaded_file = st.file_uploader("Upload your syllabus (PDF)", type=["pdf"])
    if uploaded_file:
        text = extract_text_from_pdf(uploaded_file)
        course_info = extract_course_info(text)
        course_name = course_info["Course Name"]
        
        st.subheader("Course Information")
        st.write(course_info)
        
        explicit_deadlines = extract_explicit_deadlines(text, course_name)
        relative_deadlines = extract_relative_deadlines(text, course_name)
        all_deadlines = explicit_deadlines + relative_deadlines
        
        st.subheader("Extracted Deadlines")
        if all_deadlines:
            df = pd.DataFrame(all_deadlines)
            edited_df = st.data_editor(df, num_rows="dynamic", column_config={
                "Task": "Task",
                "Due Date": "Due Date",
                "Category": st.column_config.SelectboxColumn("Category", options=[course_name]),
                "Priority": st.column_config.SelectboxColumn("Priority", options=["low", "mid", "high"]),
            })
            
            if st.button("Confirm and Add to Database"):
                tasks = edited_df.to_dict("records")
                add_tasks_to_db(tasks, USERNAME)  # Use the hardcoded username
                st.success("Tasks added successfully!")
        else:
            st.warning("Couldn't find any deadlines in the PDF. You can enter them manually.")
            manual_task = st.text_input("Task Name")
            manual_date = st.date_input("Due Date")
            manual_category = st.selectbox("Category", [course_name])
            manual_priority = st.selectbox("Priority", ["low", "mid", "high"])
            if st.button("Add Manual Task"):
                task = {
                    "Task": manual_task,
                    "Due Date": manual_date.strftime("%Y-%m-%d"),
                    "Category": manual_category,
                    "Priority": manual_priority,
                }
                add_tasks_to_db([task], USERNAME)  # Use the hardcoded username
                st.success(f"Added: {manual_task} - {manual_date}")

if __name__ == "__main__":
    main()