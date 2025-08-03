import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta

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

if st.button("Main"):
    st.switch_page("pages/main.py")

# Connect to the database
conn = sqlite3.connect("hackathon.db")
cursor = conn.cursor()

# Fetch tasks for the given username
query = f"SELECT * FROM tasks WHERE username = '{USERNAME}'"
tasks_df = pd.read_sql_query(query, conn)

# Convert task_deadline to datetime for easier filtering
tasks_df["task_deadline"] = pd.to_datetime(tasks_df["task_deadline"])

# Add overdue column
tasks_df["overdue"] = (tasks_df["status"] == "due") & (tasks_df["task_deadline"] < datetime.now())

# Streamlit app
st.title("Task Management Dashboard")
st.write(f"Welcome, **{USERNAME}**!")


# Interval selection
interval = st.selectbox("Select Interval", ["Daily", "Weekly", "Monthly", "Net (Overall)"])

# Filter tasks based on interval
if interval == "Daily":
    filtered_df = tasks_df[tasks_df["task_deadline"].dt.date == datetime.now().date()]
elif interval == "Weekly":
    start_of_week = datetime.now() - timedelta(days=datetime.now().weekday())
    end_of_week = start_of_week + timedelta(days=6)
    filtered_df = tasks_df[(tasks_df["task_deadline"].dt.date >= start_of_week.date()) & 
                       (tasks_df["task_deadline"].dt.date <= end_of_week.date())]
elif interval == "Monthly":
    start_of_month = datetime.now().replace(day=1)
    end_of_month = (start_of_month + timedelta(days=32)).replace(day=1) - timedelta(days=1)
    filtered_df = tasks_df[(tasks_df["task_deadline"].dt.date >= start_of_month.date()) & 
                       (tasks_df["task_deadline"].dt.date <= end_of_month.date())]
else:
    filtered_df = tasks_df  # Net (Overall)

# Pie chart grouping
st.subheader("Task Distribution")
group_by = st.selectbox("Group By", ["category", "priority", "status"])
pie_chart = px.pie(filtered_df, names=group_by, title=f"Tasks by {group_by.capitalize()}")
st.plotly_chart(pie_chart)

# Status table
st.subheader("Task Status")
total_tasks = len(filtered_df)
completed_tasks = len(filtered_df[filtered_df["status"] == "completed"])
overdue_tasks = len(filtered_df[filtered_df["overdue"]])
tasks_per_category = filtered_df["category"].value_counts().to_dict()
tasks_per_priority = filtered_df["priority"].value_counts().to_dict()
tasks_per_status = filtered_df["status"].value_counts().to_dict()

# Format tasks per category, priority, and status as comma-separated strings
tasks_per_category_str = ", ".join([f"{k}: {v}" for k, v in tasks_per_category.items()])
tasks_per_priority_str = ", ".join([f"{k}: {v}" for k, v in tasks_per_priority.items()])
tasks_per_status_str = ", ".join([f"{k}: {v}" for k, v in tasks_per_status.items()])

# Create status table
status_data = {
    "Metric": ["Total Tasks", "Completed Tasks", "Overdue Tasks", "Tasks per Category", "Tasks per Priority", "Tasks per Status"],
    "Value": [total_tasks, completed_tasks, overdue_tasks, tasks_per_category_str, tasks_per_priority_str, tasks_per_status_str]
}
status_df = pd.DataFrame(status_data)

# Function to highlight the "Overdue Tasks" row
def highlight_overdue(row):
    if row["Metric"] == "Overdue Tasks":
        return ["background-color: red"] * len(row)
    else:
        return [""] * len(row)

# Apply styling to the DataFrame
styled_df = status_df.style.apply(highlight_overdue, axis=1)

# Display the styled DataFrame without the index
st.dataframe(styled_df, use_container_width=True, hide_index=True)

# Display overdue tasks separately (if any)
if overdue_tasks > 0:
    st.warning(f"⚠️ You have **{overdue_tasks} overdue tasks**!")

# Close database connection
conn.close()
# Rest of the code remains the same...
# Logout button
if st.button("Logout"):
    st.session_state.username = None
    st.session_state.page = "login"
    st.rerun()