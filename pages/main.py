import streamlit as st
import sqlite3
import pandas as pd
from datetime import date
import random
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

if st.button("Summary"):
    st.switch_page("pages/main_summary.py")


# Navigation buttons
# st.sidebar.title("Navigation")
# if st.sidebar.button("Summary"):
#     st.switch_page("main_summary.py")
# if st.sidebar.button("Data Extractor"):
#     st.switch_page("pages/dataextractor.py")

# Main Header with Tabs
tabs = st.tabs(["Due", "Completed", "Overdue"])

with tabs[0]:
    button_columns = st.columns([1, 1])
    with button_columns[0]:
        add_button = st.button("ADD NEW TASK")
    with button_columns[1]:
        add_pdf = st.button("ADD FROM PDF")
    
    if 'popup_shown' not in st.session_state:
        st.session_state.popup_shown = False

    if add_button:
        st.session_state.popup_shown = not st.session_state.popup_shown

    if st.session_state.popup_shown:
        with st.container():
            task = st.text_input("Task", placeholder="Enter new task...")
            Category = st.text_input("Category", placeholder="Enter more text")
            priority = st.selectbox("Priority", ["low", "mid", "high"])
            deadline = st.date_input("Deadline").strftime("%Y-%m-%d")
            if st.button('ADD'):
                conn = sqlite3.connect("hackathon.db")
                cursor = conn.cursor()
                cursor.execute(f"INSERT INTO tasks values (12589,'{USERNAME}', '{task}','{deadline}','{Category}','{priority}','due', 'NULL')")
                conn.commit()
                st.session_state.popup_shown = False
    
    if add_pdf:
        st.switch_page("pages/dataextractor.py")
    
    st.header("Due Tasks")
    conn = sqlite3.connect("hackathon.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT task_description, task_deadline, category, status, priority FROM tasks WHERE username='{USERNAME}' and status='due' ORDER BY task_deadline")
    table_data = cursor.fetchall()
    data = []
    count = 1
    for row in table_data:
        row = list(row)
        row.append(count)
        count += 1
        data.append(row)
    
    header = st.columns([1, 4, 2, 2, 2, 2, 1])
    with header[0]:
        st.text('ID')
    with header[1]:
        st.text('TASKS')
    with header[2]:
        st.text('DATE')
    with header[3]:
        st.text("CATEGORY")
    with header[4]:
        st.text('STATUS')
    with header[5]:
        st.text('PRIORITY')
    
    for row in data:
        cols = st.columns([1, 4, 2, 2, 2, 2, 1])
        with cols[6]:
            new_toggle_key = f"due_{row[-1]}"
            if st.button(":white_check_mark: ", key=new_toggle_key):
                conn = sqlite3.connect("hackathon.db")
                cursor = conn.cursor()
                cursor.execute(f"UPDATE tasks SET status = 'completed' WHERE username = '{USERNAME}' AND task_description = '{row[0]}' AND task_deadline = '{row[1]}';")
                conn.commit()
                st.rerun()
        with cols[0]:
            st.text(row[-1])
        with cols[1]:
            st.text(row[0])
        with cols[2]:
            st.text(row[1])
        with cols[3]:
            st.text(row[2])
        with cols[4]:
            st.text(row[3])
        with cols[5]:
            st.text(row[4])

with tabs[1]:
    st.header("Completed Tasks")
    conn = sqlite3.connect("hackathon.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT task_description, task_deadline, category, status, priority FROM tasks WHERE username='{USERNAME}' and status='completed' ORDER BY task_deadline")
    table_data = cursor.fetchall()
    data = []
    count = 1
    for row in table_data:
        row = list(row)
        row.append(count)
        count += 1
        data.append(row)
    
    header = st.columns([1, 4, 2, 2, 2, 2, 1])
    with header[0]:
        st.text('ID')
    with header[1]:
        st.text('TASKS')
    with header[2]:
        st.text('DATE')
    with header[3]:
        st.text("CATEGORY")
    with header[4]:
        st.text('STATUS')
    with header[5]:
        st.text('PRIORITY')
    
    for row in data:
        cols = st.columns([1, 4, 2, 2, 2, 2, 1])
        with cols[6]:
            new_toggle_key = f"completed_{row[-1]}"
            if st.button(":arrow_backward:", key=new_toggle_key):
                conn = sqlite3.connect("hackathon.db")
                cursor = conn.cursor()
                cursor.execute(f"UPDATE tasks SET status = 'due' WHERE username = '{USERNAME}' AND task_description = '{row[0]}' AND task_deadline = '{row[1]}';")
                conn.commit()
                st.rerun()
        with cols[0]:
            st.text(row[-1])
        with cols[1]:
            st.text(row[0])
        with cols[2]:
            st.text(row[1])
        with cols[3]:
            st.text(row[2])
        with cols[4]:
            st.text(row[3])
        with cols[5]:
            st.text(row[4])

with tabs[2]:
    st.header("Overdue Tasks")
    conn = sqlite3.connect("hackathon.db")
    cursor = conn.cursor()
    cursor.execute(f"SELECT task_description, task_deadline, category, status, priority FROM tasks WHERE username='{USERNAME}' and status='overdue' ORDER BY task_deadline")
    table_data = cursor.fetchall()
    data = []
    count = 1
    for row in table_data:
        row = list(row)
        row.append(count)
        count += 1
        data.append(row)
    
    header = st.columns([1, 4, 2, 2, 2, 2, 1])
    with header[0]:
        st.text('ID')
    with header[1]:
        st.text('TASKS')
    with header[2]:
        st.text('DATE')
    with header[3]:
        st.text("CATEGORY")
    with header[4]:
        st.text('STATUS')
    with header[5]:
        st.text('PRIORITY')
    
    for row in data:
        cols = st.columns([1, 4, 2, 2, 2, 2, 1])
        with cols[6]:
            new_toggle_key = f"due_{row[-1]}"
            if st.button(":white_check_mark: ", key=new_toggle_key):
                conn = sqlite3.connect("hackathon.db")
                cursor = conn.cursor()
                cursor.execute(f"UPDATE tasks SET status = 'completed' WHERE username = '{USERNAME}' AND task_description = '{row[0]}' AND task_deadline = '{row[1]}';")
                conn.commit()
                st.rerun()
        with cols[0]:
            st.text(row[-1])
        with cols[1]:
            st.text(row[0])
        with cols[2]:
            st.text(row[1])
        with cols[3]:
            st.text(row[2])
        with cols[4]:
            st.text(row[3])
        with cols[5]:
            st.text(row[4])

# Logout button
if st.button("LOGOUT", key="logout"):
    st.session_state.username = None
    st.session_state.page = "login"
    st.switch_page("login.py")