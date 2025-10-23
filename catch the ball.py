import tkinter as tk
import random

# ======== Konfigurasi Game ========
GAME_WIDTH = 500
GAME_HEIGHT = 600
BALL_SIZE = 30
GOAL_WIDTH = 100
GOAL_HEIGHT = 25
INITIAL_SPEED = 5
SPEED_INCREASE = 0.4
INITIAL_LIVES = 3

# ======== Variabel Global ========
score = 0
high_score = 0
lives = INITIAL_LIVES
ball_speed = INITIAL_SPEED
running = True
move_job = None
ball = None
goal = None
ball_exists = False
canvas = None


# ======== Fungsi Menu Utama ========
def show_menu():
    global window
    for widget in window.winfo_children():
        widget.destroy()

    # 🔹 Set title untuk tampilan menu
    window.title("⚽ Goal Keeper Challenge - Menu")
    window.configure(bg="#145A32")

    title = tk.Label(
        window, text="Goal Keeper Challenge 🧤",
        font=("Arial Rounded MT Bold", 28),
        bg="#145A32", fg="white"
    )
    title.pack(pady=60)

    play_btn = tk.Button(
        window, text="▶️ Play Game",
        font=("Consolas", 16, "bold"),
        bg="#2ECC71", fg="white",
        width=15, height=1,
        command=start_game,
        relief="flat", cursor="hand2"
    )
    play_btn.pack(pady=20)

    score_btn = tk.Label(
        window, text=f"🏆 High Score: {high_score}",
        font=("Consolas", 14),
        bg="#27AE60", fg="white",
        width=25, height=1,
    )
    score_btn.pack(pady=10)

    exit_btn = tk.Button(
        window, text="❌ Exit",
        font=("Consolas", 14),
        bg="#C0392B", fg="white",
        width=15, height=1,
        command=window.destroy,
        relief="flat", cursor="hand2"
    )
    exit_btn.pack(pady=25)


# ======== Fungsi Game ========
def start_game():
    global score, lives, ball_speed, running, ball_exists, move_job
    score = 0
    lives = INITIAL_LIVES
    ball_speed = INITIAL_SPEED
    running = True
    ball_exists = False
    move_job = None

    for widget in window.winfo_children():
        widget.destroy()

    # 🔹 Set title untuk mode permainan
    window.title("⚽ Goal Keeper Challenge - Playing")

    setup_ui()
    draw_field()
    create_goal()
    create_ball()
    schedule_move()


def setup_ui():
    global canvas, score_label

    header_frame = tk.Frame(window, bg="#145A32")
    header_frame.pack(pady=5)

    title = tk.Label(
        header_frame, text="⚽ GOAL KEEPER ⚽",
        font=("Arial Rounded MT Bold", 20),
        fg="white", bg="#145A32"
    )
    title.pack()

    score_label = tk.Label(
        header_frame,
        text=f"Score: {score}   |   High Score: {high_score}   |   Lives: {lives}",
        font=("Consolas", 13), bg="#145A32", fg="white"
    )
    score_label.pack()

    canvas = tk.Canvas(
        window, width=GAME_WIDTH, height=GAME_HEIGHT,
        bg="#2ECC71", highlightthickness=0
    )
    canvas.pack(pady=10)


def draw_field():
    # Garis tengah
    canvas.create_line(GAME_WIDTH / 2, 0, GAME_WIDTH / 2, GAME_HEIGHT, fill="white", width=2)
    # Area penalti
    canvas.create_rectangle(100, GAME_HEIGHT - 100, 400, GAME_HEIGHT - 60, outline="white", width=2)
    # Lingkaran tengah
    canvas.create_oval(GAME_WIDTH / 2 - 50, 200, GAME_WIDTH / 2 + 50, 300, outline="white", width=2)
    # Titik tengah
    canvas.create_oval(GAME_WIDTH / 2 - 3, 250 - 3, GAME_WIDTH / 2 + 3, 250 + 3, fill="white")


def create_goal():
    global goal
    goal_y = GAME_HEIGHT - 80
    goal_x = (GAME_WIDTH / 2) - (GOAL_WIDTH / 2)
    goal = canvas.create_rectangle(goal_x, goal_y, goal_x + GOAL_WIDTH, goal_y + GOAL_HEIGHT, fill="#EAEAEA")

    window.bind("<Left>", move_left)
    window.bind("<Right>", move_right)


def create_ball():
    global ball, ball_exists, ball_x, ball_y
    ball_x = random.randint(30, GAME_WIDTH - BALL_SIZE - 30)
    ball_y = 0

    ball = canvas.create_oval(
        ball_x, ball_y, ball_x + BALL_SIZE, ball_y + BALL_SIZE,
        fill="white", outline="black", width=2
    )
    ball_exists = True


