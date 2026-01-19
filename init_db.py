import sqlite3
import os

def init_database():
    """Initialize the SQLite database with tasks table"""
    
    # Remove existing database if it exists
    if os.path.exists('tasks.db'):
        print("Removing existing database...")
        os.remove('tasks.db')
    
    # Create new database
    conn = sqlite3.connect('tasks.db')
    cursor = conn.cursor()
    
    # Create tasks table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            description TEXT,
            priority TEXT DEFAULT 'medium',
            status TEXT DEFAULT 'pending',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            completed_at TIMESTAMP
        )
    ''')
    
    # Create indexes for better query performance
    cursor.execute('CREATE INDEX idx_status ON tasks(status)')
    cursor.execute('CREATE INDEX idx_priority ON tasks(priority)')
    cursor.execute('CREATE INDEX idx_created_at ON tasks(created_at)')
    
    # Insert sample data
    sample_tasks = [
        ('Complete project documentation', 'Write comprehensive README and API documentation', 'high', 'in_progress'),
        ('Set up CI/CD pipeline', 'Configure GitHub Actions for automated testing and deployment', 'high', 'pending'),
        ('Code review for PR #123', 'Review pull request and provide feedback', 'medium', 'completed'),
        ('Update dependencies', 'Update all Python packages to latest stable versions', 'low', 'pending'),
        ('Implement user authentication', 'Add JWT-based authentication to API endpoints', 'high', 'in_progress'),
        ('Write unit tests', 'Achieve 80% code coverage with unit tests', 'medium', 'in_progress'),
        ('Database optimization', 'Add indexes and optimize slow queries', 'medium', 'pending'),
        ('Fix bug in analytics module', 'Resolve calculation error in completion rate', 'high', 'completed'),
    ]
    
    cursor.executemany('''
        INSERT INTO tasks (title, description, priority, status)
        VALUES (?, ?, ?, ?)
    ''', sample_tasks)
    
    # Mark completed tasks with completion date
    cursor.execute('''
        UPDATE tasks 
        SET completed_at = datetime('now', '-' || (id * 2) || ' days')
        WHERE status = 'completed'
    ''')
    
    conn.commit()
    print(f"Database initialized successfully with {len(sample_tasks)} sample tasks!")
    
    # Display sample data
    cursor.execute('SELECT COUNT(*) FROM tasks')
    count = cursor.fetchone()[0]
    print(f"Total tasks in database: {count}")
    
    conn.close()

if __name__ == '__main__':
    init_database()