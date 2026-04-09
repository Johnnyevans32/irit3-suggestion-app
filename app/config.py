"""
Configuration file for the Suggestion Collector app.
Update these settings based on your deployment environment.
"""

API_BASE_URL = 'http://10.0.2.2:3000'

API_TIMEOUT = 10

USE_MOCK_API = True

DEPARTMENTS = [
    'Production',
    'Logistics',
    'Quality',
    'Maintenance',
    'Safety'
]

ROLES = [
    'Operator',
    'Technician',
    'Supervisor',
    'Manager'
]

MAX_RECORDING_DURATION = 300

AUDIO_FORMAT = 'wav'

APP_VERSION = '0.1.0'

DEBUG_MODE = True
