# Program 11: First-Order Logic to Conjunctive Normal Form (CNF)
# Uses NLTK's logic parser and skolemize() - install with: pip install nltk
# Yathin Dakshiraju (1BF24CS336) - Artificial Intelligence (23CS5PCAIN), BMSCE

from nltk.sem.logic import Expression
from nltk.sem.skolemize import skolemize

def convert_to_cnf(statement):
    expression = Expression.fromstring(statement)
    return skolemize(expression)

statement = input("Enter FOL statement: ")

cnf = convert_to_cnf(statement)

print("CNF:", cnf)
