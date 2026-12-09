# Exercise Notes – DA214A

## Exercise 01 – Lab environment

Completed. Development environment installed and verified.

## Exercise 02 – Get ready

### Question A
Which file in the dice package has no coverage at all, and why is that acceptable?

Answer: __main__.py has 0% coverage. The actual logic behind rolling the dice and calculating their total is implemented in dice.py, which already has 100% test coverage. Since __main__.py mainly starts the program and displays the result, 0% coverage is acceptable.

### Question B
Which function in the dice package is the most complex?

Answer: Die.__init__() is the most complex method, with a cognitive complexity score of 2, because it contains more decisions in its logic than the other methods. The if statement gives a decision: is the number of sides valid or not? Then the decision of whether to use the provided random generator or create a new one adds more complexity. Conditional statements like if and else, loops, nested conditions and logical operators (and, or) increase the complexity.




Exercise 4
When repeatedly entering r during gameplay, inputs are queued and executed in subsequent rounds, even after the computer's turn.