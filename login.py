import streamlit as st
import sqlite3 as sql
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

# Function to fetch username and password from the database
def fetch_credentials():
    conn = sql.connect('hackathon.db')
    cursor = conn.cursor()
    query = "SELECT username, password FROM users"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return {row[0]: row[1] for row in rows}

# Fetch credentials from the database
credentials = fetch_credentials()

# Initialize session state for page navigation
if "page" not in st.session_state:
    st.session_state.page = "login"
if "username" not in st.session_state:
    st.session_state.username = None

# Login Page
def login_page():
    st.title("Welcome back")
    st.text('Please enter your details')

    name = st.text_input("USERNAME:", value="", key="username_input")
    password = st.text_input("PASSWORD:", type="password", value="", key="password_input")

    # Add custom CSS to center the Login button
    # st.markdown(
    #     """
    #     <style>
    #     .stButton > button {
    #         display: block;
    #         margin: 0 auto;
    #     }
    #     </style>
    #     """,
    #     unsafe_allow_html=True
    # )

    # Login button
    if st.button("Login"):
        if name in credentials and credentials[name] == password:
            st.session_state.username = name  # ✅ This is now allowed
            st.session_state.page = "main"
            st.rerun()
        else:
            st.error("Invalid username or password!")

    # Add a Sign Up hyperlink below the Login button
    st.write("Don't have an account?")
    if st.button("Sign Up", key="signup_button_link"):
        st.session_state.page = "signup"
        st.rerun()



# Render the appropriate page based on session state
if st.session_state.page == "login":
    login_page()
elif st.session_state.page == "signup":
    st.switch_page("pages/signup.py")
elif st.session_state.page == "main":
    st.switch_page("pages/main.py")  # ✅ Fix: Correct relative path