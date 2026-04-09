"""
Mock API responses for testing without backend.
Set USE_MOCK_API = True in config.py to enable.
"""

import time
import random
from typing import Dict, Any


_mock_users = {}
_mock_suggestions = {}
_suggestion_counter = 1000


def mock_register_user(department: str, role: str) -> Dict[str, Any]:
    """Mock user registration."""
    time.sleep(0.5)
    
    user_id = f"mock_user_{len(_mock_users) + 1}"
    
    _mock_users[user_id] = {
        'userId': user_id,
        'department': department,
        'role': role,
        'createdAt': time.strftime('%Y-%m-%dT%H:%M:%S.000Z')
    }
    
    return _mock_users[user_id]


def mock_submit_suggestion(
    user_id: str,
    raw_text: str,
    location: str = '',
    frequency: str = '',
    proposed_solution: str = ''
) -> Dict[str, Any]:
    """Mock suggestion submission with LLM-processed data."""
    global _suggestion_counter
    time.sleep(1.0)
    
    suggestion_id = f"mock_suggestion_{_suggestion_counter}"
    _suggestion_counter += 1
    
    categories = ['Production', 'Logistics', 'Quality', 'Maintenance', 'Safety']
    urgencies = ['low', 'medium', 'high']
    
    category = random.choice(categories)
    urgency = random.choice(urgencies)
    
    description = raw_text[:100] + '...' if len(raw_text) > 100 else raw_text
    
    suggestion = {
        'suggestionId': suggestion_id,
        'userId': user_id,
        'rawText': raw_text,
        'status': {
            'current': 'submitted',
            'reviewedBy': None,
            'comment': None
        },
        'processedData': {
            'category': category,
            'urgency': urgency,
            'description': description,
            'location': location or 'Not specified',
            'proposedSolution': proposed_solution or 'No solution provided'
        },
        'createdAt': time.strftime('%Y-%m-%dT%H:%M:%S.000Z'),
        'updatedAt': time.strftime('%Y-%m-%dT%H:%M:%S.000Z')
    }
    
    if user_id not in _mock_suggestions:
        _mock_suggestions[user_id] = []
    _mock_suggestions[user_id].append(suggestion)
    
    return suggestion


def mock_transcribe_voice(audio_path: str) -> str:
    """Mock voice transcription."""
    time.sleep(2.0)
    
    mock_transcriptions = [
        "The conveyor belt at station 3 frequently jams, causing production delays. This happens about three to four times per day. I suggest installing a sensor to detect jams early and adding a regular lubrication schedule.",
        "There's a safety issue with the forklift charging area. The cables are exposed and could be a tripping hazard. We should install cable covers and add warning signs.",
        "The quality control station needs better lighting. It's difficult to spot defects in the current lighting conditions. I recommend installing LED task lights.",
        "We're running out of storage space in the warehouse. Suggest implementing a vertical storage system to maximize space utilization.",
        "The break room coffee machine breaks down frequently. We should either repair it properly or replace it with a more reliable model."
    ]
    
    return random.choice(mock_transcriptions)


def mock_get_latest_suggestion(user_id: str) -> Dict[str, Any]:
    """Mock getting latest suggestion with various statuses."""
    time.sleep(0.5)
    
    if user_id not in _mock_suggestions or not _mock_suggestions[user_id]:
        return {
            'message': 'No suggestions found for this user'
        }
    
    suggestion = _mock_suggestions[user_id][-1].copy()
    
    statuses = ['submitted', 'reviewed', 'implemented']
    suggestion['status']['current'] = random.choice(statuses)
    
    if suggestion['status']['current'] == 'reviewed':
        suggestion['status']['reviewedBy'] = 'Manager Smith'
        suggestion['status']['comment'] = 'Good catch! We will look into this issue this week.'
    elif suggestion['status']['current'] == 'implemented':
        suggestion['status']['reviewedBy'] = 'Manager Johnson'
        suggestion['status']['comment'] = 'Implemented! Thank you for the suggestion. This has improved our efficiency.'
    
    return suggestion


def reset_mock_data():
    """Reset all mock data (useful for testing)."""
    global _mock_users, _mock_suggestions, _suggestion_counter
    _mock_users = {}
    _mock_suggestions = {}
    _suggestion_counter = 1000
