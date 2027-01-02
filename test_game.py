import runpy
import unittest

Game = runpy.run_path("tic-tac-toe.py")["TicTacToe"]


class GameTests(unittest.TestCase):
    def test_invalid_and_occupied_moves(self):
        game = Game()
        with self.assertRaises(ValueError):
            game.make_move(-1, 0)
        game.make_move(0, 0)
        with self.assertRaises(ValueError):
            game.make_move(0, 0)

    def test_all_winning_lines(self):
        for line in [[(r,c) for c in range(3)] for r in range(3)] + [
            [(r,c) for r in range(3)] for c in range(3)] + [
            [(i,i) for i in range(3)], [(i,2-i) for i in range(3)]]:
            game = Game()
            for r,c in line:
                game.board[r][c] = "X"
            self.assertTrue(game.is_winner("X"))
            self.assertFalse(game.is_draw())
            self.assertIsNone(game.best_move())

    def test_draw(self):
        game = Game()
        game.board = [list("XOX"), list("XOO"), list("OXX")]
        self.assertTrue(game.is_draw())
        self.assertIsNone(game.best_move())

    def test_minimax_wins_and_blocks_without_mutation(self):
        game = Game()
        game.current = "O"
        game.board = [list("OO "), list("XX "), list("   ")]
        before = [row[:] for row in game.board]
        self.assertEqual(game.best_move(), (0, 2))
        self.assertEqual(game.board, before)
        game.board = [list("XX "), list(" O "), list("   ")]
        self.assertEqual(game.best_move(), (0,2))

    def test_cpu_never_loses_against_any_human_move(self):
        game = Game()
        def explore():
            if game.is_winner("X"):
                self.fail("Optimal CPU lost")
            if game.is_winner("O") or game.is_draw():
                return
            moves = [game.best_move()] if game.current == "O" else game.available()
            for r, c in moves:
                game.make_move(r, c)
                game.switch_player()
                explore()
                game.switch_player()
                game.board[r][c] = " "
        explore()
