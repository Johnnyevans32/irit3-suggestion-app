import requests
from typing import Dict, Any
import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
from config import API_BASE_URL, API_TIMEOUT, USE_MOCK_API

if USE_MOCK_API:
    from services.mock_data import (
        mock_register_user,
        mock_submit_suggestion,
        mock_transcribe_voice,
        mock_get_latest_suggestion
    )
    print("🔧 MOCK API MODE ENABLED - Using simulated backend responses")

BASE_URL = API_BASE_URL


def register_user(department: str, role: str) -> Dict[str, Any]:
    """
    Register a new user with department and role.
    
    Args:
        department: User's department
        role: User's role in the factory
        
    Returns:
        Response containing userId
    """
    if USE_MOCK_API:
        return mock_register_user(department, role)
    
    try:
        res = requests.post(
            f'{BASE_URL}/api/users',
            json={'department': department, 'role': role},
            timeout=API_TIMEOUT
        )
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        print(f"Error registering user: {e}")
        return {'error': str(e)}


def submit_suggestion(
    user_id: str,
    raw_text: str,
    location: str = '',
    frequency: str = '',
    proposed_solution: str = ''
) -> Dict[str, Any]:
    """
    Submit a new suggestion to the backend.
    
    Args:
        user_id: User's unique identifier
        raw_text: Main problem description
        location: Where the problem occurs
        frequency: How often it happens
        proposed_solution: Suggested fix
        
    Returns:
        Response containing suggestionId
    """
    if USE_MOCK_API:
        return mock_submit_suggestion(user_id, raw_text, location, frequency, proposed_solution)
    
    try:
        res = requests.post(
            f'{BASE_URL}/api/suggestions',
            json={
                'userId': user_id,
                'rawText': raw_text,
                'location': location,
                'frequency': frequency,
                'proposedSolution': proposed_solution,
            },
            timeout=API_TIMEOUT
        )
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        print(f"Error submitting suggestion: {e}")
        return {'error': str(e)}


def transcribe_voice(audio_path: str) -> str:
    """
    Send audio file to backend for transcription via Whisper.
    
    Args:
        audio_path: Path to the audio file
        
    Returns:
        Transcribed text
    """
    if USE_MOCK_API:
        return mock_transcribe_voice(audio_path)
    
    try:
        with open(audio_path, 'rb') as f:
            res = requests.post(
                f'{BASE_URL}/api/voice/transcribe',
                files={'file': f},
                timeout=30
            )
        res.raise_for_status()
        return res.json().get('text', '')
    except requests.exceptions.RequestException as e:
        print(f"Error transcribing voice: {e}")
        return ''
    except FileNotFoundError:
        print(f"Audio file not found: {audio_path}")
        return ''


def get_latest_suggestion(user_id: str) -> Dict[str, Any]:
    """
    Retrieve the user's most recent suggestion with its status.
    
    Args:
        user_id: User's unique identifier
        
    Returns:
        Suggestion data including status and admin comments
    """
    if USE_MOCK_API:
        return mock_get_latest_suggestion(user_id)
    
    try:
        res = requests.get(
            f'{BASE_URL}/api/suggestions/latest/{user_id}',
            timeout=API_TIMEOUT
        )
        res.raise_for_status()
        return res.json()
    except requests.exceptions.RequestException as e:
        print(f"Error fetching suggestion: {e}")
        return {'error': str(e)}
