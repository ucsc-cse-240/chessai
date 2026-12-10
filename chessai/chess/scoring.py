import typing

import chessai.chess.piece
import chessai.core.gamestate
import chessai.core.piece
import chessai.core.scoring
import chessai.core.types

PIECE_VALUES: dict[type[chessai.core.piece.Piece], float] = {
    chessai.chess.piece.Pawn: 1.0,
    chessai.chess.piece.Knight: 3.0,
    chessai.chess.piece.Bishop: 3.0,
    chessai.chess.piece.Rook: 5.0,
    chessai.chess.piece.Queen: 9.0,
    chessai.chess.piece.King: 0.0,
}

def material_rescore(state: chessai.core.gamestate.GameState,
        margin: float | str = 1.0,
        **kwargs: typing.Any,
        ) -> chessai.core.scoring.Score:
    """
    Preserve a normal win or loss; otherwise award a side ahead by `margin` pawns.

    A material difference smaller than the margin remains a tie.
    Kings do not count toward material.
    """

    (winners, score) = chessai.core.scoring.standard_rescore(state)
    if (len(winners) != 0):
        return (winners, score)

    minimum_margin = float(margin)
    if (minimum_margin < 0):
        raise ValueError(f"Material rescoring margin must be non-negative, found {minimum_margin}.")

    material = {
        chessai.core.types.Color.WHITE: 0.0,
        chessai.core.types.Color.BLACK: 0.0,
    }

    for rank_dict in state.board.pieces.values():
        for piece in rank_dict.values():
            material[piece.color] += PIECE_VALUES.get(type(piece), 0.0)

    difference = material[chessai.core.types.Color.WHITE] - material[chessai.core.types.Color.BLACK]
    if (difference >= minimum_margin):
        return ([chessai.core.types.Color.WHITE], 1.0)

    if (difference <= -minimum_margin):
        return ([chessai.core.types.Color.BLACK], 0.0)

    return ([], score)
