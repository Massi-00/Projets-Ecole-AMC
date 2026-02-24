import os
from kivy.app import App
from kivy.core.text import LabelBase
from kivy.core.window import Window
from kivy.utils import get_color_from_hex
from kivy.clock import Clock
from time import strftime


# Chemin absolu du dossier du projet
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Enregistrement des polices (dans dossier roboto/)
LabelBase.register(
    name='Roboto',
    fn_regular=os.path.join(BASE_DIR, 'roboto', 'Roboto-Thin.ttf'),
    fn_bold=os.path.join(BASE_DIR, 'roboto', 'Roboto-Medium.ttf')
)


class ClockApp(App):

    sw_started = False
    sw_seconds = 0

    def on_start(self):
        Clock.schedule_interval(self.update_time, 0)

    def update_time(self, nap):

        # Heure
        self.root.ids.time.text = strftime(
            '[b]%H[/b]:%M:%S'
        )

        # Date
        self.root.ids.date.text = strftime('%d/%m/%Y')

        # ⏱ Chronomètre
        if self.sw_started:
            self.sw_seconds += nap
            minutes, seconds = divmod(self.sw_seconds, 60)

            self.root.ids.stopwatch.text = (
                '%02d:%02d.[color=#FF4C4C][size=40]%02d[/size][/color]' %
                (int(minutes), int(seconds), int(seconds * 100 % 100))
            )

    def start_stop(self):
        self.root.ids.start_stop.text = (
            'Start' if self.sw_started else 'Stop'
        )
        self.sw_started = not self.sw_started

    def reset(self):
        if self.sw_started:
            self.root.ids.start_stop.text = 'Start'
            self.sw_started = False
        self.sw_seconds = 0


if __name__ == '__main__':
    Window.clearcolor = get_color_from_hex('#1E2A38')
    ClockApp().run()