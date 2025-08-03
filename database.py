import sqlite3

# Database file (it will be created if it doesn't exist)
DATABASE_FILE = 'hackathon.db'

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect(DATABASE_FILE)
cursor = conn.cursor()

# SQL query to create the 'users' table
create_users_table_query = """
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    email TEXT UNIQUE NOT NULL
);
"""

# SQL query to create the 'tasks' table
create_tasks_table_query = """
CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    task_description TEXT NOT NULL,
    task_deadline DATE NOT NULL,
    category TEXT,
    priority TEXT CHECK(priority IN ('low', 'mid', 'high')) NOT NULL,
    status TEXT CHECK(status IN ('due', 'completed')) NOT NULL,
    done_on DATE DEFAULT NULL,
    FOREIGN KEY (username) REFERENCES users(username)
);
"""

# Execute the queries to create the tables
cursor.execute(create_users_table_query)
cursor.execute(create_tasks_table_query)

# Commit the changes and close the connection
conn.commit()
conn.close()

print(f"Database '{DATABASE_FILE}' and tables 'users' and 'tasks' created successfully!")