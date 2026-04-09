from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.spinner import Spinner
from services.api import register_user
from services.storage import save_user_info


class OnboardingScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        title = Label(
            text='Welcome! Tell us about yourself',
            font_size='20sp',
            size_hint=(1, 0.1),
            bold=True
        )
        
        dept_label = Label(
            text='Select your department:',
            size_hint=(0.8, 0.06),
            pos_hint={'center_x': 0.5}
        )
        
        self.department_spinner = Spinner(
            text='Choose Department',
            values=['Production', 'Logistics', 'Quality', 'Maintenance', 'Safety'],
            size_hint=(0.8, 0.08),
            pos_hint={'center_x': 0.5}
        )
        
        role_label = Label(
            text='Select your role:',
            size_hint=(0.8, 0.06),
            pos_hint={'center_x': 0.5}
        )
        
        self.role_spinner = Spinner(
            text='Choose Role',
            values=['Operator', 'Technician', 'Supervisor', 'Manager'],
            size_hint=(0.8, 0.08),
            pos_hint={'center_x': 0.5}
        )
        
        spacer = Label(size_hint=(1, 0.2))
        
        self.status_label = Label(
            text='',
            size_hint=(1, 0.06),
            color=(1, 0, 0, 1)
        )
        
        continue_btn = Button(
            text='Continue',
            size_hint=(0.7, 0.08),
            pos_hint={'center_x': 0.5},
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='18sp'
        )
        continue_btn.bind(on_press=self.on_continue)
        
        layout.add_widget(title)
        layout.add_widget(dept_label)
        layout.add_widget(self.department_spinner)
        layout.add_widget(role_label)
        layout.add_widget(self.role_spinner)
        layout.add_widget(spacer)
        layout.add_widget(self.status_label)
        layout.add_widget(continue_btn)
        
        self.add_widget(layout)
    
    def on_continue(self, instance):
        """Register user and navigate to home screen."""
        department = self.department_spinner.text
        role = self.role_spinner.text
        
        if department == 'Choose Department' or role == 'Choose Role':
            self.status_label.text = 'Please select both department and role'
            return
        
        self.status_label.text = 'Registering...'
        self.status_label.color = (0, 0, 1, 1)
        
        response = register_user(department, role)
        
        if 'error' in response:
            self.status_label.text = f'Error: {response["error"]}'
            self.status_label.color = (1, 0, 0, 1)
        elif 'userId' in response:
            save_user_info(response['userId'], department, role)
            self.manager.current = 'home'
        else:
            self.status_label.text = 'Unexpected response from server'
            self.status_label.color = (1, 0, 0, 1)
