# Production Improvement Suggestion Collector - Mobile App

A Kivy-based mobile application for collecting and managing production improvement suggestions from factory workers. This app replaces the Telegram bot interface with a native mobile screen-based experience.

## Features

- **User Onboarding**: Department and role selection on first launch
- **Text Suggestions**: Multi-step form for detailed problem reporting
- **Voice Suggestions**: Record and transcribe voice messages via Whisper API
- **Status Tracking**: Check submission status and admin feedback
- **Offline-First**: Local storage for user data
- **Cross-Platform**: Runs on Android, iOS, and desktop

## Architecture

```
app/
├── main.py              # App entry point, ScreenManager setup
├── screens/
│   ├── login.py         # LoginScreen - initial entry point
│   ├── onboarding.py    # OnboardingScreen - department/role selection
│   ├── home.py          # HomeScreen - main navigation hub
│   ├── suggestion.py    # SuggestionScreen - multi-step text form
│   ├── voice.py         # VoiceScreen - audio recording & transcription
│   └── status.py        # StatusScreen - view suggestion status
├── services/
│   ├── api.py           # HTTP client for NestJS backend
│   └── storage.py       # Local user data persistence
└── assets/
    └── logo.png         # App logo (add your own)
```

## Screen Flow

1. **LoginScreen**: Check if user is registered
   - If yes → HomeScreen
   - If no → OnboardingScreen

2. **OnboardingScreen**: Collect department and role
   - POST `/api/users` → save userId → HomeScreen

3. **HomeScreen**: Main menu with three options:
   - Submit Text Suggestion → SuggestionScreen
   - Record Voice Suggestion → VoiceScreen
   - Check Status → StatusScreen

4. **SuggestionScreen**: 4-step form
   - Step 1: Describe the problem
   - Step 2: Location
   - Step 3: Frequency
   - Step 4: Proposed solution
   - Step 5: Review & Submit → POST `/api/suggestions`

5. **VoiceScreen**: Record audio
   - Record → Transcribe via POST `/api/voice/transcribe`
   - Submit → POST `/api/suggestions`

6. **StatusScreen**: Display latest suggestion
   - GET `/api/suggestions/latest/{userId}`
   - Shows status, category, urgency, admin comments

## Backend API Endpoints

The app communicates with a NestJS backend:

| Endpoint                           | Method | Purpose               |
| ---------------------------------- | ------ | --------------------- |
| `/api/users`                       | POST   | Register new user     |
| `/api/suggestions`                 | POST   | Submit suggestion     |
| `/api/suggestions/latest/{userId}` | GET    | Get latest suggestion |
| `/api/voice/transcribe`            | POST   | Transcribe audio file |

## Installation

### Desktop Development

```bash
# Create virtual environment
python3 -m venv kivy_venv
source kivy_venv/bin/activate  # On Windows: kivy_venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run the app
cd app
python main.py
```

### Android Build

```bash
# Install Buildozer (Linux/macOS only)
pip install buildozer

# Initialize (first time only)
buildozer init

# Build APK
buildozer -v android debug

# Deploy to connected device
buildozer android deploy run
```

### iOS Build

```bash
# Install kivy-ios (macOS only)
pip install kivy-ios

# Build
toolchain build python3 kivy

# Create Xcode project
toolchain create <app_name> <app_directory>
```

## Configuration

### Mock API Mode (No Backend Required!)

The app includes a **mock mode** for testing without a backend:

```python
# app/config.py
USE_MOCK_API = True   # Use simulated responses (default)
USE_MOCK_API = False  # Use real NestJS backend
```

### Backend URL

Update the `API_BASE_URL` in `app/config.py`:

```python
API_BASE_URL = 'http://your-nestjs-server:3000'
```

For Android testing with local backend:

- Use `http://10.0.2.2:3000` for Android emulator
- Use your machine's IP address for physical devices

## Permissions

The app requests the following Android permissions:

- **INTERNET**: API communication
- **RECORD_AUDIO**: Voice suggestion recording
- **WRITE_EXTERNAL_STORAGE**: Save audio files
- **READ_EXTERNAL_STORAGE**: Access saved audio files

## Development Notes

### Desktop Testing

Voice recording is simulated on desktop. The app will:

- Skip actual audio capture
- Use placeholder transcription text
- Still send requests to the backend

### Android-Specific Features

Voice recording uses Android's MediaRecorder API via Pyjnius:

- Requires `RECORD_AUDIO` permission
- Saves to `.wav` format
- Automatically requests permissions at runtime

### Local Storage

User data is stored in `user_data.json` using Kivy's JsonStore:

- `userId`: Backend-assigned user identifier
- `department`: User's department
- `role`: User's role

## Troubleshooting

### Buildozer Errors

```bash
# Clean build cache
buildozer android clean

# Update NDK/SDK
buildozer android update
```

### Permission Denied on Android

Ensure `android.permissions` in `buildozer.spec` includes all required permissions.

### Network Errors

- Check `BASE_URL` in `api.py`
- Verify backend is running and accessible
- For Android emulator, use `10.0.2.2` instead of `localhost`

## Backend Integration

This app is designed to work with the NestJS backend from the main system design. The backend should implement:

1. **User Registration**: `POST /api/users`
   - Input: `{department, role}`
   - Output: `{userId}`

2. **Suggestion Submission**: `POST /api/suggestions`
   - Input: `{userId, rawText, location, frequency, proposedSolution}`
   - Output: `{suggestionId}`

3. **Voice Transcription**: `POST /api/voice/transcribe`
   - Input: multipart audio file
   - Output: `{text}`

4. **Status Retrieval**: `GET /api/suggestions/latest/{userId}`
   - Output: `{rawText, status: {current, comment}, processedData: {category, urgency, description}}`

## License

MIT

## Author

Evans Eburu - IRIT-RTF Sub-project IRIT 3
