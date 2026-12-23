#Project for Rita, 2026. Design was made by Claude, logical part was made by engineers. The project is open source, you can find it on GitHub.
from kivy.app import App
from kivy.core.window import Window
from kivy.factory import Factory
from kivy.graphics import Color, Line, Mesh, PopMatrix, PushMatrix, Rotate
from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import StringProperty
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.floatlayout import FloatLayout
from kivy.uix.widget import Widget
from kivy.utils import get_color_from_hex, platform

# ── Инженерам: станции и направления меняются здесь ──
STATIONS = ["Покровская", "Проспект Свободы", "Заводская",
            "Металлургов", "Метростроителей", "Вокзальная"]
CLOSED = {"Заводская", 'Металлургов'}  # поезда проезжают без остановки
DIRECTIONS = ["К Покровской", "К Вокзальной"]

KV = """
#:import C kivy.utils.get_color_from_hex

<Chip@ToggleButton>:
    background_normal: ""
    background_down: ""
    background_disabled_normal: ""
    background_disabled_down: ""
    background_color: 0, 0, 0, 0
    allow_no_selection: False
    color: C("#F7F0EA")
    disabled_color: C("#80696D")
    font_size: "14sp"
    halign: "center"
    text_size: self.width - dp(8), None
    canvas.before:
        Color:
            rgba: C("#8A1C32") if self.state == "down" else C("#2B1419")
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(14)]

<ActionButton@Button>:
    background_normal: ""
    background_down: ""
    background_color: 0, 0, 0, 0
    color: C("#F7F0EA")
    size_hint_y: None
    height: dp(48)
    canvas.before:
        Color:
            rgba: C("#C8692C") if self.state == "down" else C("#8A1C32")
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(24)]

<Caption@Label>:
    color: C("#D9A05B")
    font_size: "14sp"
    size_hint_y: None
    height: dp(22)

<MessageCard>:
    orientation: "vertical"
    size_hint_y: None
    height: self.minimum_height
    padding: dp(18), dp(14)
    spacing: dp(8)
    canvas.before:
        Color:
            rgba: C("#F7F0EA")
        RoundedRectangle:
            pos: self.pos
            size: self.size
            radius: [dp(20), dp(20), dp(20), dp(4)]
    Label:
        text: root.body
        color: C("#1A0C0F")
        font_size: "17sp"
        size_hint_y: None
        text_size: self.width, None
        height: self.texture_size[1]
    Label:
        text: root.stamp
        color: C("#8A1C32")
        font_size: "12sp"
        size_hint_y: None
        height: dp(16)
        text_size: self.size
        halign: "right"

<Root>:
    canvas.before:
        Color:
            rgba: C("#120809")
        Rectangle:
            pos: self.pos
            size: self.size
    Leaves:
    BoxLayout:
        orientation: "vertical"
        padding: dp(18), dp(32), dp(18), dp(20)
        spacing: dp(12)
        Label:
            text: "For Rita"
            font_size: "38sp"
            italic: True
            color: C("#F7F0EA")
            size_hint_y: None
            height: dp(52)
        ScreenManager:
            id: sm
            Screen:
                name: "messages"
                BoxLayout:
                    orientation: "vertical"
                    spacing: dp(12)
                    Caption:
                        text: "Письма для тебя"
                    ScrollView:
                        do_scroll_x: False
                        BoxLayout:
                            id: feed
                            orientation: "vertical"
                            size_hint_y: None
                            height: self.minimum_height
                            spacing: dp(12)
                    ActionButton:
                        text: "Обновить"
                        on_release: root.on_refresh()
            Screen:
                name: "metro"
                BoxLayout:
                    orientation: "vertical"
                    spacing: dp(10)
                    BoxLayout:
                        orientation: "vertical"
                        padding: 0, max(0, (self.height - dp(190)) / 2)
                        canvas.before:
                            Color:
                                rgba: C("#C8692C")
                            Line:
                                circle: self.center_x, self.center_y, max(dp(10), min(self.width, self.height) / 2 - dp(4))
                                width: dp(2)
                        Caption:
                            text: "Поезд через"
                        Label:
                            id: minutes
                            text: "4"
                            font_size: "120sp"
                            bold: True
                            color: C("#F7F0EA")
                            size_hint_y: None
                            height: dp(140)
                        Caption:
                            text: "мин"
                    BoxLayout:
                        id: directions
                        size_hint_y: None
                        height: dp(44)
                        spacing: dp(8)
                    Caption:
                        text: "Твоя станция"
                    GridLayout:
                        id: stations
                        cols: 2
                        spacing: dp(8)
                        size_hint_y: None
                        height: self.minimum_height
                        row_default_height: dp(46)
                        row_force_default: True
        BoxLayout:
            size_hint_y: None
            height: dp(52)
            spacing: dp(8)
            Chip:
                text: "Сообщения"
                group: "tab"
                state: "down"
                on_release: sm.current = "messages"
            Chip:
                text: "Метро"
                group: "tab"
                on_release: sm.current = "metro"
"""


