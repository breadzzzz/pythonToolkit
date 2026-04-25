##Sources used: learnPython.org
    #for last section probability and combinatrics, I used some inspirations from the randomness and python website from one of our activities
    #: https://python-course.eu/numerical-programming/python-random-numbers-and-probability.php
    #however I couldn't install NumPy package on this computer :(

import os
import math
import random #switched from numpy
from collections import deque
from itertools import permutations, combinations

#clear cli to clear the command line after accessing a new part of the menu
def clearCLI():
    os.system('cls' if os.name == 'nt' else 'clear') 

#function esc plan ended up being not necessary
def escPlan():
    userInput = input("\nReturn to main menu? (Y/N): ").strip().upper()
    if userInput == 'Y':
        clearCLI()
        showMenu()


# A Logic & Truth Tables
def truthTablePlan():
    print("\n── Logic & Truth Tables ──")
    print("1: Truth table generator for a logical expression")
    print("2: Logical equivalence evaluator")
    print("E: Back to main menu")

    choice = input("\nSelect: ").strip().upper()

    if choice == '1':
    
        input1 = input("What is the first letter you would you like to compare?")
        input2 = input("What is the second letter?")
        
        expression = input("Expression to use:")

 # [Truth Table]
    # #Program generates a truth table based on two inputs prompted from the user
    #defines truth table function with 3 arguments, the expression type and the input characters, all supplies by the user
        def truthTablegen(expression, input1, input2):
            print("\n  Truth Table:")
            print("  --------------------")
            print("  | "+ input1 +"   | "+ input2 +"    | "+ expression +"     |")
            print("  --------------------")
            #establishes both inputs as A and B in the logical expression
            for A in [True, False]:
                for B in [True, False]:
                    values = {
                        input1: A,
                        input2: B
                    }
                    full_expression = input1 + " " + expression + " " + input2
                    #evaluates the the logical expression to be true or falce
                    x = eval(full_expression, {}, values)
                    print("  |", A, "|", B, "|", x, "|")
                    print("  ---------------------")

        truthTablegen(expression, input1, input2)
        #sidenote: I understand eval may be not the best to use for this program if user enters a wrong input, so this should be noted


    elif choice == '2':
        #program purpose: user can input two logical expressions and verify whether they are logically equivalent 
        print("\nAvailable variables: p, q, r")
        #expr1 and 2 allow user to input their logical expressions
        expr1 = input("Expression 1: ").strip()
        expr2 = input("Expression 2: ").strip()
        equivalent = True
        #simply verifying if each element is the same or not and their operator
        for p in [True, False]:
            for q in [True, False]:
                for r in [True, False]:
                    #if the evaluation between both expressions is not true, falso so print No
                    if eval(expr1) != eval(expr2):
                        equivalent = False
        print(f"\n  Logically equivalent: {'Yes' if equivalent else 'No'}")


    elif choice == 'E':
        escPlan()
        return

    input("\nPress Enter to continue...")
    truthTablePlan()


# starting mod b : sets N relations module

def setsNrelations():
    print("\n── Sets & Relations ──")
    print("1: Make and Modify Sets")
    print("2: Union, intersection, and difference")
    print("3: Analyze a relation (reflexive, symmetric, transitive)")
    print("E: Back to main menu")

    choice = input("\nSelect: ").strip().upper()

    if choice == '1':
        #now beginning how user can add and manipulate sets program
        unmanip = input("Enter elements for your set (space-separated): ").split()
        #prompts for user to enter a set
        userSub = set(unmanip)
        print(f"\n  Your set: {userSub}")
        #user can add elements
        element = input("  Add an element: ").strip()
        userSub.add(element)
        print(f"  After add: {userSub}")
        #remove elements
        element = input("  Remove an element: ").strip()
        userSub.discard(element)
        print(f"  After remove: {userSub}")

#from the sets and relations table from our textbook, this section simply takes an input of elements and displays 
    elif choice == '2':
        #set A and B are just input veriables to store users set A and B
        setA = input("Set A elements (space-separated): ").split()
        setB = input("Set B elements (space-separated): ").split()
        #A, B, declared sets A and B
        A, B = set(setA), set(setB)
        print(f"\n  A = {A}")
        print(f"  B = {B}\n")
        #after printing sets now prints the set theory notation definitions of the users sets, implemented on their sets
        print(f"Union of A and B                |   A ∪ B  = {A | B}") #union of a and B 
        print(f"Intersection of A and B         |   A ∩ B  = {A & B}")
        print(f"All elements of A not in B      |   A - B  = {A - B}")
        print(f"All elements of B not in A      |   B - A  = {B - A}")
        print(f"Complement B union Complement A |   Ā ∪ B  = {A ^ B}") #could not add a bar on B 

    elif choice == '3':
        #relation pairs section
        #programs goal is to determine whether relation pairs are reflexive transitive or symmetric
        print("Enter relation pairs e.g.  1,1 1,2 2,2")
        #userPair so user can input their relation pairs
        userPair = input("Pairs: ").strip().split()
        #leave pairs as an open array
        pairs = []
        elements = set()
        for token in userPair:
            #simply splits up the elements in the relation set by commas here
            a, b = token.split(",")
            pairs.append((a.strip(), b.strip()))
            elements.update([a.strip(), b.strip()])
        pair_set = set(pairs)
        #this section determines the logic for transitive reflexive and symmetric relations
        reflexive  = all((x, x) in pair_set for x in elements) #this means all element pairs in the set with equal values 
        symmetric  = all((b, a) in pair_set for (a, b) in pairs) # all element pairs with reversal pairs present in the relation
        transitive = all(
            (a, d) in pair_set
            for (a, b) in pairs
            for (c, d) in pairs
            if b == c
        ) # 
        #prints the decided categories
        print(f"\n  Reflexive:  {'Yes' if reflexive  else 'No'}")
        print(f"  Symmetric:  {'Yes' if symmetric  else 'No'}")
        print(f"  Transitive: {'Yes' if transitive else 'No'}")
        #if all conditions for reflexive symmetric and transitive are satisfied print to user they have an equivalence relation
        if reflexive and symmetric and transitive:
            print("  → Equivalence Relation!")

    elif choice == 'E':
        escPlan()
        return

    input("\nPress Enter to continue...")
    setsNrelations()


