import random

class fruit:
    def __init__(self):
        self.fruits = {"apple":"red", "banana":"yellow", "grape":"purple", "orange":"orange", "kiwi":"brown"}
    def quiz(self):
        while True:
            fruit, color = random.choice(list(self.fruits.items()))
            answer = input(f"What is the color of a {fruit}? ")
            if answer.lower() == color:
                print("Correct!")
            else:
                print(f"Wrong! The correct answer is {color}.")
            option = int(input("Enter 0 to continue or 1 to stop: "))
            if option == 1:
                break
fruits_quiz = fruit()
fruits_quiz.quiz()