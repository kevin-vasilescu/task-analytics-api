import pandas as pd
import sqlite3
from datetime import datetime, timedelta
from typing import Dict, List
import json

class TaskAnalytics:
    def __init__(self, db_path: str = 'tasks.db'):
        self.db_path = db_path
    
    def get_dataframe(self) -> pd.DataFrame:
        """Load tasks into a pandas DataFrame"""
        conn = sqlite3.connect(self.db_path)
        df = pd.read_sql_query('SELECT * FROM tasks', conn)
        conn.close()
        
        # Convert date columns to datetime
        if not df.empty:
            df['created_at'] = pd.to_datetime(df['created_at'])
            df['updated_at'] = pd.to_datetime(df['updated_at'])
            df['completed_at'] = pd.to_datetime(df['completed_at'])
        
        return df
    
    def get_summary(self) -> Dict:
        """Get overall task statistics"""
        df = self.get_dataframe()
        
        if df.empty:
            return {
                'total_tasks': 0,
                'completed': 0,
                'in_progress': 0,
                'pending': 0,
                'completion_rate': 0.0
            }
        
        summary = {
            'total_tasks': len(df),
            'completed': len(df[df['status'] == 'completed']),
            'in_progress': len(df[df['status'] == 'in_progress']),
            'pending': len(df[df['status'] == 'pending']),
            'completion_rate': round((len(df[df['status'] == 'completed']) / len(df)) * 100, 2)
        }
        
        return summary
    
    def get_priority_distribution(self) -> Dict:
        """Get task distribution by priority"""
        df = self.get_dataframe()
        
        if df.empty:
            return {'high': 0, 'medium': 0, 'low': 0}
        
        distribution = df['priority'].value_counts().to_dict()
        
        # Ensure all priorities are present
        for priority in ['high', 'medium', 'low']:
            if priority not in distribution:
                distribution[priority] = 0
        
        return distribution
    
    def get_completion_rate(self) -> Dict:
        """Calculate completion rate with additional metrics"""
        df = self.get_dataframe()
        
        if df.empty:
            return {
                'completion_rate': 0.0,
                'total_tasks': 0,
                'completed_tasks': 0,
                'average_completion_time_hours': 0.0
            }
        
        completed = df[df['status'] == 'completed']
        
        # Calculate average completion time
        avg_time = 0.0
        if not completed.empty and completed['completed_at'].notna().any():
            time_diffs = (completed['completed_at'] - completed['created_at']).dt.total_seconds() / 3600
            avg_time = round(time_diffs.mean(), 2)
        
        return {
            'completion_rate': round((len(completed) / len(df)) * 100, 2),
            'total_tasks': len(df),
            'completed_tasks': len(completed),
            'average_completion_time_hours': avg_time
        }
    
    def get_trends(self, days: int = 30) -> Dict:
        """Analyze task creation and completion trends"""
        df = self.get_dataframe()
        
        if df.empty:
            return {
                'period_days': days,
                'tasks_created': 0,
                'tasks_completed': 0,
                'daily_average_created': 0.0,
                'daily_average_completed': 0.0
            }
        
        cutoff_date = datetime.now() - timedelta(days=days)
        
        # Filter for recent tasks
        recent_created = df[df['created_at'] >= cutoff_date]
        recent_completed = df[(df['completed_at'] >= cutoff_date) & (df['completed_at'].notna())]
        
        return {
            'period_days': days,
            'tasks_created': len(recent_created),
            'tasks_completed': len(recent_completed),
            'daily_average_created': round(len(recent_created) / days, 2),
            'daily_average_completed': round(len(recent_completed) / days, 2),
            'trend': 'increasing' if len(recent_created) > len(recent_completed) else 'stable'
        }
    
    def get_status_breakdown(self) -> Dict:
        """Get detailed breakdown by status and priority"""
        df = self.get_dataframe()
        
        if df.empty:
            return {}
        
        breakdown = {}
        for status in df['status'].unique():
            status_df = df[df['status'] == status]
            breakdown[status] = {
                'count': len(status_df),
                'by_priority': status_df['priority'].value_counts().to_dict()
            }
        
        return breakdown