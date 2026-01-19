from flask import Blueprint, request, jsonify
from models import Task, TaskDB
from datetime import datetime

tasks_bp = Blueprint('tasks', __name__)
db = TaskDB()

@tasks_bp.route('', methods=['GET'])
def get_tasks():
    """Retrieve all tasks"""
    try:
        tasks = db.get_all()
        return jsonify({
            'success': True,
            'count': len(tasks),
            'tasks': [task.to_dict() for task in tasks]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@tasks_bp.route('/<int:task_id>', methods=['GET'])
def get_task(task_id):
    """Retrieve a specific task"""
    try:
        task = db.get_by_id(task_id)
        if task:
            return jsonify({'success': True, 'task': task.to_dict()}), 200
        return jsonify({'success': False, 'error': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@tasks_bp.route('', methods=['POST'])
def create_task():
    """Create a new task"""
    try:
        data = request.get_json()
        
        # Validation
        if not data.get('title'):
            return jsonify({'success': False, 'error': 'Title is required'}), 400
        
        # Validate priority
        priority = data.get('priority', 'medium').lower()
        if priority not in ['low', 'medium', 'high']:
            return jsonify({'success': False, 'error': 'Invalid priority level'}), 400
        
        # Validate status
        status = data.get('status', 'pending').lower()
        if status not in ['pending', 'in_progress', 'completed']:
            return jsonify({'success': False, 'error': 'Invalid status'}), 400
        
        task = Task(
            title=data['title'],
            description=data.get('description', ''),
            priority=priority,
            status=status
        )
        
        task_id = db.create(task)
        task.id = task_id
        
        return jsonify({
            'success': True,
            'message': 'Task created successfully',
            'task': task.to_dict()
        }), 201
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@tasks_bp.route('/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    """Update an existing task"""
    try:
        data = request.get_json()
        
        # Check if task exists
        if not db.get_by_id(task_id):
            return jsonify({'success': False, 'error': 'Task not found'}), 404
        
        # Validate updates
        updates = {}
        if 'title' in data:
            updates['title'] = data['title']
        if 'description' in data:
            updates['description'] = data['description']
        if 'priority' in data:
            if data['priority'] not in ['low', 'medium', 'high']:
                return jsonify({'success': False, 'error': 'Invalid priority'}), 400
            updates['priority'] = data['priority']
        if 'status' in data:
            if data['status'] not in ['pending', 'in_progress', 'completed']:
                return jsonify({'success': False, 'error': 'Invalid status'}), 400
            updates['status'] = data['status']
        
        db.update(task_id, updates)
        updated_task = db.get_by_id(task_id)
        
        return jsonify({
            'success': True,
            'message': 'Task updated successfully',
            'task': updated_task.to_dict()
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@tasks_bp.route('/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    """Delete a task"""
    try:
        if db.delete(task_id):
            return jsonify({
                'success': True,
                'message': 'Task deleted successfully'
            }), 200
        return jsonify({'success': False, 'error': 'Task not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500