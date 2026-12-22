"""
preferences are:

- Username
- Assistant Name
- Assistant Personality
- model (used to answer questions)
"""

import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent / "starmind.db"

def init_preferences_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    # create preferences
    c.execute('''
        CREATE TABLE IF NOT EXISTS preferences (
            id INTEGER PRIMARY KEY CHECK (id = 1),
            username TEXT NOT NULL DEFAULT 'User',
            assistant_name TEXT NOT NULL DEFAULT 'Star Mind',
            assistant_personality TEXT NOT NULL DEFAULT 'Friendly and helpful',
            model TEXT NOT NULL DEFAULT 'qwen2.5'
        );
    ''')
    c.execute('''
        INSERT OR IGNORE INTO preferences (id) VALUES (1);
    ''')
    # create conversation history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS conversations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT DEFAULT 'New Conversation',
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            );
    ''')


    # create chat history table
    c.execute('''
        CREATE TABLE IF NOT EXISTS chat_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            conversation_id INTEGER NOT NULL,
            user_message TEXT NOT NULL,
            assistant_response TEXT NOT NULL,
            timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (conversation_id) REFERENCES conversations(id) 
        );
    ''')

    conn.commit()
    conn.close()

def get_preferences():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('SELECT username, assistant_name, assistant_personality, model FROM preferences WHERE id = 1;')
    row = c.fetchone()
    conn.close()
    if row:
        return {
            'username': row[0],
            'assistant_name': row[1],
            'assistant_personality': row[2],
            'model': row[3]
        }
    else:
        return None

def update_preferences(username, assistant_name, assistant_personality, model):
    # check if the old preferences are the same as the new ones, if so, do not update
    old_preferences = get_preferences()
    if (old_preferences['username'] == username and
        old_preferences['assistant_name'] == assistant_name and
        old_preferences['assistant_personality'] == assistant_personality and
        old_preferences['model'] == model):
        return  "Preferences are updated successfully" # just lie
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        UPDATE preferences
        SET username = ?, assistant_name = ?, assistant_personality = ?, model = ?
        WHERE id = 1;
    ''', (username, assistant_name, assistant_personality, model))
    conn.commit()
    conn.close()
    return "Preferences updated successfully"



def create_new_conversation(title='New Conversation'):
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('INSERT INTO conversations (title) VALUES (?)', (title,))
    conversation_id = c.lastrowid
    conn.commit()
    conn.close()
    return conversation_id

def save_message(conversation_id, user_message, assistant_response):
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")  # Enable foreign key support
    
    conn.execute('''
        INSERT INTO chat_history
        (conversation_id, user_message, assistant_response)
        VALUES (?, ?, ?)
    ''', (conversation_id, user_message, assistant_response))

    conn.commit()
    conn.close()

def get_all_conversations():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    rows = conn.execute('''
        SELECT * FROM conversations
        ORDER BY id DESC
    ''').fetchall()

    conn.close()
    return [dict(row) for row in rows]

def get_conversation(conversation_id):
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row

    conversation = conn.execute('''
        SELECT * FROM conversations WHERE id = ?
    ''', (conversation_id,)).fetchone()

    messages = conn.execute('''
        SELECT * FROM chat_history WHERE conversation_id = ? ORDER BY id ASC
    ''', (conversation_id,)).fetchall()

    conn.close()

    return {
        'conversation': dict(conversation) if conversation else None,
        'messages': [dict(message) for message in messages]
    }
