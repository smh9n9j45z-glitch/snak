import tkinter as tk            # GUI библиотека
from snake import Snake         # Класс змейки
from food import Food           # Класс еды
from score import Score         # Класс очков

# Настройки окна
WIDTH = 600    # ширина
HEIGHT = 600   # высота
CELL = 20      # размер одной клетки

# Создаем окно
window = tk.Tk()
window.title("Snake Game")

# Создаем холст, где рисуем змейку, еду, сетку
canvas = tk.Canvas(window, width=WIDTH, height=HEIGHT, bg="#111")  # темный фон
canvas.pack()

# Рисуем сетку
for i in range(0, WIDTH, CELL):
    canvas.create_line(i, 0, i, HEIGHT, fill="#222")  # вертикальные линии
for i in range(0, HEIGHT, CELL):
    canvas.create_line(0, i, WIDTH, i, fill="#222")  # горизонтальные линии

# Создаем объекты игры
snake = Snake(canvas)      # змейка
food = Food(canvas)        # еда
score = Score(window)      # очки

# Управление состоянием игры
paused = False     # пауза
game_over = False  # конец игры
base_speed = 120   # базовая скорость
game_loop_id = None  # ID таймера

# -------------------------------
# Управление клавишами
# -------------------------------
def change_direction(event):
    """Изменение направления движения змейки"""
    global paused
    key = event.keysym
    if key == "Up" and snake.direction != "down":
        snake.direction = "up"
    elif key == "Down" and snake.direction != "up":
        snake.direction = "down"
    elif key == "Left" and snake.direction != "right":
        snake.direction = "left"
    elif key == "Right" and snake.direction != "left":
        snake.direction = "right"
    elif key == "space":      # пробел = пауза
        paused = not paused

window.bind("<Key>", change_direction)

# -------------------------------
# Проверка еды
# -------------------------------
def check_food():
    """Проверка, съела ли змейка еду"""
    head = canvas.coords(snake.body[0])
    food_coords = canvas.coords(food.food)
    if head == food_coords:
        score.add_point()        # добавляем очки
        snake.move(grow=True)    # увеличиваем змейку
        food.spawn()             # создаем новую еду
        return True
    return False

# -------------------------------
# Телепорт через границы
# -------------------------------
def teleport():
    """Если голова за границей, переносим на противоположную сторону"""
    head = snake.body[0]
    x, y = canvas.coords(head)[:2]
    if x >= WIDTH: canvas.move(head, -WIDTH, 0)
    elif x < 0: canvas.move(head, WIDTH, 0)
    if y >= HEIGHT: canvas.move(head, 0, -HEIGHT)
    elif y < 0: canvas.move(head, 0, HEIGHT)

# -------------------------------
# Проверка столкновения с хвостом
# -------------------------------
def check_self_collision():
    """Если голова совпала с хвостом"""
    head_coords = canvas.coords(snake.body[0])
    for segment in snake.body[1:]:
        if canvas.coords(segment) == head_coords:
            return True
    return False

# -------------------------------
# Game Over
# -------------------------------
def game_over_screen():
    """Отображает Game Over и кнопку новой игры"""
    global game_over
    game_over = True
    canvas.create_text(
        WIDTH/2, HEIGHT/2,
        text="GAME OVER",
        fill="red",
        font=("Arial", 30)
    )
    restart_button = tk.Button(window, text="Новая игра", command=restart_game)
    restart_button.pack()
    score.save_record()   # сохраняем рекорд

# -------------------------------
# Новая игра
# -------------------------------
def restart_game():
    """Сбрасывает игру"""
    global snake, food, game_over, paused, game_loop_id, base_speed
    paused = False
    game_over = False
    canvas.delete("all")  # чистим canvas

    # заново рисуем сетку
    for i in range(0, WIDTH, CELL):
        canvas.create_line(i, 0, i, HEIGHT, fill="#222")
    for i in range(0, HEIGHT, CELL):
        canvas.create_line(0, i, WIDTH, i, fill="#222")

    snake = Snake(canvas)
    food = Food(canvas)
    score.score = 0
    score.label.config(text="Score: 0 | Record: " + str(score.record))
    base_speed = 120

    try:
        window.after_cancel(game_loop_id)  # отменяем старый таймер
    except:
        pass

    game_loop()  # запускаем новый цикл
# -------------------------------
# Игровой цикл
# -------------------------------
def game_loop():
    """Главный цикл игры"""
    global game_loop_id, base_speed
    if game_over: return
    if paused:
        game_loop_id = window.after(150, game_loop)
        return

    ate = check_food()
    if not ate: snake.move()
    teleport()

    if check_self_collision():
        game_over_screen()
        return

    speed = max(50, base_speed - len(snake.body)*2)  # ускорение
    game_loop_id = window.after(speed, game_loop)
# -------------------------------
# Старт игры
# -------------------------------
game_loop()
window.mainloop()