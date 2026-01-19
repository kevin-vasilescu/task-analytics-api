from flask import Blueprint, request, jsonify
from analytics import TaskAnalytics

analytics_bp = Blueprint('analytics', __name__)
analytics = TaskAnalytics()

@analytics_bp.route('/summary', methods=['GET'])
def get_summary():
    """Get overall task statistics"""
    try:
        summary = analytics.get_summary()
        return jsonify({
            'success': True,
            'summary': summary
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@analytics_bp.route('/completion-rate', methods=['GET'])
def get_completion_rate():
    """Calculate completion rate with metrics"""
    try:
        rate_data = analytics.get_completion_rate()
        return jsonify({
            'success': True,
            'data': rate_data
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@analytics_bp.route('/priority-distribution', methods=['GET'])
def get_priority_distribution():
    """Get task distribution by priority"""
    try:
        distribution = analytics.get_priority_distribution()
        return jsonify({
            'success': True,
            'distribution': distribution
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@analytics_bp.route('/trends', methods=['GET'])
def get_trends():
    """Analyze task creation and completion trends"""
    try:
        days = request.args.get('days', default=30, type=int)
        trends = analytics.get_trends(days=days)
        return jsonify({
            'success': True,
            'trends': trends
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@analytics_bp.route('/status-breakdown', methods=['GET'])
def get_status_breakdown():
    """Get detailed breakdown by status and priority"""
    try:
        breakdown = analytics.get_status_breakdown()
        return jsonify({
            'success': True,
            'breakdown': breakdown
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500