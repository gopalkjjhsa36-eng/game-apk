import os
import math
import wave
import struct
import random
import tempfile

from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.gridlayout import GridLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.popup import Popup
from kivy.core.window import Window
from kivy.core.audio import SoundLoader
from kivy.clock import Clock

Window.clearcolor = (0.83, 0.97, 0.83, 1)


def create_beep_sound(freq=600, duration=0.07):
    try:
        sample_rate = 22050
        n_samples = int(sample_rate * duration)
        fd, path = tempfile.mkstemp(suffix=".wav")
        os.close(fd)

        with wave.open(path, "w") as wav_file:
            wav_file.setnchannels(1)
            wav_file.setsampwidth(2)
            wav_file.setframerate(sample_rate)
            frames = bytearray()
            for i in range(n_samples):
                val = int(16000 * math.sin(2 * math.pi * freq * (i / sample_rate)))
                frames.extend(struct.pack("<h", val))
            wav_file.writeframes(frames)

        return SoundLoader.load(path)
    except Exception:
        return None


class TicTacToeApp(App):
    def build(self):
        self.current_player = "X"
        self.vs_ai = True
        self.sound_on = True
        self.game_over = False
        self.busy = False
        self.settings_popup = None
        self.end_popup = None
        self.buttons = [[None for _ in range(3)] for _ in range(3)]

        self.snd_x = create_beep_sound(700, 0.07)
        self.snd_o = create_beep_sound(500, 0.07)
        self.snd_win = create_beep_sound(1000, 0.22)
        self.snd_lose = create_beep_sound(300, 0.22)
        self.snd_btn = create_beep_sound(650, 0.06)

        main_layout = BoxLayout(orientation="vertical", padding=18, spacing=12)

        top_bar = BoxLayout(orientation="horizontal", size_hint=(1, 0.11), spacing=10)

        self.status_label = Label(
            text="Your Turn (X)",
            font_size="22sp",
            bold=True,
            color=(0.0, 0.3, 0.0, 1),
            halign="left",
            valign="middle",
        )
        self.status_label.bind(size=self.status_label.setter("text_size"))
        top_bar.add_widget(self.status_label)

        settings_btn = Button(
            text="Settings",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(1, 1, 1, 1),
            color=(0.0, 0.3, 0.0, 1),
            size_hint=(0.36, 1),
        )
        settings_btn.bind(on_press=self.open_settings)
        top_bar.add_widget(settings_btn)

        main_layout.add_widget(top_bar)

        self.mode_btn = Button(
            text="Mode: vs Computer (Tap to Switch)",
            font_size="17sp",
            bold=True,
            background_normal="",
            background_color=(0.91, 0.97, 0.91, 1),
            color=(0.0, 0.3, 0.0, 1),
            size_hint=(1, 0.09),
        )
        self.mode_btn.bind(on_press=self.switch_mode)
        main_layout.add_widget(self.mode_btn)

        grid = GridLayout(cols=3, spacing=10, size_hint=(1, 0.68))
        for r in range(3):
            for c in range(3):
                btn = Button(
                    text="",
                    font_size="52sp",
                    bold=True,
                    background_normal="",
                    background_color=(0.93, 0.99, 0.93, 1),
                    color=(0, 0, 0, 1),
                )
                btn.bind(on_press=lambda instance, row=r, col=c: self.on_click(row, col))
                grid.add_widget(btn)
                self.buttons[r][c] = btn

        main_layout.add_widget(grid)

        restart_btn = Button(
            text="Restart Match",
            font_size="21sp",
            bold=True,
            background_normal="",
            background_color=(0.0, 0.39, 0.0, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.12),
        )
        restart_btn.bind(on_press=self.reset_game)
        main_layout.add_widget(restart_btn)

        return main_layout

    def play_sound(self, snd):
        if self.sound_on and snd:
            try:
                snd.stop()
                snd.play()
            except Exception:
                pass

    def switch_mode(self, instance=None):
        self.play_sound(self.snd_btn)
        self.vs_ai = not self.vs_ai
        self.mode_btn.text = (
            "Mode: vs Computer (Tap to Switch)"
            if self.vs_ai
            else "Mode: vs Friend (Tap to Switch)"
        )
        if hasattr(self, "popup_mode_btn") and self.popup_mode_btn:
            self.popup_mode_btn.text = (
                "Mode: vs Computer" if self.vs_ai else "Mode: vs Friend"
            )
        self.reset_game()

    def open_settings(self, instance):
        self.play_sound(self.snd_btn)
        if self.settings_popup:
            self.settings_popup.dismiss()

        box = BoxLayout(orientation="vertical", padding=16, spacing=12)

        self.popup_sound_btn = Button(
            text=f"Sound: {'ON' if self.sound_on else 'OFF'}",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(1, 1, 1, 1),
            color=(0.0, 0.3, 0.0, 1),
        )
        self.popup_sound_btn.bind(on_press=self.toggle_sound)
        box.add_widget(self.popup_sound_btn)

        self.popup_mode_btn = Button(
            text="Mode: vs Computer" if self.vs_ai else "Mode: vs Friend",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(1, 1, 1, 1),
            color=(0.0, 0.3, 0.0, 1),
        )
        self.popup_mode_btn.bind(on_press=self.switch_mode)
        box.add_widget(self.popup_mode_btn)

        resume_btn = Button(
            text="Resume",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(0.18, 0.55, 0.34, 1),
            color=(1, 1, 1, 1),
        )
        resume_btn.bind(on_press=lambda x: self.settings_popup.dismiss())
        box.add_widget(resume_btn)

        restart_popup_btn = Button(
            text="Restart Game",
            font_size="18sp",
            bold=True,
            background_normal="",
            background_color=(0.85, 0.33, 0.31, 1),
            color=(1, 1, 1, 1),
        )
        restart_popup_btn.bind(on_press=self.restart_from_settings)
        box.add_widget(restart_popup_btn)

        self.settings_popup = Popup(
            title="Game Settings",
            title_size="20sp",
            title_align="center",
            content=box,
            size_hint=(0.82, 0.55),
            auto_dismiss=True,
        )
        self.settings_popup.open()

    def toggle_sound(self, instance):
        self.sound_on = not self.sound_on
        self.popup_sound_btn.text = f"Sound: {'ON' if self.sound_on else 'OFF'}"
        if self.sound_on:
            self.play_sound(self.snd_btn)

    def restart_from_settings(self, instance):
        if self.settings_popup:
            self.settings_popup.dismiss()
        self.reset_game()

    def show_end_screen(self, result_text, text_color):
        if self.end_popup:
            self.end_popup.dismiss()

        box = BoxLayout(orientation="vertical", padding=18, spacing=14)

        lbl_result = Label(
            text=result_text,
            font_size="26sp",
            bold=True,
            color=text_color,
        )
        box.add_widget(lbl_result)

        btn_restart = Button(
            text="Restart Match",
            font_size="20sp",
            bold=True,
            background_normal="",
            background_color=(0.0, 0.39, 0.0, 1),
            color=(1, 1, 1, 1),
            size_hint=(1, 0.45),
        )
        btn_restart.bind(on_press=self.reset_game)
        box.add_widget(btn_restart)

        self.end_popup = Popup(
            title="MATCH OVER",
            title_size="18sp",
            title_align="center",
            content=box,
            size_hint=(0.84, 0.38),
            auto_dismiss=False,
        )
        self.end_popup.open()

    def on_click(self, r, c):
        if self.game_over or self.busy or self.buttons[r][c].text != "":
            return
        if self.vs_ai and self.current_player == "O":
            return

        self.make_move(r, c, self.current_player)

        if not self.game_over and self.vs_ai and self.current_player == "O":
            self.busy = True
            self.status_label.text = "Computer Thinking..."
            Clock.schedule_once(self.ai_turn, 0.35)

    def make_move(self, r, c, player):
        btn = self.buttons[r][c]
        btn.text = player
        btn.color = (0.85, 0.33, 0.31, 1) if player == "X" else (0.01, 0.46, 0.85, 1)
        self.play_sound(self.snd_x if player == "X" else self.snd_o)

        if self.check_winner(player):
            self.game_over = True
            if self.vs_ai and player == "X":
                msg, col = "You Won!", (0.1, 0.8, 0.1, 1)
                self.play_sound(self.snd_win)
            elif self.vs_ai and player == "O":
                msg, col = "You Lost!", (0.95, 0.3, 0.3, 1)
                self.play_sound(self.snd_lose)
            else:
                msg, col = f"Player {player} Won!", (0.1, 0.8, 0.1, 1)
                self.play_sound(self.snd_win)

            self.status_label.text = msg
            self.show_end_screen(msg, col)

        elif self.check_draw():
            self.game_over = True
            msg = "Match Draw!"
            self.status_label.text = msg
            self.play_sound(self.snd_lose)
            self.show_end_screen(msg, (1.0, 0.65, 0.1, 1))

        else:
            self.current_player = "O" if player == "X" else "X"
            if self.vs_ai:
                self.status_label.text = (
                    "Your Turn (X)"
                    if self.current_player == "X"
                                        else "Computer's Turn (O)"
                )
            else:
                self.status_label.text = f"Player {self.current_player}'s Turn"

    def ai_turn(self, dt):
        if self.game_over:
            self.busy = False
            return

        move = self.find_best_move("O") or self.find_best_move("X")
        if move is None:
            empty = [
                (r, c)
                for r in range(3)
                for c in range(3)
                if self.buttons[r][c].text == ""
            ]
            if empty:
                move = random.choice(empty)

        self.busy = False
        if move is not None:
            self.make_move(move[0], move[1], "O")

    def find_best_move(self, player):
        for r in range(3):
            for c in range(3):
                if self.buttons[r][c].text == "":
                    self.buttons[r][c].text = player
                    won = self.check_winner(player)
                    self.buttons[r][c].text = ""
                    if won:
                        return (r, c)
        return None

    def check_winner(self, player):
        b = self.buttons
        for i in range(3):
            if all(b[i][c].text == player for c in range(3)):
                return True
            if all(b[r][i].text == player for r in range(3)):
                return True
        if all(b[i][i].text == player for i in range(3)):
            return True
        if all(b[i][2 - i].text == player for i in range(3)):
            return True
        return False

    def check_draw(self):
        return all(
            self.buttons[r][c].text != "" for r in range(3) for c in range(3)
        )

    def reset_game(self, instance=None):
        Clock.unschedule(self.ai_turn)
        if self.end_popup:
            self.end_popup.dismiss()
        self.current_player = "X"
        self.game_over = False
        self.busy = False
        for r in range(3):
            for c in range(3):
                self.buttons[r][c].text = ""
                self.buttons[r][c].color = (0, 0, 0, 1)
        self.status_label.text = (
            "Your Turn (X)" if self.vs_ai else "Player X's Turn"
        )


if __name__ == "__main__":
    TicTacToeApp().run()