# C: Algorithoms

#defining the sub menu opening menu for alorithms, I named it recursion because the menu itself is also an example of an algorithm :)
def recursion():
    print("\n── Algorithms ──")
    print("1: Euclidean GCD")
    print("2: Fibonacci sequence")
    print("E: Back to main menu")

    choice = input("\nSelect: ").strip().upper()


    if choice == '1':
            #defining function for euclidean algorithm to find the greatest common denominator
        def euclidean_algorithm(a, b): 
            while b != 0: #to keep from dividing by 0
                z = a // b 
                r = a % b
                print(a, "=", b, "*", z, "+", r)
                a = b
                b = r
            return a 
                
            #establish user input and prompt user for both numbers
        x = int(input("Enter the first number: ")) 
        y = int(input("Enter the second number: ")) 

            #Run function and display GCD
        print("Therefore...\nThe GCD is:", euclidean_algorithm(x, y))
        

      
    if choice == '2':
          #Fibonacci Sequence with recursion
        print("Welcome to the Fibonacci Sequence generator!\nWe ask that you supply a base case and we'll generate a sequence up to that point.")
        def fib_sequence(n):
            if n == 0:
                return 0
            elif n == 1:
                return 1
            else:
            # this return returns the term before target term and the 2nd terms before target to produce the next term in the Fib sequence
                return fib_sequence(n - 1) + fib_sequence(n - 2) 
            
            #function that prints the fibonacci sequence using recursion
        def print_fib(n, i=0):
            if i >= n:
                return
            if i == n - 1:
                print(fib_sequence(i), end="")
            else:
                print(fib_sequence(i), end=", ")
                print_fib(n, i + 1)

        n = int(input("\nPlease enter an n value: "))
        print("Fibonacci sequence up to", n ,"terms: ", end="")
        print_fib(n)
        print()


    if choice == 'E':
        escPlan()
        return

    input("\nPress Enter to continue...")
    recursion()


# D Probability and Combinatrics

def combino():
    #function combino is the function menu which runs the following probability and combinatrics applications:
    print("\n── Probability & Combinatorics ──")
    print("1: Permutations")
    print("2: Combinations")
    print("3: Some theoretical and simulated probability Examples")
    print("E: Back to main menu")

    choice = input("\nSelect: ").strip().upper()

    if choice == '1':
        #permutations are defined by n! / (n-r)!
        n = int(input("  n = "))
        r = int(input("  r = "))
        print(f"  P({n},{r}) = {math.perm(n, r)}")
        if n <= 5:
            print(f"  All permutations: {list(permutations(range(1, n+1), r))}")

    if choice == '2':
        #combinations are defined by n!/ (r!(n-r)!)
        n = int(input("  n = "))
        r = int(input("  r = "))
        print(f"  C({n},{r}) = {math.comb(n, r)}")
        if n <= 8:
            print(f"  All combinations: {list(combinations(range(1, n+1), r))}")

    if choice == '3':
        #for simulations and probability I will do a die simulation and a poker simulation

        sides  = int(input("  Die sides (e.g. 6): "))
        target = int(input(f"  Target value (1–{sides}): "))
        trials = int(input("  Number of rolls to simulate: "))

        #rolls similar to die example: [ random.randint(1, 6) for _ in range(15) ] however it saves rolls
        rolls = [random.randint(1, sides) for _ in range(trials)]
        #hits = sum(1 for _ in range(trials) if random.randint(1, sides) == target)

        hits = rolls.count(target) # counting in python activity

        theoretical = 1 / sides
        simulated   = hits / trials
        #prints the theoretical percentage, simulated percentage
        print(f"\n  Theoretical: {theoretical:.4f} ({100*theoretical:.2f}%)")
        print(f"  Simulated:   {simulated:.4f} ({100*simulated:.2f}%) over {trials} rolls")
        #prints the difference between the theoretical and the simulated
        print(f"  Difference:  {abs(theoretical - simulated):.4f}")


    if choice == 'E':
        escPlan()
        return

    input("\nPress Enter to continue...")
    combino()


# function show menu defines an opening function for the program that displays all the subsectioned modules in the discrete structures toolkit
def showMenu():
    clearCLI()
    print("Discrete Structures Toolkit:")
    print("\n Please choose a subplan:")
    print("A: Logic & Truth Tables")
    print("B: Sets & Relations")
    print("C: Algorithms")
    print("D: Probability & Combinatorics")
    print("\nQ: Quit")
 
 #prompts user for selection of modules to choose from
    userInput = input("\nSelect a module (A/B/C/D) or Q to quit: ").strip().upper()

#setting routes for each available user input
    if userInput == 'A':
        truthTablePlan()
    elif userInput == 'B':
        setsNrelations()
    elif userInput == 'C':
        recursion()
    elif userInput == 'D':
        combino()
    elif userInput == 'Q':
        print("\nExited toolkit")
    else:
        print("  Invalid choice, try again.")
        showMenu()

#calls the function/ function call
showMenu()