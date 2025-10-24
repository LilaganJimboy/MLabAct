# coordinates.py
import math

# Task 2.1: Coordinate System with Tuples
def distance(p1, p2):
    return math.sqrt((p2[0] - p1[0]) ** 2 + (p2[1] - p1[1]) ** 2)

def midpoint(p1, p2):
    return ((p1[0] + p2[0]) / 2, (p1[1] + p2[1]) / 2)

# Sample points
A = (2, 3)
B = (5, 7)
C = (1, 9)

points = (A, B, C)
print("Points:", points)

print("Distance between A and B:", distance(A, B))
print("Midpoint between A and B:", midpoint(A, B))

# Demonstrate tuple immutability
try:
    A[0] = 10
except TypeError:
    print("\nError: Tuples are immutable!")

# Task 2.2: Unique Word Counter with Sets
text = "Python is a programming language. Python is easy to learn. Python is powerful."
words = text.lower().replace(".", "").split()
unique_words = set(words)

print("\nAll words:", words)
print("Unique words:", unique_words)
print("Total words:", len(words))
print("Unique word count:", len(unique_words))

# Frequency using dictionary for extra analysis
from collections import Counter
word_freq = Counter(words)
print("\nWord Frequencies:", word_freq)
print("Most common word:", word_freq.most_common(1)[0][0])
