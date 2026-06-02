class Snake:
    """Класс змейки"""
    def __init__(self, canvas):
        self.canvas = canvas
        self.body = []
        self.direction = "right"
        x = 300
        y = 300
        # создаем голову
        segment = canvas.create_rectangle(
            x, y, x+20, y+20,
            fill="#00FF00", outline="#003300"
        )
        self.body.append(segment)

    def move(self, grow=False):
        """Двигаем змейку, grow=True → добавляем сегмент"""
        head = self.body[0]
        x, y = self.canvas.coords(head)[:2]

        if self.direction == "right": x += 20
        elif self.direction == "left": x -= 20
        elif self.direction == "up": y -= 20
        elif self.direction == "down": y += 20

        new_head = self.canvas.create_rectangle(
            x, y, x+20, y+20,
            fill="#00FF00", outline="#003300"
        )
        self.body.insert(0, new_head)
        if not grow:
            tail = self.body.pop()
            self.canvas.delete(tail)