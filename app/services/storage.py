from kivy.storage.jsonstore import JsonStore
import os


STORAGE_FILE = 'user_data.json'


def get_storage():
    """Get or create the JsonStore instance for local data persistence."""
    return JsonStore(STORAGE_FILE)


def save_user_id(user_id: str) -> None:
    """
    Save user ID to local storage.
    
    Args:
        user_id: Unique user identifier from backend
    """
    store = get_storage()
    store.put('user', userId=user_id)


def get_user_id() -> str:
    """
    Retrieve user ID from local storage.
    
    Returns:
        User ID if exists, empty string otherwise
    """
    store = get_storage()
    if store.exists('user'):
        return store.get('user')['userId']
    return ''


def has_user_id() -> bool:
    """
    Check if user ID exists in local storage.
    
    Returns:
        True if user is registered, False otherwise
    """
    store = get_storage()
    return store.exists('user')


def save_user_info(user_id: str, department: str, role: str) -> None:
    """
    Save complete user information to local storage.
    
    Args:
        user_id: Unique user identifier
        department: User's department
        role: User's role
    """
    store = get_storage()
    store.put('user', userId=user_id, department=department, role=role)


def get_user_info() -> dict:
    """
    Retrieve complete user information from local storage.
    
    Returns:
        Dictionary with userId, department, and role
    """
    store = get_storage()
    if store.exists('user'):
        return store.get('user')
    return {}


def clear_user_data() -> None:
    """Clear all user data from local storage."""
    store = get_storage()
    if store.exists('user'):
        store.delete('user')
