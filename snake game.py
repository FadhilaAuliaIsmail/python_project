import tkinter as tk
import random

# ======== Konfigurasi Game ========
GAME_WIDTH = 600
GAME_HEIGHT = 400
SPACE_SIZE = 20
BODY_PARTS = 3
SNAKE_COLOR = "#00FF00"
FOOD_COLOR = "#FF0000"
BOMB_COLOR = "#000000"  # bomb tidak terlihat
BACKGROUND_COLOR = "#1a1a1a"
FONT_MAIN = ('Consolas', 16)
FONT_TITLE = ('Consolas', 36, 'bold')

# ======== Variabel Global ========
score = 0
high_score = 0
direction = 'down'
speed = 150


# ======== Class Ular ========
class Snake:
    def __init__(self, canvas):
        self.body_size = BODY_PARTS
        self.coordinates = []
        self.squares = []
        self.canvas = canvas

        start_x = GAME_WIDTH // 2
        start_y = GAME_HEIGHT // 2

        for i in range(0, BODY_PARTS):
            self.coordinates.append([start_x, start_y])

        for x, y in self.coordinates:
            square = self.canvas.create_rectangle(
                x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR, tag="snake")
            self.squares.append(square)


# ======== Class Makanan ========
class Food:
    def __init__(self, canvas, snake_coords):
        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
            if [x, y] not in snake_coords:
                break
        self.coordinates = [x, y]
        canvas.create_oval(
            x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=FOOD_COLOR, tag="food")


