import tkinter as tk
import json

class Score:
    """Класс для отображения очков"""
    def __init__(self, window):
        self.score = 0
        self.record = self.load_record()
        self.label = tk.Label(window, text="Score: 0 | Record: " + str(self.record),
                              font=("Arial", 16))
        self.label.pack()

    def add_point(self):
        self.score += 1
        if self.score > self.record:
            self.record = self.score
        self.label.config(text="Score: " + str(self.score) + " | Record: " + str(self.record))

    def load_record(self):
        try:
            with open("record.json", "r") as file:
                return json.load(file)["record"]
        except:
            return 0

    def save_record(self):
        with open("record.json", "w") as file:
            json.dump({"record": self.record}, file)