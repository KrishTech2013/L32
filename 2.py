class flashCards:
    def __init__(self,word,definition):
        self.word = word
        self.definition = definition
    def __str__(self):
        return self.word + "(" + self.definition + ")"
flash = []

while True:
    word = input("Enter a word: ")
    definition = input("Enter the definition: ")
    flash.append(flashCards(word,definition))
    for i in flash:
        print(">",i)
        option = int(input("Enter 0 if you want to add more cards, or 1 to stop: "))
        if option == 1:
            break
        