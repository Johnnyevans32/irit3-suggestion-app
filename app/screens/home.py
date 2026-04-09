from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from services.storage import get_user_info
from services.api import get_latest_suggestion


class HomeScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        self.welcome_label = Label(
            text='Hello, Worker!',
            font_size='24sp',
            size_hint=(1, 0.1),
            bold=True
        )
        
        subtitle = Label(
            text='What would you like to do?',
            font_size='16sp',
            size_hint=(1, 0.06)
        )
        
        spacer1 = Label(size_hint=(1, 0.1))
        
        submit_text_btn = Button(
            text='Submit a Suggestion',
            size_hint=(0.75, 0.1),
            pos_hint={'center_x': 0.5},
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='16sp'
        )
        submit_text_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'suggestion'))
        
        submit_voice_btn = Button(
            text='Record Voice Suggestion',
            size_hint=(0.75, 0.1),
            pos_hint={'center_x': 0.5},
            background_color=(0.3, 0.7, 0.4, 1),
            font_size='16sp'
        )
        submit_voice_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'voice'))
        
        check_status_btn = Button(
            text='Check My Suggestion Status',
            size_hint=(0.75, 0.1),
            pos_hint={'center_x': 0.5},
            background_color=(0.9, 0.6, 0.2, 1),
            font_size='16sp'
        )
        check_status_btn.bind(on_press=self.check_status)
        
        spacer2 = Label(size_hint=(1, 0.2))
        
        layout.add_widget(self.welcome_label)
        layout.add_widget(subtitle)
        layout.add_widget(spacer1)
        layout.add_widget(submit_text_btn)
        layout.add_widget(submit_voice_btn)
        layout.add_widget(check_status_btn)
        layout.add_widget(spacer2)
        
        self.add_widget(layout)
    
    def on_enter(self):
        """Update welcome message when screen is entered."""
        user_info = get_user_info()
        if user_info:
            department = user_info.get('department', '')
            role = user_info.get('role', '')
            self.welcome_label.text = f'Hello, {role}!'
    
    def check_status(self, instance):
        """Fetch latest suggestion and navigate to status screen."""
        user_info = get_user_info()
        if not user_info:
            return
        
        user_id = user_info.get('userId', '')
        suggestion_data = get_latest_suggestion(user_id)
        
        status_screen = self.manager.get_screen('status')
        status_screen.load_suggestion(suggestion_data)
        
        self.manager.current = 'status'