def schedule_move():
    global move_job
    if move_job:
        try:
            window.after_cancel(move_job)
        except Exception:
            pass
    move_job = window.after(25, move_ball)


def animate_catch_effect():
    text = canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 - 100,
                              text="GOAL SAVED! 🧤", font=("Arial Rounded MT Bold", 20),
                              fill="#ffff66")
    def fade_out(alpha=1.0):
        if alpha <= 0:
            canvas.delete(text)
            return
        color = f"#{int(255 * alpha):02x}{int(255 * alpha):02x}00"
        canvas.itemconfig(text, fill=color)
        window.after(50, fade_out, alpha - 0.1)
    fade_out()


def move_ball():
    global move_job, ball_exists, running, lives, score, high_score, ball_speed, ball

    if not running or not ball_exists:
        return

    try:
        canvas.move(ball, 0, ball_speed)
        ball_coords = canvas.coords(ball)
        goal_coords = canvas.coords(goal)

        if (
            ball_coords[0] + BALL_SIZE > goal_coords[0]
            and ball_coords[0] < goal_coords[0] + GOAL_WIDTH
            and ball_coords[1] + BALL_SIZE >= goal_coords[1]
        ):
            score += 10
            ball_speed += SPEED_INCREASE
            high_score = max(high_score, score)
            update_status()
            animate_catch_effect()
            animate_ball_bounce(ball_coords)
            return

        if ball_coords[1] >= GAME_HEIGHT:
            lives -= 1
            update_status()
            safe_delete_ball()
            if lives <= 0:
                if move_job:
                    window.after_cancel(move_job)
                game_over()
                return
            else:
                create_ball()

    except tk.TclError:
        ball_exists = False

    move_job = window.after(25, move_ball)


def animate_ball_bounce(ball_coords):
    global ball_exists, ball
    dy = -10
    for _ in range(15):
        try:
            canvas.move(ball, 0, dy)
            window.update()
            window.after(15)
        except tk.TclError:
            break
    safe_delete_ball()
    create_ball()
    schedule_move()


def safe_delete_ball():
    global ball_exists, ball
    try:
        if ball is not None:
            canvas.delete(ball)
    except Exception:
        pass
    ball_exists = False
    ball = None


def move_left(event):
    goal_coords = canvas.coords(goal)
    if goal_coords[0] > 0:
        canvas.move(goal, -20, 0)


def move_right(event):
    goal_coords = canvas.coords(goal)
    if goal_coords[0] + GOAL_WIDTH < GAME_WIDTH:
        canvas.move(goal, 20, 0)


def update_status():
    score_label.config(
        text=f"Score: {score}   |   High Score: {high_score}   |   Lives: {lives}"
    )


def game_over():
    global running, move_job
    running = False
    if move_job:
        try:
            window.after_cancel(move_job)
        except Exception:
            pass

    # 🔹 Set title untuk tampilan game over
    window.title("⚽ Goal Keeper Challenge - Game Over")

    canvas.delete("all")
    canvas.create_rectangle(0, 0, GAME_WIDTH, GAME_HEIGHT, fill="#1b1b1b", outline="")
    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 - 70,
                       text="🏁 GAME OVER 🏁", font=("Arial Rounded MT Bold", 28), fill="#ff5555")
    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 - 25,
                       text=f"Final Score: {score}", font=("Consolas", 16), fill="white")
    canvas.create_text(GAME_WIDTH / 2, GAME_HEIGHT / 2 + 5,
                       text=f"High Score: {high_score}", font=("Consolas", 14), fill="#ffff99")

    button_frame = tk.Frame(window, bg="#1b1b1b")
    button_frame.pack(pady=25)

    restart_btn = tk.Button(button_frame, text="Restart", font=("Consolas", 14),
                            bg="#00bfff", fg="white", width=10, command=start_game)
    restart_btn.grid(row=0, column=0, padx=15)

    menu_btn = tk.Button(button_frame, text="Menu", font=("Consolas", 14),
                         bg="#2ECC71", fg="white", width=10, command=show_menu)
    menu_btn.grid(row=0, column=1, padx=15)

    close_btn = tk.Button(button_frame, text="Close", font=("Consolas", 14),
                          bg="#ff4444", fg="white", width=10, command=window.destroy)
    close_btn.grid(row=0, column=2, padx=15)


# ======== Jalankan Game ========
window = tk.Tk()
window.resizable(False, False)
show_menu()
window.mainloop()
