
import json
import os

from kivy.app import App
from kivy.metrics import dp
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
from kivy.uix.progressbar import ProgressBar
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.graphics import Color, RoundedRectangle


Window.size = (400, 700)
Window.clearcolor = (0.055, 0.075, 0.13, 1)


class TaskApp(App):

    def build(self):
        self.title = "My Tasks"
        self.file = "tasks.json"
        self.tasks = self.load_tasks()

        root = BoxLayout(
            orientation="vertical",
            padding=dp(18),
            spacing=dp(12)
        )

        # Header
        header = BoxLayout(
            orientation="vertical",
            size_hint_y=None,
            height=dp(105),
            spacing=dp(5)
        )

        header.add_widget(Label(
            text="[b]MY TASKS[/b] ✨",
            markup=True,
            font_size="27sp",
            color=(0.3, 0.9, 0.7, 1)
        ))

        header.add_widget(Label(
            text="Organize your day, achieve your goals!",
            font_size="13sp",
            color=(0.7, 0.75, 0.85, 1)
        ))

        root.add_widget(header)

        # Progress section
        self.info = Label(
            text="Your Progress",
            size_hint_y=None,
            height=dp(30),
            font_size="16sp",
            bold=True
        )
        root.add_widget(self.info)

        self.progress = ProgressBar(
            max=100,
            value=0,
            size_hint_y=None,
            height=dp(18)
        )
        root.add_widget(self.progress)

        self.counter = Label(
            text="",
            size_hint_y=None,
            height=dp(28),
            color=(0.4, 0.9, 0.7, 1)
        )
        root.add_widget(self.counter)

        # Input area
        input_box = BoxLayout(
            size_hint_y=None,
            height=dp(48),
            spacing=dp(8)
        )

        self.task_input = TextInput(
            hint_text="Write a new task...",
            multiline=False,
            background_color=(0.12, 0.16, 0.24, 1),
            foreground_color=(1, 1, 1, 1),
            hint_text_color=(0.6, 0.65, 0.75, 1),
            cursor_color=(0.3, 0.9, 0.7, 1),
            padding=dp(12)
        )

        add_button = Button(
            text="+ ADD",
            size_hint_x=None,
            width=dp(85),
            background_normal="",
            background_color=(0.15, 0.7, 0.53, 1),
            bold=True
        )
        add_button.bind(on_press=self.add_task)

        input_box.add_widget(self.task_input)
        input_box.add_widget(add_button)
        root.add_widget(input_box)

        # Task list
        self.scroll = ScrollView()

        self.task_list = BoxLayout(
            orientation="vertical",
            spacing=dp(9),
            size_hint_y=None,
            padding=(0, dp(5))
        )
        self.task_list.bind(
            minimum_height=self.task_list.setter("height")
        )

        self.scroll.add_widget(self.task_list)
        root.add_widget(self.scroll)

        # Footer
        footer = Label(
            text="Keep going! You are doing great 🚀",
            size_hint_y=None,
            height=dp(35),
            color=(0.6, 0.7, 0.8, 1),
            font_size="13sp"
        )
        root.add_widget(footer)

        self.refresh_tasks()

        return root

    def load_tasks(self):
        if os.path.exists("tasks.json"):
            try:
                with open("tasks.json", "r", encoding="utf-8") as f:
                    return json.load(f)
            except (json.JSONDecodeError, OSError):
                return []
        return []

    def save_tasks(self):
        with open("tasks.json", "w", encoding="utf-8") as f:
            json.dump(self.tasks, f, ensure_ascii=False, indent=4)

    def add_task(self, instance):
        title = self.task_input.text.strip()

        if not title:
            return

        self.tasks.append({
            "title": title,
            "done": False
        })

        self.task_input.text = ""

        self.save_tasks()
        self.refresh_tasks()

    def toggle_task(self, index):
        self.tasks[index]["done"] = not self.tasks[index]["done"]
        self.save_tasks()
        self.refresh_tasks()

    def delete_task(self, index):
        self.tasks.pop(index)
        self.save_tasks()
        self.refresh_tasks()

    def refresh_tasks(self):

        self.task_list.clear_widgets()

        total = len(self.tasks)
        completed = sum(1 for task in self.tasks if task["done"])

        percent = (completed / total * 100) if total else 0

        self.progress.value = percent

        self.info.text = f"Your Progress: {percent:.0f}%"
        self.counter.text = (
            f"{completed} completed  |  "
            f"{total - completed} remaining"
        )

        for index, task in enumerate(self.tasks):

            row = BoxLayout(
                size_hint_y=None,
                height=dp(58),
                spacing=dp(7),
                padding=dp(7)
            )

            with row.canvas.before:
                Color(0.12, 0.16, 0.24, 1)
                row.bg = RoundedRectangle(
                    pos=row.pos,
                    size=row.size,
                    radius=[dp(12)]
                )

            row.bind(
                pos=lambda obj, value: setattr(
                    obj.bg, "pos", value
                ),
                size=lambda obj, value: setattr(
                    obj.bg, "size", value
                )
            )

            check = Button(
                text="✓" if task["done"] else "○",
                size_hint_x=None,
                width=dp(42),
                background_normal="",
                background_color=(0, 0, 0, 0),
                color=(0.3, 0.9, 0.7, 1),
                font_size="22sp"
            )

            check.bind(
                on_press=lambda btn, i=index: self.toggle_task(i)
            )

            title = Label(
                text=task["title"],
                color=(
                    (0.5, 0.6, 0.65, 1)
                    if task["done"]
                    else (1, 1, 1, 1)
                ),
                halign="left",
                valign="middle",
                shorten=True,
                shorten_from="right"
            )

            title.bind(
                size=lambda obj, value: setattr(
                    obj, "text_size", value
                )
            )

            delete = Button(
                text="✕",
                size_hint_x=None,
                width=dp(38),
                background_normal="",
                background_color=(0, 0, 0, 0),
                color=(1, 0.35, 0.4, 1),
                font_size="18sp"
            )

            delete.bind(
                on_press=lambda btn, i=index: self.delete_task(i)
            )

            row.add_widget(check)
            row.add_widget(title)
            row.add_widget(delete)

            self.task_list.add_widget(row)


if __name__ == "__main__":
    TaskApp().run()
