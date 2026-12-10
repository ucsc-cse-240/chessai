import math
import numbers
import typing

import chessai.core.gamestate
import chessai.core.types

Score = tuple[list[chessai.core.types.Color], float]
""" The winners and score assigned after a game has already ended. """

@typing.runtime_checkable
class RescoreMethod(typing.Protocol):
    """
    A callable that assigns an outcome to a completed game state.

    Rescoring never affects when a game ends.
    A method receives the final state and returns (winners, score),
    where winners is a list of zero or more team colors and score is a finite numeric value.
    An empty winners list is a tie.
    Extra keyword arguments may be supplied through `--rescore-arg` CLI option.
    """

    def __call__(self,
            state: chessai.core.gamestate.GameState,
            **kwargs: typing.Any,
            ) -> Score:
        ...

def standard_rescore(state: chessai.core.gamestate.GameState, **kwargs: typing.Any) -> Score:
    """ Use the game's normal completion rules, including variant-specific rules. """

    del kwargs
    return state.game_complete()

def validate_rescore_method(method: typing.Any) -> RescoreMethod:
    """ Validate that a reflected rescoring method can be called. """

    if (not isinstance(method, RescoreMethod)):
        raise ValueError(f"Rescoring method must be callable, found '{type(method)}'.")

    return method

def validate_score(score: typing.Any) -> Score:
    """ Validate and normalize a score returned from a rescoring method. """

    if ((not isinstance(score, tuple)) or (len(score) != 2)):
        raise ValueError('Rescoring methods must return (winners, score).')

    (winners, numeric_score) = score
    if (not isinstance(winners, list)):
        raise ValueError('Rescoring method winners must be a list of team colors.')

    if (any(not isinstance(winner, chessai.core.types.Color) for winner in winners)):
        raise ValueError('Rescoring method winners must contain only chessai.core.types.Color values.')

    if (len(set(winners)) != len(winners)):
        raise ValueError('Rescoring method winners cannot contain duplicates.')

    if ((not isinstance(numeric_score, numbers.Real)) or (not math.isfinite(numeric_score))):
        raise ValueError('Rescoring method score must be a finite number.')

    return (winners, float(numeric_score))
