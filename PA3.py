"""
Program Name: Dice Make
Author: Kishan Atada
Purpose: simulate roling a physical die by generating random number between 1 and the number of sides
Starter Code: No starter code was used
Date: June 24, 2026

"""
import random 

class Die:
    def __init__(self,sides = 6):
        """Initialize the die with six sides by default."""
        self.sides = sides

    def roll_die(self):
        """Generate and print a random number from 1 for one die roll."""
        print(random.randint(1, self.sides))

six_sided_die = Die()
print('\tDefault sided die\n')
for i in range(10):
    six_sided_die.roll_die()

ten_sided_die = Die(10)
print('\tTen sided die')
for i in range(10):
    ten_sided_die.roll_die()


twenty_sided_die = Die(20)
print('\tTwenty sided die')
for i in range(10):
    twenty_sided_die.roll_die()