# ======== Class Bomb (tidak terlihat) ========
class Bomb:
    def __init__(self, canvas, snake_coords, food_coords):
        while True:
            x = random.randint(0, (GAME_WIDTH // SPACE_SIZE) - 1) * SPACE_SIZE
            y = random.randint(0, (GAME_HEIGHT // SPACE_SIZE) - 1) * SPACE_SIZE
            if [x, y] not in snake_coords and [x, y] != food_coords:
                break
        self.coordinates = [x, y]
        # bomb tidak digambar agar tetap misterius (invisible)


# ======== Fungsi Game ========
def next_turn(snake, food, bomb):
    global direction, score, high_score, speed

    x, y = snake.coordinates[0]

    if direction == "up":
        y -= SPACE_SIZE
    elif direction == "down":
        y += SPACE_SIZE
    elif direction == "left":
        x -= SPACE_SIZE
    elif direction == "right":
        x += SPACE_SIZE

    snake.coordinates.insert(0, (x, y))
    square = canvas.create_rectangle(
        x, y, x + SPACE_SIZE, y + SPACE_SIZE, fill=SNAKE_COLOR)
    snake.squares.insert(0, square)

    # Makan makanan
    if x == food.coordinates[0] and y == food.coordinates[1]:
        score += 10
        label_score.config(text=f"Score: {score}   High Score: {high_score}")
        canvas.delete("food")
        food = Food(canvas, snake.coordinates)

    # Mengenai bomb
    elif x == bomb.coordinates[0] and y == bomb.coordinates[1]:
        flash_red_effect()  # 💥 efek bomb
        window.after(250, game_over)
        return

    else:
        del snake.coordinates[-1]
        canvas.delete(snake.squares[-1])
        del snake.squares[-1]

    # Cek tabrakan
    if check_collisions(snake):
        flash_red_effect()  # 💥 efek tabrakan
        window.after(250, game_over)
    else:
        window.after(speed, next_turn, snake, food, bomb)


def flash_red_effect():
    """Efek kilatan merah cepat di layar saat nabrak / kena bomb"""
    flash = canvas.create_rectangle(0, 0, GAME_WIDTH, GAME_HEIGHT, fill="red", stipple="gray50")
    window.after(100, lambda: canvas.delete(flash))  # hilang setelah 100ms


def change_direction(new_direction):
    global direction
    if new_direction == 'left' and direction != 'right':
        direction = 'left'
    elif new_direction == 'right' and direction != 'left':
        direction = 'right'
    elif new_direction == 'up' and direction != 'down':
        direction = 'up'
    elif new_direction == 'down' and direction != 'up':
        direction = 'down'


def check_collisions(snake):
    x, y = snake.coordinates[0]
    if x < 0 or x >= GAME_WIDTH or y < 0 or y >= GAME_HEIGHT:
        return True
    for body_part in snake.coordinates[1:]:
        if x == body_part[0] and y == body_part[1]:
            return True
    return False


def game_over():
    global high_score, score
    canvas.delete(tk.ALL)
    high_score = max(high_score, score)

    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 - 70, font=FONT_TITLE,
                       text="GAME OVER", fill="#e74c3c", tag="gameover")
    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 - 20, font=FONT_MAIN,
                       text=f"Score: {score}", fill="white")
    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 + 10, font=FONT_MAIN,
                       text=f"High Score: {high_score}", fill="#2ecc71")

    # Frame tombol
    button_frame = tk.Frame(window, bg="#1a1a1a")
    button_frame.place(relx=0.5, rely=0.68, anchor="center")

    restart_btn = tk.Button(button_frame, text="Restart",
                            font=FONT_MAIN, bg="#2ecc71", fg="white",
                            width=10, command=restart_game)
    restart_btn.pack(side="left", padx=10)

    menu_btn = tk.Button(button_frame, text="Menu",
                         font=FONT_MAIN, bg="#3498db", fg="white",
                         width=10, command=show_menu)
    menu_btn.pack(side="left", padx=10)

    close_btn = tk.Button(button_frame, text="Close",
                          font=FONT_MAIN, bg="#e74c3c", fg="white",
                          width=10, command=window.destroy)
    close_btn.pack(side="left", padx=10)


def start_game():
    global score, direction, snake, food, bomb
    score = 0
    direction = 'down'
    menu_frame.pack_forget()

    label_score.config(text=f"Score: {score}   High Score: {high_score}")
    canvas.delete(tk.ALL)
    snake = Snake(canvas)
    food = Food(canvas, snake.coordinates)
    bomb = Bomb(canvas, snake.coordinates, food.coordinates)
    next_turn(snake, food, bomb)


def restart_game():
    for widget in window.place_slaves():
        widget.destroy()
    start_game()


def set_speed(selected_speed):
    global speed
    speed = selected_speed


def show_menu():
    canvas.delete(tk.ALL)
    for widget in window.place_slaves():
        widget.destroy()
    menu_frame.pack(pady=50)


# ======== Setup Window ========
window = tk.Tk()
window.title("🐍 Snake Game")
window.resizable(False, False)
window.configure(bg="#121212")

label_score = tk.Label(window, text=f"Score: 0   High Score: 0",
                       font=FONT_MAIN, bg="#121212", fg="white")
label_score.pack(pady=5)

canvas = tk.Canvas(window, bg=BACKGROUND_COLOR, height=GAME_HEIGHT,
                   width=GAME_WIDTH, highlightthickness=0)
canvas.pack(padx=10, pady=10)

# ======== Menu Awal ========
menu_frame = tk.Frame(window, bg="#121212")

title_label = tk.Label(menu_frame, text="🐍 SNAKE GAME",
                       font=FONT_TITLE, fg="#2ecc71", bg="#121212")
title_label.pack(pady=20)

level_label = tk.Label(menu_frame, text="🎮 Pilih Level:",
                       font=FONT_MAIN, fg="white", bg="#121212")
level_label.pack()

# Tombol Level
level_frame = tk.Frame(menu_frame, bg="#121212")
level_frame.pack(pady=10)

tk.Button(level_frame, text="Easy", font=FONT_MAIN, bg="#2ecc71", fg="white", width=10,
           command=lambda: [set_speed(150), start_game()]).pack(side="left", padx=5)
tk.Button(level_frame, text="Medium", font=FONT_MAIN, bg="#f1c40f", fg="black", width=10,
           command=lambda: [set_speed(100), start_game()]).pack(side="left", padx=5)
tk.Button(level_frame, text="Hard", font=FONT_MAIN, bg="#e74c3c", fg="white", width=10,
           command=lambda: [set_speed(70), start_game()]).pack(side="left", padx=5)

menu_frame.pack(pady=50)

# Arah kontrol
window.bind('<Left>', lambda event: change_direction('left'))
window.bind('<Right>', lambda event: change_direction('right'))
window.bind('<Up>', lambda event: change_direction('up'))
window.bind('<Down>', lambda event: change_direction('down'))

window.mainloop()
