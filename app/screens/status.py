from kivy.uix.screenmanager import Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.scrollview import ScrollView


class StatusScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        
        layout = BoxLayout(orientation='vertical', padding=20, spacing=15)
        
        title = Label(
            text='Your Latest Suggestion',
            font_size='22sp',
            size_hint=(1, 0.08),
            bold=True
        )
        
        scroll = ScrollView(size_hint=(1, 0.7))
        self.content_layout = BoxLayout(
            orientation='vertical',
            padding=10,
            spacing=10,
            size_hint_y=None
        )
        self.content_layout.bind(minimum_height=self.content_layout.setter('height'))
        
        self.description_label = Label(
            text='No suggestion found.',
            size_hint=(1, None),
            height=100,
            text_size=(None, None),
            halign='left',
            valign='top',
            font_size='14sp'
        )
        
        self.status_label = Label(
            text='Status: N/A',
            size_hint=(1, None),
            height=40,
            font_size='16sp',
            bold=True,
            color=(0.5, 0.5, 0.5, 1)
        )
        
        self.category_label = Label(
            text='',
            size_hint=(1, None),
            height=30,
            font_size='14sp'
        )
        
        self.urgency_label = Label(
            text='',
            size_hint=(1, None),
            height=30,
            font_size='14sp'
        )
        
        self.comment_label = Label(
            text='',
            size_hint=(1, None),
            height=80,
            text_size=(None, None),
            halign='left',
            valign='top',
            font_size='14sp'
        )
        
        self.content_layout.add_widget(self.description_label)
        self.content_layout.add_widget(Label(size_hint=(1, None), height=10))
        self.content_layout.add_widget(self.status_label)
        self.content_layout.add_widget(self.category_label)
        self.content_layout.add_widget(self.urgency_label)
        self.content_layout.add_widget(Label(size_hint=(1, None), height=10))
        self.content_layout.add_widget(self.comment_label)
        
        scroll.add_widget(self.content_layout)
        
        back_btn = Button(
            text='Back to Home',
            size_hint=(0.6, 0.08),
            pos_hint={'center_x': 0.5},
            background_color=(0.2, 0.6, 0.86, 1),
            font_size='16sp'
        )
        back_btn.bind(on_press=lambda x: setattr(self.manager, 'current', 'home'))
        
        layout.add_widget(title)
        layout.add_widget(scroll)
        layout.add_widget(back_btn)
        
        self.add_widget(layout)
    
    def load_suggestion(self, data):
        """Load suggestion data into the screen."""
        if 'error' in data:
            self.description_label.text = f"Error: {data['error']}"
            self.status_label.text = 'Status: Error'
            self.status_label.color = (1, 0, 0, 1)
            self.category_label.text = ''
            self.urgency_label.text = ''
            self.comment_label.text = ''
            return
        
        if not data or 'rawText' not in data:
            self.description_label.text = 'No suggestions submitted yet.'
            self.status_label.text = 'Status: N/A'
            self.status_label.color = (0.5, 0.5, 0.5, 1)
            self.category_label.text = ''
            self.urgency_label.text = ''
            self.comment_label.text = ''
            return
        
        description = data.get('processedData', {}).get('description', data.get('rawText', 'N/A'))
        self.description_label.text = f"Problem:\n{description}"
        
        status = data.get('status', {}).get('current', 'submitted')
        self.status_label.text = f'Status: {status.upper()}'
        
        if status == 'implemented':
            self.status_label.color = (0, 0.7, 0, 1)
        elif status == 'reviewed':
            self.status_label.color = (0.9, 0.6, 0, 1)
        else:
            self.status_label.color = (0.5, 0.5, 0.5, 1)
        
        category = data.get('processedData', {}).get('category', '')
        if category:
            self.category_label.text = f'Category: {category}'
        else:
            self.category_label.text = ''
        
        urgency = data.get('processedData', {}).get('urgency', '')
        if urgency:
            urgency_color = {
                'high': (1, 0, 0, 1),
                'medium': (0.9, 0.6, 0, 1),
                'low': (0, 0.7, 0, 1)
            }.get(urgency.lower(), (0.5, 0.5, 0.5, 1))
            self.urgency_label.text = f'Urgency: {urgency.upper()}'
            self.urgency_label.color = urgency_color
        else:
            self.urgency_label.text = ''
        
        comment = data.get('status', {}).get('comment', '')
        if comment:
            self.comment_label.text = f"Admin Comment:\n{comment}"
        else:
            self.comment_label.text = ''
