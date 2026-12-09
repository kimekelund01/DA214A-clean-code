"""Tests for pig.game."""

# Test checklist

# New game
# [x] The first player starts.
# [x] All scores start at zero.
# [x] A new game is not over.
# [x] The default goal is 100.

# Rolling
# [x] Rolls from 2 to 6 add to the turn total.
# [x] Multiple rolls accumulate points.
# [x] Rolling a 1 resets the turn total and passes the turn.

# Holding
# [x] Holding adds the turn total to the score.
# [ ] Holding resets the turn total.
# [x] Holding without rolling passes the turn.
# [x] Turns cycle back to the first player.

# Winning
# [ ] Reaching the goal wins the game.
# [x] Rolling after the game is over raises an error.
# [x] Holding after the game is over raises an error.

# Invalid games and boundaries
# [x] Zero players are rejected.
# [x] One player is rejected.
# [x] Duplicate player names are rejected.
# [x] A goal below 1 is rejected.
# [x] A goal of 1 is allowed.

import pytest

from pig.game import PigGame


class FakeDie:
    """A stand-in for dice.Die whose rolls are given in advance."""

    def __init__(self, *values: int) -> None:
        self.values = list(values)

    def roll(self) -> int:
        return self.values.pop(0)


@pytest.fixture
def game():
    """A two-player game with a low goal, so that a few rolls can win it."""
    return PigGame(["Ada", "Bo"], goal=20)


def test_the_first_player_starts(game):
    # Assert
    assert game.player == "Ada"


def test_the_scores_start_at_zero(game):
    # Assert
    assert game.scores == {"Ada": 0, "Bo": 0}


def test_a_new_game_is_not_over(game):
    # Assert
    assert not game.is_over()


def test_the_goal_is_100_when_none_is_given():
    # Arrange
    game = PigGame(["Ada", "Bo"])

    # Assert
    assert game.goal == 100


@pytest.mark.parametrize("value", [2, 3, 4, 5, 6])
def test_a_roll_from_2_to_6_adds_to_the_turn_total(game, value):
    # Arrange
    game.die = FakeDie(value)

    # Act
    game.roll()

    # Assert
    assert game.turn_total == value


@pytest.mark.parametrize(
    ("rolls", "turn_total"),
    [
        ([4], 4),
        ([5, 3], 8),
        ([6, 6, 6], 18),
        ([2, 2, 2, 2, 2, 2], 12),
    ],
)
def test_rolls_add_up_to_the_turn_total(game, rolls, turn_total):
    # Arrange
    game.die = FakeDie(*rolls)

    # Act
    for _ in rolls:
        game.roll()

    # Assert
    assert game.turn_total == turn_total


def test_a_1_loses_the_turn_total_and_passes_the_turn(game):
    # Arrange
    game.die = FakeDie(5, 1)
    game.roll()

    # Act
    game.roll()

    # Assert
    assert game.turn_total == 0
    assert game.player == "Bo"


def test_a_hold_adds_the_turn_total_to_the_score(game):
    # Arrange
    game.die = FakeDie(5)
    game.roll()

    # Act
    game.hold()

    # Assert
    assert game.scores["Ada"] == 5


def test_a_hold_without_any_roll_passes_the_turn(game):
    # Act
    game.hold()

    # Assert
    assert game.scores["Ada"] == 0
    assert game.player == "Bo"


@pytest.mark.parametrize("count", [2, 3, 4])
def test_the_turn_goes_round_to_the_first_player_again(count):
    # Arrange
    players = [f"Player {n}" for n in range(1, count + 1)]
    game = PigGame(players)

    # Act
    for _ in range(count):
        game.hold()

    # Assert
    assert game.player == "Player 1"


def test_a_goal_of_1_is_allowed():
    # Arrange
    game = PigGame(["Ada", "Bo"], goal=1)

    # Assert
    assert game.goal == 1


@pytest.mark.parametrize(
    ("players", "goal", "message"),
    [
        (["Ada"], 100, "at least 2 players"),
        ([], 100, "at least 2 players"),
        (["Ada", "Ada"], 100, "different names"),
        (["Ada", "Bo"], 0, "at least 1"),
    ],
)
def test_a_new_game_that_cannot_be_created(players, goal, message):
    # Act and Assert
    with pytest.raises(ValueError, match=message):
        PigGame(players, goal=goal)


def test_no_roll_after_the_game_is_over(game):
    # Arrange
    game.die = FakeDie(6, 6, 6, 6)
    for _ in range(4):
        game.roll()
    game.hold()

    # Act and Assert
    with pytest.raises(RuntimeError, match="the game is over"):
        game.roll()


def test_no_hold_after_the_game_is_over(game):
    # Arrange
    game.die = FakeDie(6, 6, 6, 6)
    for _ in range(4):
        game.roll()
    game.hold()

    # Act and Assert
    with pytest.raises(RuntimeError, match="the game is over"):
        game.hold()


def test_a_score_exactly_at_the_goal_wins(game):
    # Arrange
    game.die = FakeDie(6, 6, 4, 4)
    for _ in range(4):
        game.roll()

    # Act
    game.hold()

    # Assert
    assert game.winner == "Ada"
