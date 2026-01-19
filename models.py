import sqlite3
from datetime import datetime
from typing import Optional, List, Dict
import json

class Task:
    def __init__(self, task_id: Optional[int] = None, title: str = '', 
                 description: str = '', priority: str = 'medium', 
                 status: str = 'pending', created_at: Optional[str] = None,
                 updated_at: Optional[str] = None, completed_at: Optional[str] = None):
        self.id = task_id
        self.title = title
        self.description = description
        self.priority = priority
        self.status = status
        self.created_at = created_at or datetime.now().isoformat()
        self.updated_at = updated_at or datetime.now().isoformat()
        self.completed_at = completed_at
    
    def to_dict(self) -> Dict:
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description,
            'priority': self.priority,
            'status': self.status,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'completed_at': self.completed_at
        }

class TaskDB:
    def __init__(self, db_path: str = 'tasks.db'):
        self.db_path = db_path
    
    def get_connection(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        return conn
    
    def create(self, task: Task) -> int:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO tasks (title, description, priority, status, created_at, updated_at)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (task.title, task.description, task.priority, task.status, 
              task.created_at, task.updated_at))
        conn.commit()
        task_id = cursor.lastrowid
        conn.close()
        return task_id
    
    def get_all(self) -> List[Task]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks ORDER BY created_at DESC')
        rows = cursor.fetchall()
        conn.close()
        
        tasks = []
        for row in rows:
            task = Task(
                task_id=row['id'],
                title=row['title'],
                description=row['description'],
                priority=row['priority'],
                status=row['status'],
                created_at=row['created_at'],
                updated_at=row['updated_at'],
                completed_at=row['completed_at']
            )
            tasks.append(task)
        return tasks
    
    def get_by_id(self, task_id: int) -> Optional[Task]:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM tasks WHERE id = ?', (task_id,))
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return Task(
                task_id=row['id'],
                title=row['title'],
                description=row['description'],
                priority=row['priority'],
                status=row['status'],
                created_at=row['created_at'],
                updated_at=row['updated_at'],
                completed_at=row['completed_at']
            )
        return None
    
    def update(self, task_id: int, updates: Dict) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        
        # Build update query dynamically
        updates['updated_at'] = datetime.now().isoformat()
        
        # If status changed to completed, set completed_at
        if updates.get('status') == 'completed' and 'completed_at' not in updates:
            updates['completed_at'] = datetime.now().isoformat()
        
        fields = ', '.join([f'{key} = ?' for key in updates.keys()])
        values = list(updates.values()) + [task_id]
        
        cursor.execute(f'UPDATE tasks SET {fields} WHERE id = ?', values)
        conn.commit()
        affected = cursor.rowcount
        conn.close()
        
        return affected > 0
    
    def delete(self, task_id: int) -> bool:
        conn = self.get_connection()
        cursor = conn.cursor()
        cursor.execute('DELETE FROM tasks WHERE id = ?', (task_id,))
        conn.commit()
        affected = cursor.rowcount
        conn.close()
        
        return affected > 0