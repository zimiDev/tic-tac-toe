# Tic-Tac-Toe — minimax upgrade

A dependency-free Python terminal game. Play another human, or practice against an optimal minimax opponent.

## Run
```sh
python3 tic-tac-toe.py
python3 tic-tac-toe.py --cpu
python3 -m unittest -v
```

Enter row and column numbers from 0 to 2. X starts. Invalid and occupied moves do not consume a turn. The CPU evaluates the full game tree, preferring earlier wins and later losses.

Learning focus: OOP, recursion, adversarial search, game-state validation and regression tests.

## Professional upgrade 2.0

Minimax uses a local transposition cache keyed by board, player and depth to avoid recomputing repeated positions. A regression test explores every legal human response against the deterministic CPU and checks that it never loses. The board is restored after each search.

Architecture: terminal input → validated board state → minimax search → move or terminal result.
