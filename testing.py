import sqlite3

DATABASE_FILE = 'hackathon.db'

# Connect to SQLite database (or create it if it doesn't exist)
conn = sqlite3.connect(DATABASE_FILE)
cursor = conn.cursor()
addData = '''
INSERT INTO tasks (username, task_description, task_deadline, category, priority, status)
VALUES
('Amitej', 'Finalize annual business strategy', '2025-02-16', 'Work', 'high', 'completed'),
('Amitej', 'Complete financial audit review', '2025-02-18', 'Work', 'high', 'completed'),
('Amitej', 'Deliver keynote presentation', '2025-02-20', 'Professional', 'high', 'completed'),
('Amitej', 'Negotiate new vendor contracts', '2025-02-22', 'Work', 'high', 'completed'),
('Amitej', 'Develop software architecture plan', '2025-02-24', 'Work', 'high', 'completed'),
('Amitej', 'Launch marketing campaign', '2025-02-26', 'Work', 'high', 'completed'),
('Amitej', 'Optimize company operations workflow', '2025-02-28', 'Work', 'high', 'completed'),
('Amitej', 'Close major client deal', '2025-03-01', 'Professional', 'high', 'completed'),
('Amitej', 'Lead executive board meeting', '2025-03-03', 'Work', 'high', 'completed'),
('Amitej', 'Complete industry research report', '2025-03-05', 'Work', 'high', 'completed'),
('Amitej', 'Secure investment funding', '2025-03-07', 'Professional', 'high', 'completed'),
('Amitej', 'Overhaul cybersecurity protocols', '2025-03-09', 'Work', 'high', 'completed'),
('Amitej', 'Train new leadership team', '2025-03-11', 'Work', 'high', 'completed'),
('Amitej', 'Develop crisis management strategy', '2025-03-13', 'Work', 'high', 'completed'),
('Amitej', 'Publish technical whitepaper', '2025-03-15', 'Professional', 'high', 'completed');
'''
cursor.execute(addData)

# Commit the changes and close the connection
conn.commit()
conn.close()