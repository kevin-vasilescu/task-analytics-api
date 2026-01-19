# Task Analytics API

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.0+-green.svg)](https://flask.palletsprojects.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A robust RESTful Task Management API with built-in analytics dashboard and data visualization capabilities. This project demonstrates full-stack development skills, API design patterns, and data analysis integration.

## Features

- **RESTful API**: Complete CRUD operations for task management
- **Data Analytics**: Built-in analytics engine for task completion trends
- **SQLite Database**: Lightweight, file-based database for easy deployment
- **Data Visualization**: Generate charts and statistics from task data
- **Priority Management**: Categorize tasks by priority levels
- **Status Tracking**: Monitor task progress from creation to completion
- **Analytics Dashboard**: View productivity metrics and insights

## Tech Stack

- **Backend**: Python 3.8+, Flask
- **Database**: SQLite3
- **Data Processing**: Pandas
- **Visualization**: Matplotlib
- **API Design**: RESTful principles

## Installation

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Setup

1. Clone the repository:
```bash
git clone https://github.com/kevin-vasilescu/task-analytics-api.git
cd task-analytics-api
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Initialize the database:
```bash
python init_db.py
```

5. Run the application:
```bash
python app.py
```

The API will be available at `http://localhost:5000`

## API Endpoints

### Tasks

- `GET /api/tasks` - Retrieve all tasks
- `GET /api/tasks/<id>` - Retrieve a specific task
- `POST /api/tasks` - Create a new task
- `PUT /api/tasks/<id>` - Update an existing task
- `DELETE /api/tasks/<id>` - Delete a task

### Analytics

- `GET /api/analytics/summary` - Get overall task statistics
- `GET /api/analytics/completion-rate` - Calculate completion rate
- `GET /api/analytics/priority-distribution` - Get task distribution by priority
- `GET /api/analytics/trends` - Analyze task creation and completion trends

## Usage Examples

### Create a Task

```bash
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Complete project documentation",
    "description": "Write comprehensive README and API docs",
    "priority": "high",
    "status": "in_progress"
  }'
```

### Get Analytics Summary

```bash
curl http://localhost:5000/api/analytics/summary
```

## Project Structure

```
task-analytics-api/
│
├── app.py                 # Main Flask application
├── init_db.py            # Database initialization script
├── requirements.txt      # Python dependencies
├── models.py             # Database models
├── analytics.py          # Analytics engine
├── routes/
│   ├── tasks.py         # Task API routes
│   └── analytics.py     # Analytics API routes
└── README.md            # Project documentation
```

## Analytics Features

The analytics module provides:

- **Completion Rate**: Percentage of completed tasks
- **Priority Distribution**: Breakdown of tasks by priority level
- **Trend Analysis**: Task creation and completion patterns over time
- **Productivity Metrics**: Average task completion time

## Database Schema

**Tasks Table**:
- `id` (INTEGER): Primary key
- `title` (TEXT): Task title
- `description` (TEXT): Detailed description
- `priority` (TEXT): Priority level (low, medium, high)
- `status` (TEXT): Current status (pending, in_progress, completed)
- `created_at` (TIMESTAMP): Creation timestamp
- `updated_at` (TIMESTAMP): Last update timestamp
- `completed_at` (TIMESTAMP): Completion timestamp

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Author

**Kevin Vasilescu**
- GitHub: [@kevin-vasilescu](https://github.com/kevin-vasilescu)
- LinkedIn: [Connect with me](https://www.linkedin.com/in/kevin-vasilescu)

## Acknowledgments

- Flask documentation for API design patterns
- Pandas for powerful data manipulation capabilities
- The Python community for excellent libraries and tools