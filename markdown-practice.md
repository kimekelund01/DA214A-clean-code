# The dice example

## What it does
When executed the program rolls 5 dice, then calculates the total sum of the dice rolls, then displays the dice rolls and the sum. 

- `Die`: The `Die` class represents an individual die and handles all its rolling behaviour.
- `Hand`: The `Hand` class manages multiple dice, rolls them and then calculates their total. 

Then the file `src/dice/__main__.py` starts the program and prints the results.

**Source files:**
- [dice.py](src/dice/dice.py)
- [__main__.py](src/dice/__main__.py)

## The code

```python
def __init__(self, sides: int = 6, rng: random.Random | None = None) -> None:
    if sides < 2:
        raise ValueError(f"a die needs at least 2 sides, got {sides}")
    self.sides = sides
    self._rng = rng or random.Random()
    self.value: int | None = None
```
The constructor initializes a new `Die` object with six sides by default and an optional random number generator. The random generator is passed as an argument to add the option of making the outcome predictable to test the behaviour reliably. It's called dependency injection. 

`if sides < 2:` is input validation. It prevents the creation of a die with invalid numbers of sides. If only one side, then there can be only one outcome. The ability to specify different number of sides makes the code reusable.


## Measurements

| Method | Cyclomatic complexity | Cognitive complexity |
|--------|----------------------:|---------------------:|
| `Die.__init__()` | 3 |2 |
| `Hand.__init__()` | 3 |1 |
| `Hand.total()` | 3 |1 |
| `Hand.roll()` | 2 |0 |
| `Die.roll()` | 1 |0 |

I ran `uv run poe metrics` to execute Radon and Complexipy to get the measurments. Radon measures cyclomatic complexity, meaning the number of independent paths through the code. Complexipy measures cognitive complexity, meaning how difficult the codes logic is to understand. Since the cyclomatic scores were between 1 and 3 and the cognitive scores between 0 and 2, it suggests that all methods have relatively low complexity, and their logic is straightforward and easy to follow. 

## Test coverage

![Coverage report showing 100% test coverage and no missing statements in dice.py](img/coverage.png)

*Figure 1. Test coverage of dice.py.*

The coverage report shows 19 statements, all 19 were executed during testing. No missing statements, no partial branches. 100% coverage, however that doesn't guarantee that the code is free of bugs.
## Diagrams

### Class diagram

```mermaid
classDiagram
    class Die {
        +int sides
        +int value
        +roll() int
    }
    class Hand {
        +list dice
        +roll() list
        +total() int
    }
    Hand *-- Die : contains
```

### Flowchart
```mermaid
flowchart TD
    A[Start] --> B[Call main] --> C[Create Hand] --> D[Roll dice] --> E[Calculate total] --> F[Print result] --> G[End]
```
