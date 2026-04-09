from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from services.api import submit_suggestion
from services.storage import get_user_id


class SuggestionScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.step = 1
        self.draft = {}
        
        self.layout = BoxLayout(orientation='vertical', padding=20, spacing=10)
        
        self.progress_label = Label(
            text='Step 1 of 4',
            size_hint=(1, 0.05),
            font_size='14sp'
        )
        
        self.label = Label(
            text='Describe the problem',
            size_hint=(1, 0.1),
            font_size='18sp',
            bold=True
        )
        
        self.text_input = TextInput(
            multiline=True,
            size_hint=(0.9, 0.3),
            pos_hint={'center_x': 0.5},
            hint_text='What is the issue?',
            font_size='16sp'
        )
        
        button_layout = BoxLayout(
            orientation='horizontal',
            size_hint=(0.9, 0.08),
            pos_hint={'center_x': 0.5},
            spacing=10
        )
        
        self.back_btn = Button(
            text='Back',
            size_hint=(0.3, 1),
            background_color=(0.7, 0.7, 0.7, 1)
        )
        self.back_btn.bind(on_press=self.on_back)
        self.back_btn.disabled = True
        
        self.next_btn = Button(
            text='Next',
            size_hint=(0.7, 1),
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='16sp'
        )
        self.next_btn.bind(on_press=self.on_next)
        
        button_layout.add_widget(self.back_btn)
        button_layout.add_widget(self.next_btn)
        
        spacer = Label(size_hint=(1, 0.1))
        
        cancel_btn = Button(
            text='Cancel',
            size_hint=(0.4, 0.06),
            pos_hint={'center_x': 0.5},
            background_color=(0.8, 0.3, 0.3, 1)
        )
        cancel_btn.bind(on_press=self.on_cancel)
        
        self.layout.add_widget(self.progress_label)
        self.layout.add_widget(self.label)
        self.layout.add_widget(self.text_input)
        self.layout.add_widget(spacer)
        self.layout.add_widget(button_layout)
        self.layout.add_widget(cancel_btn)
        
        self.add_widget(self.layout)
    
    def on_enter(self):
        """Reset form when entering screen."""
        self.step = 1
        self.draft = {}
        self.update_ui()
    
    def update_ui(self):
        """Update UI elements based on current step."""
        self.back_btn.disabled = (self.step == 1)
        
        if self.step == 1:
            self.progress_label.text = 'Step 1 of 4'
            self.label.text = 'Describe the problem'
            self.text_input.hint_text = 'What is the issue?'
            self.text_input.text = self.draft.get('rawText', '')
            self.text_input.multiline = True
            self.next_btn.text = 'Next'
        elif self.step == 2:
            self.progress_label.text = 'Step 2 of 4'
            self.label.text = 'Where does this occur?'
            self.text_input.hint_text = 'Location or station name'
            self.text_input.text = self.draft.get('location', '')
            self.text_input.multiline = False
            self.next_btn.text = 'Next'
        elif self.step == 3:
            self.progress_label.text = 'Step 3 of 4'
            self.label.text = 'How often does this happen?'
            self.text_input.hint_text = 'Daily, weekly, occasionally...'
            self.text_input.text = self.draft.get('frequency', '')
            self.text_input.multiline = False
            self.next_btn.text = 'Next'
        elif self.step == 4:
            self.progress_label.text = 'Step 4 of 4'
            self.label.text = 'Do you have a suggested fix?'
            self.text_input.hint_text = 'Optional - your proposed solution'
            self.text_input.text = self.draft.get('proposedSolution', '')
            self.text_input.multiline = True
            self.next_btn.text = 'Review'
        elif self.step == 5:
            self.progress_label.text = 'Review & Submit'
            self.label.text = 'Please review your suggestion:'
            summary = (
                f"Problem: {self.draft.get('rawText', 'N/A')}\n\n"
                f"Location: {self.draft.get('location', 'N/A')}\n\n"
                f"Frequency: {self.draft.get('frequency', 'N/A')}\n\n"
                f"Proposed Solution: {self.draft.get('proposedSolution', 'N/A')}"
            )
            self.text_input.text = summary
            self.text_input.readonly = True
            self.text_input.multiline = True
            self.next_btn.text = 'Submit'
    
    def on_next(self, instance):
        """Handle next button press."""
        if self.step == 1:
            if not self.text_input.text.strip():
                return
            self.draft['rawText'] = self.text_input.text
            self.step = 2
        elif self.step == 2:
            self.draft['location'] = self.text_input.text
            self.step = 3
        elif self.step == 3:
            self.draft['frequency'] = self.text_input.text
            self.step = 4
        elif self.step == 4:
            self.draft['proposedSolution'] = self.text_input.text
            self.step = 5
        elif self.step == 5:
            self.submit_suggestion()
            return
        
        self.update_ui()
    
    def on_back(self, instance):
        """Handle back button press."""
        if self.step > 1:
            if self.step == 2:
                self.draft['rawText'] = self.text_input.text
            elif self.step == 3:
                self.draft['location'] = self.text_input.text
            elif self.step == 4:
                self.draft['frequency'] = self.text_input.text
            elif self.step == 5:
                self.draft['proposedSolution'] = self.text_input.text
            
            self.step -= 1
            self.text_input.readonly = False
            self.update_ui()
    
    def on_cancel(self, instance):
        """Cancel and return to home screen."""
        self.step = 1
        self.draft = {}
        self.manager.current = 'home'
    
    def submit_suggestion(self):
        """Submit the suggestion to the backend."""
        user_id = get_user_id()
        if not user_id:
            return
        
        response = submit_suggestion(
            user_id,
            self.draft.get('rawText', ''),
            self.draft.get('location', ''),
            self.draft.get('frequency', ''),
            self.draft.get('proposedSolution', '')
        )
        
        self.step = 1
        self.draft = {}
        self.manager.current = 'home'
