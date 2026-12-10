import typing

import edq.util.json

import chessai.core.action
import chessai.core.agent
import chessai.core.gamestate

class ScriptedAgent(chessai.core.agent.Agent):
    """
    An agent that has a specific set of actions that they will do in order.
    Once the actions are exhausted, they will just stop.
    This agent will try to take a scripted action even if it is illegal.

    This agent is particularly useful for things like replays.
    """

    def __init__(self,
            actions: str | list[chessai.core.action.Action] | None = None,
            **kwargs: typing.Any) -> None:
        super().__init__(**kwargs)

        if (actions is None):
            actions = []

        if (isinstance(actions, str)):
            ucis = edq.util.json.loads(actions)

            actions = []
            for uci in ucis:
                actions.append(chessai.core.action.from_uci(uci))

        self._actions: list[chessai.core.action.Action] = actions
        """ The scripted actions this agent will take. """

    def get_action(self, state: chessai.core.gamestate.GameState) -> chessai.core.action.Action:
        if (len(self._actions) > 0):
            return self._actions.pop(0)

        return chessai.core.action.NoneAction()
