import sqlite3

def init_preferences_db():
    conn = sqlite3.connect('starmind.db')
    c = conn.cursor()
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
    conn.commit()
    conn.close()