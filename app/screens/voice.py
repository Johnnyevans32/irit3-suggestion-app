from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.clock import Clock
from services.api import transcribe_voice, submit_suggestion
from services.storage import get_user_id
import os
import tempfile


try:
    from android.permissions import request_permissions, Permission
    ANDROID = True
except ImportError:
    ANDROID = False


AUDIO_PATH = os.path.join(tempfile.gettempdir(), 'voice_suggestion.wav')


class VoiceScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.recording = False
        self.recorder = None
        self.record_duration = 0
        
        if ANDROID:
            request_permissions([Permission.RECORD_AUDIO])
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        title = Label(
            text='Voice Suggestion',
            font_size='22sp',
            size_hint=(1, 0.1),
            bold=True
        )
        
        instruction = Label(
            text='Press and hold Record to capture your suggestion',
            size_hint=(1, 0.08),
            font_size='14sp'
        )
        
        spacer1 = Label(size_hint=(1, 0.15))
        
        self.status_label = Label(
            text='Ready to record',
            size_hint=(0.8, 0.1),
            pos_hint={'center_x': 0.5},
            font_size='16sp',
            color=(0.5, 0.5, 0.5, 1)
        )
        
        self.record_btn = Button(
            text='🎤 Record',
            size_hint=(0.5, 0.15),
            pos_hint={'center_x': 0.5},
            background_color=(0.9, 0.3, 0.3, 1),
            font_size='20sp'
        )
        self.record_btn.bind(on_press=self.start_recording)
        self.record_btn.bind(on_release=self.stop_recording)
        
        self.duration_label = Label(
            text='0:00',
            size_hint=(0.8, 0.08),
            pos_hint={'center_x': 0.5},
            font_size='18sp'
        )
        
        spacer2 = Label(size_hint=(1, 0.1))
        
        self.submit_btn = Button(
            text='Submit Voice Suggestion',
            size_hint=(0.65, 0.09),
            pos_hint={'center_x': 0.5},
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='16sp',
            disabled=True
        )
        self.submit_btn.bind(on_press=self.submit_voice)
        
        cancel_btn = Button(
            text='Cancel',
            size_hint=(0.4, 0.07),
            pos_hint={'center_x': 0.5},
            background_color=(0.7, 0.7, 0.7, 1)
        )
        cancel_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'home'))
        
        layout.add_widget(title)
        layout.add_widget(instruction)
        layout.add_widget(spacer1)
        layout.add_widget(self.status_label)
        layout.add_widget(self.record_btn)
        layout.add_widget(self.duration_label)
        layout.add_widget(spacer2)
        layout.add_widget(self.submit_btn)
        layout.add_widget(cancel_btn)
        
        self.add_widget(layout)
    
    def on_enter(self):
        """Reset state when entering screen."""
        self.recording = False
        self.record_duration = 0
        self.status_label.text = 'Ready to record'
        self.status_label.color = (0.5, 0.5, 0.5, 1)
        self.duration_label.text = '0:00'
        self.submit_btn.disabled = True
        self.record_btn.text = '🎤 Record'
        self.record_btn.background_color = (0.9, 0.3, 0.3, 1)
    
    def start_recording(self, instance):
        """Start audio recording."""
        if self.recording:
            return
        
        self.recording = True
        self.record_duration = 0
        self.status_label.text = 'Recording...'
        self.status_label.color = (1, 0, 0, 1)
        self.record_btn.text = '⏹ Stop'
        self.record_btn.background_color = (0.3, 0.3, 0.3, 1)
        
        Clock.schedule_interval(self.update_duration, 1)
        
        if ANDROID:
            try:
                from jnius import autoclass
                MediaRecorder = autoclass('android.media.MediaRecorder')
                self.recorder = MediaRecorder()
                self.recorder.setAudioSource(MediaRecorder.AudioSource.MIC)
                self.recorder.setOutputFormat(MediaRecorder.OutputFormat.THREE_GPP)
                self.recorder.setAudioEncoder(MediaRecorder.AudioEncoder.AMR_NB)
                self.recorder.setOutputFile(AUDIO_PATH)
                self.recorder.prepare()
                self.recorder.start()
            except Exception as e:
                print(f"Android recording error: {e}")
                self.status_label.text = f'Recording error: {str(e)}'
                self.recording = False
        else:
            print(f"Desktop mode: simulating recording to {AUDIO_PATH}")
    
    def stop_recording(self, instance):
        """Stop audio recording."""
        if not self.recording:
            return
        
        self.recording = False
        Clock.unschedule(self.update_duration)
        
        if ANDROID and self.recorder:
            try:
                self.recorder.stop()
                self.recorder.release()
                self.recorder = None
            except Exception as e:
                print(f"Error stopping recording: {e}")
        
        self.status_label.text = 'Recording saved. Ready to submit.'
        self.status_label.color = (0, 0.7, 0, 1)
        self.record_btn.text = '🎤 Record Again'
        self.record_btn.background_color = (0.9, 0.3, 0.3, 1)
        self.submit_btn.disabled = False
    
    def update_duration(self, dt):
        """Update recording duration display."""
        self.record_duration += 1
        minutes = self.record_duration // 60
        seconds = self.record_duration % 60
        self.duration_label.text = f'{minutes}:{seconds:02d}'
    
    def submit_voice(self, instance):
        """Transcribe and submit voice suggestion."""
        if not os.path.exists(AUDIO_PATH) and ANDROID:
            self.status_label.text = 'No recording found. Please record first.'
            self.status_label.color = (1, 0, 0, 1)
            return
        
        self.status_label.text = 'Transcribing...'
        self.status_label.color = (0, 0, 1, 1)
        self.submit_btn.disabled = True
        
        if not ANDROID:
            self.status_label.text = 'Desktop mode: transcription skipped'
            transcription = "This is a simulated voice transcription for desktop testing."
        else:
            transcription = transcribe_voice(AUDIO_PATH)
        
        if not transcription:
            self.status_label.text = 'Transcription failed. Please try again.'
            self.status_label.color = (1, 0, 0, 1)
            self.submit_btn.disabled = False
            return
        
        user_id = get_user_id()
        if not user_id:
            self.status_label.text = 'User not found. Please restart app.'
            self.status_label.color = (1, 0, 0, 1)
            return
        
        self.status_label.text = 'Submitting...'
        response = submit_suggestion(user_id, transcription, '', '', '')
        
        if 'error' in response:
            self.status_label.text = f'Error: {response["error"]}'
            self.status_label.color = (1, 0, 0, 1)
            self.submit_btn.disabled = False
        else:
            self.status_label.text = 'Submitted successfully!'
            self.status_label.color = (0, 0.7, 0, 1)
            Clock.schedule_once(lambda dt: setattr(self.manager, 'current', 'home'), 1.5)
