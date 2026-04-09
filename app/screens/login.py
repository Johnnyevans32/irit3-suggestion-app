from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.image import Image
from services.storage import has_user_id


class LoginScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        logo = Image(
            source='assets/logo.png',
            size_hint=(0.4, 0.2),
            pos_hint={'center_x': 0.5, 'center_y': 0.7},
            allow_stretch=True
        )
        
        title = Label(
            text='Production Improvement\nSuggestion System',
            font_size='24sp',
            size_hint=(1, 0.15),
            halign='center',
            valign='middle'
        )
        title.bind(size=title.setter('text_size'))
        
        spacer = Label(size_hint=(1, 0.3))
        
        get_started_btn = Button(
            text='Get Started',
            size_hint=(0.7, 0.08),
            pos_hint={'center_x': 0.5},
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='18sp'
        )
        get_started_btn.bind(on_press=self.on_get_started)
        
        layout.add_widget(logo)
        layout.add_widget(title)
        layout.add_widget(spacer)
        layout.add_widget(get_started_btn)
        
        self.add_widget(layout)
    
    def on_get_started(self, instance):
        """Navigate to onboarding or home based on registration status."""
        if has_user_id():
            self.manager.current = 'home'
        else:
            self.manager.current = 'onboarding'
