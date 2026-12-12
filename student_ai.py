"""
group name = 
Melika Jalali
AmirMohammad Biarson
Alireza Khademi
"""

import time
from math import inf
from base_ai import BaseAI
from board import Board

POSITION_WEIGHTS = (
    (100, -20, 10, 5, 5, 10, -20, 100),
    (-20, -50, -2, -2, -2, -2, -50, -20),
    (10, -2, 5, 1, 1, 5, -2, 10),
    (5, -2, 1, 0, 0, 1, -2, 5),
    (5, -2, 1, 0, 0, 1, -2, 5),
    (10, -2, 5, 1, 1, 5, -2, 10),
    (-20, -50, -2, -2, -2, -2, -50, -20),
    (100, -20, 10, 5, 5, 10, -20, 100),
)

class _SearchTimeout(Exception):
    pass

class StudentAI(BaseAI):
    def __init__(self, player_id: int):
        super().__init__(player_id)
        self.name = "Melika_Jalali/AmirMohammad_Biarson/Alireza_Khademi"
        self._deadline = None

    @staticmethod
    def _ordered_moves(moves, maximizing=True):
        return sorted(
            moves,
            key=lambda move: POSITION_WEIGHTS[move[0]][move[1]],
            reverse=maximizing,
        )

    @staticmethod
    def _stable_edge_discs(board: Board, player: int):
 
        grid = board.grid
        stable = set()
        corner_rays = (
            ((0, 0), ((0, 1), (1, 0))),
            ((0, 7), ((0, -1), (1, 0))),
            ((7, 0), ((0, 1), (-1, 0))),
            ((7, 7), ((0, -1), (-1, 0))),
        )

        for (corner_r, corner_c), directions in corner_rays:
            if grid[corner_r][corner_c] != player:
                continue

            stable.add((corner_r, corner_c))
            for dr, dc in directions:
                r, c = corner_r + dr, corner_c + dc
                while 0 <= r < 8 and 0 <= c < 8 and grid[r][c] == player:
                    stable.add((r, c))
                    r += dr
                    c += dc

        return stable

    @staticmethod
    def _edge_disc_count(board: Board, player: int) :
        grid = board.grid
        edge_squares = (
            [(0, c) for c in range(1, 7)]
            + [(7, c) for c in range(1, 7)]
            + [(r, 0) for r in range(1, 7)]
            + [(r, 7) for r in range(1, 7)]
        )
        return sum(1 for r, c in edge_squares if grid[r][c] == player)

    def _evaluate(self, board: Board) :
        opponent = 3 - self.player_id
        my_discs = 0
        opponent_discs = 0
        empty_squares = 0
        positional_score = 0

        for r in range(8):
            for c in range(8):
                piece = board.grid[r][c]
                if piece == 0:
                    empty_squares += 1
                elif piece == self.player_id:
                    my_discs += 1
                    positional_score += POSITION_WEIGHTS[r][c]
                elif piece == opponent:
                    opponent_discs += 1
                    positional_score -= POSITION_WEIGHTS[r][c]

        disc_difference = my_discs - opponent_discs

        if board.winner == "draw":
            return 0
        if board.winner is not None:
            if board.winner == self.player_id:
                return 100000 + disc_difference
            return -100000 + disc_difference

        my_legal_moves = len(board.legal_moves(self.player_id))
        opponent_legal_moves = len(board.legal_moves(opponent))
        mobility_difference = my_legal_moves - opponent_legal_moves

        my_stable = len(self._stable_edge_discs(board, self.player_id))
        opponent_stable = len(self._stable_edge_discs(board, opponent))
        stability_difference = my_stable - opponent_stable
        my_edge_discs = self._edge_disc_count(board, self.player_id)
        opponent_edge_discs = self._edge_disc_count(board, opponent)
        edge_difference = my_edge_discs - opponent_edge_discs

        if empty_squares > 40:
            mobility_weight, disc_weight = 8, 0.1
            stability_weight, edge_weight = 8, 2.0
        elif empty_squares > 20:
            mobility_weight, disc_weight = 6, 0.4
            stability_weight, edge_weight = 10, 2.5
        elif empty_squares > 10:
            mobility_weight, disc_weight = 4, 1.2
            stability_weight, edge_weight = 12, 3.0
        else:
            mobility_weight, disc_weight = 2, 4
            stability_weight, edge_weight = 14, 3.0

        return (
            positional_score
            + mobility_weight * mobility_difference
            + stability_weight * stability_difference
            + edge_weight * edge_difference
            + disc_weight * disc_difference
        )

    def _check_time(self):
        if self._deadline is not None and time.perf_counter() >= self._deadline:
            raise _SearchTimeout

    def _minimax(self, board: Board, depth: int):
        if depth <= 0 or board.game_over():
            return self._evaluate(board)

        moves = board.legal_moves()
        if not moves:
            return self._evaluate(board)

        maximizing = board.turn == self.player_id
        best_score = -inf if maximizing else inf

        for move in self._ordered_moves(moves, maximizing):
            child = board.copy()
            child.move(move)
            score = self._minimax(child, depth - 1)

            if maximizing:
                best_score = max(best_score, score)
            else:
                best_score = min(best_score, score)

        return best_score

    def _alphabeta(
        self, board: Board, depth: int, alpha: float, beta: float
    ) :
        self._check_time()

        if depth <= 0 or board.game_over():
            return self._evaluate(board)

        moves = board.legal_moves()
        if not moves:
            return self._evaluate(board)

        maximizing = board.turn == self.player_id
        best_score = -inf if maximizing else inf

        for move in self._ordered_moves(moves, maximizing):
            child = board.copy()
            child.move(move)
            score = self._alphabeta(child, depth - 1, alpha, beta)

            if maximizing:
                best_score = max(best_score, score)
                alpha = max(alpha, best_score)
            else:
                best_score = min(best_score, score)
                beta = min(beta, best_score)

            if alpha >= beta:
                break

        return best_score

    def _minimax_root(self, board: Board, legal_moves: list, depth: int):
        best_move = legal_moves[0]
        best_score = -inf

        for move in self._ordered_moves(legal_moves, maximizing=True):
            child = board.copy()
            child.move(move)
            score = self._minimax(child, depth - 1)

            if score > best_score:
                best_score = score
                best_move = move

        return best_move, best_score

    def _alphabeta_root(self, board: Board, legal_moves: list, depth: int):
        best_move = legal_moves[0]
        best_score = -inf
        alpha, beta = -inf, inf

        for move in self._ordered_moves(legal_moves, maximizing=True):
            self._check_time()
            child = board.copy()
            child.move(move)
            score = self._alphabeta(child, depth - 1, alpha, beta)

            if score > best_score:
                best_score = score
                best_move = move

            alpha = max(alpha, best_score)

        return best_move, best_score

    def choose_move(self, board: Board, legal_moves: list) :
        if not legal_moves:
            return None

        best_move = legal_moves[0]
        self._deadline = time.perf_counter() + 3.5

        try:
            for depth in range(1, 65):
                move, _ = self._alphabeta_root(board, legal_moves, depth)
                best_move = move
        except _SearchTimeout:
            pass
        finally:
            self._deadline = None

        return best_move
