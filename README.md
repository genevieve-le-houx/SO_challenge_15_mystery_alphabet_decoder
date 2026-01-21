# Stackoverflow Challenge #15: Mystery Alphabet Decoder

This is my submission to Stackoverflow challenge #15: Mystery Alphabet Decoder

https://stackoverflow.com/beta/challenges/79866337/challenge-15-mystery-alphabet-decoder

The goal is to find the alphabetical order of letters of a mystery alphabet, given a list of alphabetically sorted words. 
The words are in the file ``words.txt``
The letters in this alphabet are symbols.

# Approach
My approach is done iteratively. Each iteration sort the list the best possible way, until an iteration have not changed anything. 
Thus, we confirm that the order is correct and confirm we have converged to the solution.

The initial list is done by using the first letter of word to give an approximation of the initial order. Symbols that are not the first "letter" are then added to the list. 

During an iteration, we compare word two by two, then compare the words letters by letters. The first different letter of each word gives a clue for the order of these letters. We can then adjust the list accordingly.

For example, taking the first 2 words:

- ⪏⊕⪏⊥⊛
- ⪏⊕⇲⊢⪏

The first differents letters are "⪏" and "⇲", so we know that "⇲" comes after "⪏".


# Execution

The code is done using Python 3.14.2. To execute, simply run main.py. No library needed.
