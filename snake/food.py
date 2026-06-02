import random

class Food:
    """Класс еды"""
    def __init__(self, canvas):
        self.canvas = canvas
        self.food = None
        self.spawn()

    def spawn(self):
        """Создает еду в случайной клетке"""
        if self.food: self.canvas.delete(self.food)
        x = random.randint(0, 29) * 20
        y = random.randint(0, 29) * 20
        colors = ["red", "yellow", "orange", "pink", "purple"]
        color = random.choice(colors)
        self.food = self.canvas.create_oval(x, y, x+20, y+20, fill=color)