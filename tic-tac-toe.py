"""Two-player terminal game with optional minimax opponent."""
import argparse


class TicTacToe:
    def __init__(self):
        self.board = [[" "] * 3 for _ in range(3)]
        self.current = "X"

    def display(self):
        print("\n" + "\n---------\n".join(" | ".join(row) for row in self.board) + "\n")

    def is_winner(self, player):
        lines = self.board + [list(col) for col in zip(*self.board)]
        lines += [[self.board[i][i] for i in range(3)],
                  [self.board[i][2-i] for i in range(3)]]
        return any(all(cell == player for cell in line) for line in lines)

    def is_draw(self):
        return not any(" " in row for row in self.board) and not any(
            self.is_winner(p) for p in ("X", "O"))

    def is_valid_move(self, r, c):
        return (0 <= r < 3 and 0 <= c < 3 and self.board[r][c] == " "
                and not any(self.is_winner(p) for p in ("X", "O")))

    def make_move(self, r, c):
        if not self.is_valid_move(r, c):
            raise ValueError("Invalid or occupied position")
        self.board[r][c] = self.current

    def switch_player(self):
        self.current = "O" if self.current == "X" else "X"

    def available(self):
        return [(r,c) for r in range(3) for c in range(3) if self.board[r][c] == " "]

    def best_move(self):
        """Return an optimal move for the current player; never change the board."""
        root = self.current
        other = "X" if root == "O" else "O"

        cache = {}

        def score(turn, depth):
            if self.is_winner(root):
                return 10-depth
            if self.is_winner(other):
                return depth-10
            moves = self.available()
            if not moves:
                return 0
            key = (tuple(tuple(row) for row in self.board), turn, depth)
            if key in cache:
                return cache[key]
            values = []
            for r,c in moves:
                self.board[r][c] = turn
                values.append(score(other if turn == root else root, depth+1))
                self.board[r][c] = " "
            cache[key] = max(values) if turn == root else min(values)
            return cache[key]

        if self.is_winner(root) or self.is_winner(other) or not self.available():
            return None
        best, value = None, -100
        for r,c in self.available():
            self.board[r][c] = root
            result = score(other, 1)
            self.board[r][c] = " "
            if result > value:
                best, value = (r,c), result
        return best

    def play(self, cpu=False):
        print("Welcome to Tic-Tac-Toe!")
        while True:
            self.display()
            print(f"Player {self.current}'s turn.")
            try:
                if cpu and self.current == "O":
                    r,c = self.best_move()
                else:
                    r = int(input("Row (0-2): "))
                    c = int(input("Column (0-2): "))
                self.make_move(r,c)
            except ValueError:
                print("Invalid or occupied position. Try again.")
                continue
            except (EOFError, KeyboardInterrupt):
                print("\nGame ended.")
                return
            if self.is_winner(self.current) or self.is_draw():
                self.display()
                print(f"Player {self.current} wins!" if self.is_winner(self.current) else "It's a draw!")
                return
            self.switch_player()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cpu", action="store_true", help="play against minimax")
    TicTacToe().play(parser.parse_args().cpu)
