import tkinter as tk
import random

class GreedySnakeGame:
    def __init__(self, root, rows=20, cols=20, cell_size=25):
        self.root = root
        self.rows = rows
        self.cols = cols
        self.cell_size = cell_size
        self.running = False
        self.paused = False

        # 🎨 Pastel Color Palette
        self.bg_color = "#D8BFD8"      # darker pastel lavender (thistle)
        self.snake_head_color = "#FF1493"  # deep pink for head
        self.snake_body_color = "#FF69B4"  # hot pink for body
        self.food_color = "#87CEEB"        # sky pastel blue

        # 🪟 Setup canvas
        self.canvas = tk.Canvas(root, width=cols * cell_size, height=rows * cell_size,
                                bg=self.bg_color, highlightthickness=0)
        self.canvas.pack(pady=10)

        # 🎛️ Button frame
        button_frame = tk.Frame(root, bg=self.bg_color)
        button_frame.pack()

        self.start_btn = tk.Button(button_frame, text="▶ Start", font=("Arial", 12, "bold"),
                                   bg="#CBA0DD", fg="white", relief="raised", command=self.start_game)
        self.start_btn.pack(side=tk.LEFT, padx=10, pady=5)

        self.stop_btn = tk.Button(button_frame, text="⏹ Stop", font=("Arial", 12, "bold"),
                                  bg="#C71585", fg="white", relief="raised", command=self.stop_game)
        self.stop_btn.pack(side=tk.LEFT, padx=10, pady=5)

        self.resume_btn = tk.Button(button_frame, text="🔁 Resume", font=("Arial", 12, "bold"),
                                    bg="#DB7093", fg="white", relief="raised", command=self.resume_game)
        self.resume_btn.pack(side=tk.LEFT, padx=10, pady=5)

        # 🧩 Initialize game state
        self.snake = [(rows // 2, cols // 2)]
        self.food = self.place_food()

        self.update_display()

    def place_food(self):
        while True:
            fx, fy = random.randint(0, self.rows - 1), random.randint(0, self.cols - 1)
            if (fx, fy) not in self.snake:
                return (fx, fy)

    def draw_cell(self, x, y, color):
        x1, y1 = y * self.cell_size, x * self.cell_size
        x2, y2 = x1 + self.cell_size, y1 + self.cell_size
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=color, outline=self.bg_color)

    def update_display(self):
        self.canvas.delete("all")

        # Draw snake (head darker)
        for i, (x, y) in enumerate(self.snake):
            color = self.snake_head_color if i == 0 else self.snake_body_color
            self.draw_cell(x, y, color)

        # Draw food
        fx, fy = self.food
        self.draw_cell(fx, fy, self.food_color)

        self.root.update_idletasks()

    def manhattan_distance(self, p1, p2):
        return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

    def greedy_move(self):
        head = self.snake[0]
        possible_moves = [
            (head[0] - 1, head[1]),  # up
            (head[0] + 1, head[1]),  # down
            (head[0], head[1] - 1),  # left
            (head[0], head[1] + 1)   # right
        ]

        valid_moves = [
            move for move in possible_moves
            if 0 <= move[0] < self.rows and 0 <= move[1] < self.cols
        ]

        next_move = min(valid_moves, key=lambda move: self.manhattan_distance(move, self.food))
        return next_move

    def game_loop(self):
        if not self.running or self.paused:
            return

        next_move = self.greedy_move()
        self.snake.insert(0, next_move)

        # Eat food
        if next_move == self.food:
            self.food = self.place_food()
        else:
            self.snake.pop()

        # Collision detection
        if len(self.snake) != len(set(self.snake)):
            self.running = False
            self.canvas.create_text(self.cols * self.cell_size // 2,
                                    self.rows * self.cell_size // 2,
                                    text="💔 Snake Collided!\nGame Over",
                                    fill="#C71585",
                                    font=("Arial", 18, "bold"))
            return

        self.update_display()
        self.root.after(200, self.game_loop)

    def start_game(self):
        if not self.running:
            self.running = True
            self.paused = False
            self.snake = [(self.rows // 2, self.cols // 2)]
            self.food = self.place_food()
            self.update_display()
            self.game_loop()

    def stop_game(self):
        if self.running:
            self.paused = True
            self.canvas.create_text(self.cols * self.cell_size // 2,
                                    self.rows * self.cell_size // 2,
                                    text="⏸ Game Paused",
                                    fill="#C71585",
                                    font=("Arial", 18, "bold"))

    def resume_game(self):
        if self.running and self.paused:
            self.paused = False
            self.canvas.delete("all")
            self.update_display()
            self.game_loop()

# -------------------------------
# Run the Game
# -------------------------------
if __name__ == "__main__":
    root = tk.Tk()
    root.title("🐍 Greedy Snake - Pastel Violet Edition (DAA Project)")
    root.configure(bg="#D8BFD8")
    game = GreedySnakeGame(root)
    root.mainloop()