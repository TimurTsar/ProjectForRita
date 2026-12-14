from kivy.app import App as KivyApp
from kivy.uix.boxlayout import BoxLayout, Layout
from kivy.uix.label import Label
from kivy.uix.button import Button



class App(KivyApp):

    def message(self, instance):
        self.welcome_message.text = 'Hello, Margo!'

    def build(self):
        self.root_layout = BoxLayout(orientation='vertical', spacing=10, padding=10)
        self.welcome_message = Label(text='Welcome to the App!')
        self.message_letter = Label(text='Here is your messages.')
        show_message_button = Button(text='Show Message')
        show_message_button.bind(on_press=self.message)

        self.root_layout.add_widget(self.welcome_message)
        self.root_layout.add_widget(self.message_letter)
        self.root_layout.add_widget(show_message_button)

        return self.root_layout

if __name__ == '__main__':
    app = App()
    app.run()