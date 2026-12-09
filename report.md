# My view on clean code: *a title of your own*

<!--
The template for your report in Assignment 3: copy it to report.md in the root of your repo and write there, never
in this file. Keep the headings. Replace each comment with your text.

You write the report as you go: most exercises end with a step "Your findings on ..." that tells you which chapter
to add a few lines to. Bullets are fine while you work; rewrite them into prose before you hand in.

Every claim about your own work needs evidence that only you have: a commit (its SHA, linked), a line of code, a
number you measured, a mistake you made. A general definition without an example of your own does not count.

doc/writing-the-report.md explains what each part should contain, and how it is graded.
-->

- **Name:** *Kim Ekelund*
- **Email:** *kim.ekelund0005@stud.hkr.se*
- **Education program:** *Software Development*
- **Group in Assignment 2:** *the group, and a link to its repo*
- **Video:** *link to your video, 5 to 7 minutes*

## 1 What I think clean code is, version 1

I think clean code should have a very clear structure and always use appropriate and descriptive variables and method names. For example, instead of making a method like this:
```python
def calc(x, y):
    return x * y
```
We can include descriptive names to make the code understandable without extra explaining:
```python
def calculate_total_price(price, quantity):
    return price * quantity
```
Comments where explinations are necessary is also a big part of clean code in my opinion. 

A great example of clean code, based on testability, is the constructor in the `Die` class. 
```python
def __init__(self, sides: int = 6,
    rng: random.Random | None = None):
```
The constructor allows us to supply our own random number generator. This is called dependency injection and it makes testing easier since we can control the randomness and obtain results that we can reproduce. If we couldn't add our own random number generator, it would be more difficult to control the results during testing.

Another important aspect of clean code, in my opinion, is maintainability. Avoiding duplicated code reduces the number of places that need to be updated when something changes. Dividing larger methods into smaller methods with specific responsibilities also makes it easier to locate problems and modify specific parts of the code without affecting unrelated functionality.


## 2 The project and its tools

Tools:
- uv
- poe
- ruff
- pytest
- coverage


### What I did

I used `uv sync` to install dependencies and create a virtual environment.
Used `poe` to simplify running tests, checking code quality and measuring coverage. 

Used pytest to run the existing 31 tests, then I added my own test to verify that creating a `Hand()` without arguments produces five dice by default, ran the test successfully and then changed the number of dice from 5 to 4 to intentionally make the test fail, then changed it back to 5. All 32 tests passed after I restored the number. 

I used coverage to measure `dice.py`, which showed 100% coverage and I used Ruff to check code formating and linting. 

### An open question
To what extent can automated tools guarantee code quality and when is manual code inspection necessary?

### What I think now
I think `poe` is usefull since it allows me to run multiple checks through only one command, like `uv run poe check`.

I would probably continue using pytest in future projects since automated testing makes it easier to spot errors when modifying the code. 

Although I got 100% coverage in `dice.py`, it doesn't guarantee that the code is free from bugs. Automated tools are ofcourse very usefull for detecting problems, but I still need to evaluate the readability, structure and the program behaviour myself. 

## 3 Unit tests

<!-- Writing tests: what to test, arrange-act-assert, fixtures, parametrize, coverage and what it does not show. -->

### What I did
- Used pytest to test the rules of Pig.
- Used fixtures to create a fresh game for each test. 
- Used `FakeDie` to control randomness.
- Used parametrization to test multiple scenarios without duplicating code. 
- Used `pytest.raises` to test exceptions.
- Got 100% coverage iwth all 41 statements executed.
- Found a bug where reaching exactly 20 points did not win the game
- Fixed bug by changing an `>` to a `>=`, resulting in 27 passing Pig tests. 
### An open question
What does 100 % coverage tell you, and what does it not? Is a low coverage more or less informative than a high?
### What I think now
I think test coverage is useful for identifying which parts of the code have not been tested. However, even though I achieved 100% coverage in `game.py,` there was still a bug when a player reached exactly 20 points. This made me realise the importance of testing boundary values rather than just aiming for high coverage.

I also think writing a test before fixing a bug is a useful approach, since seeing the test fail first confirms that it actually detects the problem.
## 4 TDD

<!-- Test-driven development: red, green, refactor, and what it did to your code and the way you worked. -->

### What I did

### An open question

### What I think now

## 5 Code that is hard to test

<!--
Code that was not written to be tested: what made it hard (input, output, randomness, time, globals),
characterisation tests, seams, test doubles and monkeypatch.
-->

### What I did

### An open question

### What I think now

## 6 Clean code

<!-- Names, functions, structure, smells and refactorings: the code you made cleaner, and the rules you broke. -->

### What I did

### An open question

### What I think now

## 7 Metrics

<!-- The numbers from ruff, radon, complexipy and coverage: what they showed, and what they did not. -->

### What I did

### An open question

### What I think now

## 8 Teamwork in Assignment 2

<!--
What you saw of your own and your group's work: what was hard or a challenge, in the code and between you, and a
part of your own work you are pleased with. From your diary and the group's history.
-->

## 9 My own refactoring

<!--
A small refactoring of your own, in this repo: the code before, the tests you put around it first, the steps, and
the code after, measured before and after. Link the commits, and the tags before and after.
-->

## 10 The whole quiz

<!--
For grade 4 and 5: the rest of the quiz after chapter 9, under test and refactored, both bugs fixed test first,
measured before and after. If you aim for grade 3, write "Not done." here.
-->

## 11 What I think clean code is, version 2

<!--
Written last. What you think clean code is now, set next to version 1: what changed, what did not, and why. Point to
the chapters that changed your mind.
-->

## 12 References

<!-- The sources you refer to in the text: at least one from the course and one from outside it. -->