class Leaves(Widget):
    """Осенние листья на фоне: x, y (доли экрана), размер, угол, цвет."""
    LEAVES = [(.88, .93, 24, 30, "#C8692C"), (.11, .90, 16, -35, "#D9A05B"),
              (.96, .62, 30, -60, "#8A1C32"), (.03, .42, 26, 50, "#A84B24"),
              (.90, .20, 18, 15, "#D9A05B"), (.14, .12, 22, -20, "#C8692C")]
    SHAPE = [(1, 0), (.45, .42), (0, .52), (-.55, .36),
             (-1, 0), (-.55, -.36), (0, -.52), (.45, -.42)]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.bind(pos=self.draw, size=self.draw)

    def draw(self, *_):
        self.canvas.clear()
        with self.canvas:
            for fx, fy, size, angle, color in self.LEAVES:
                x, y, r = self.x + self.width * fx, self.y + self.height * fy, dp(size)
                PushMatrix()
                Rotate(angle=angle, origin=(x, y))
                Color(*get_color_from_hex(color)[:3], .5)
                vertices = []
                for px, py in self.SHAPE:
                    vertices += [x + px * r, y + py * r, 0, 0]
                Mesh(vertices=vertices, indices=list(range(len(self.SHAPE))),
                     mode="triangle_fan")
                Line(points=[x - r * 1.45, y, x + r * .6, y], width=dp(.8))
                PopMatrix()


class MessageCard(BoxLayout):
    body = StringProperty()
    stamp = StringProperty()


class Root(FloatLayout):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        for i, name in enumerate(DIRECTIONS):
            self.ids.directions.add_widget(Factory.Chip(
                text=name, group="direction", state="down" if i == 0 else "normal",
                on_release=lambda _, n=name: self.on_direction(n)))
        for i, name in enumerate(STATIONS):
            closed = name in CLOSED
            self.ids.stations.add_widget(Factory.Chip(
                text=f"{name} (закрыта)" if closed else name,
                group="station", disabled=closed,
                state="down" if i == 0 else "normal",
                on_release=lambda _, n=name: self.on_station(n)))
        # Примеры для макета, инженеры удалят
        self.add_message("Доброе утро, Рита. Оденься теплее, сегодня прохладно.", "08:15")
        self.add_message("Напиши, когда доедешь. Скучаю.", "17:40")

    # ── Методы для вывода данных на экран ──
    def add_message(self, text, time):
        """Из другого потока вызывать через Clock.schedule_once."""
        self.ids.feed.add_widget(MessageCard(body=text, stamp=time))

    def set_minutes(self, value):
        self.ids.minutes.text = str(value)

    # ── Пустые обработчики: сюда инженеры добавят логику ──
    def on_refresh(self):
        pass

    def on_station(self, name):
        pass

    def on_direction(self, name):
        pass


class ForRitaApp(App):
    title = "For Rita"

    def build(self):
        if platform not in ("android", "ios"):
            Window.size = (390, 780)
        Builder.load_string(KV)
        return Root()


if __name__ == "__main__":
    ForRitaApp().run()