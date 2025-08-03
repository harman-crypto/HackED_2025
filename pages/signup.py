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
# Function to add new user to the database
def add_details(username, email, password):
    conn = sql.connect("hackathon.db")
    cursor = conn.cursor()
    try:
        cursor.execute('INSERT INTO users (username, email, password) VALUES (?, ?, ?)',
                       (username, email, password))
        conn.commit()
        st.success("You have successfully signed up!")
    except sql.IntegrityError:
        st.error("Username already exists. Please choose a different one.")
    conn.close()

# Function to validate password
def valid_password(password):
    if len(password) < 6:
        return 'Password must contain at least 6 characters.'
    if not any(char.isupper() for char in password):
        return 'Password must contain at least one uppercase character.'
    if not any(char.isdigit() for char in password):
        return 'Password must contain at least one digit.'
    if not any(char.islower() for char in password):
        return 'Password must contain at least one lowercase character.'
    return None

# Add custom CSS for the background image
st.markdown(
    """
    <style>
    .stApp {
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    .stApp::before {
        content: "";
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: rgba(0, 0, 0, 0.5); /* Semi-transparent black overlay */
        z-index: -1;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.title('Sign up')
username = st.text_input('Enter your username')
email = st.text_input('Enter your email address')
password = st.text_input('Enter your Password', type='password')
st.write('**Password must be at least 6 characters long, include an uppercase letter, a lowercase letter and a number.**')
confirm = st.text_input('Confirm your Password', type='password')

if st.button('Sign Up'):
    error_message = valid_password(password)
    if error_message:
        st.error(error_message)
    elif password != confirm:
        st.error("Passwords do not match.")
    else:
        add_details(username, email, password)
        st.session_state.page = "login"
        st.switch_page("login.py")
        st.rerun()


# Add a link to go back to the Login page
st.write("Already have an account?")
if st.button("Log in", key="login_button_link"):
    st.session_state.page = "login"
    st.switch_page("login.py")

