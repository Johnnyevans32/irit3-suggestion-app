from kivy.app import App
from kivy.uix.screenmanager import ScreenManager
from screens.login import LoginScreen
from screens.onboarding import OnboardingScreen
from screens.home import HomeScreen
from screens.suggestion import SuggestionScreen
from screens.voice import VoiceScreen
from screens.status import StatusScreen


class SuggestionApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(LoginScreen(name='login'))
        sm.add_widget(OnboardingScreen(name='onboarding'))
        sm.add_widget(HomeScreen(name='home'))
        sm.add_widget(SuggestionScreen(name='suggestion'))
        sm.add_widget(VoiceScreen(name='voice'))
        sm.add_widget(StatusScreen(name='status'))
        return sm


if __name__ == '__main__':
    SuggestionApp().run()
