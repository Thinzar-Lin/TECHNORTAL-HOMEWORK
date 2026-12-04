class dog:
    species = "Canine"
    def __init__(self, name , age, eyes_color):
        self.name = name
        self.age = age
        self.eyesColor = eyes_color

dogOne = dog("Buddy",5,"brown")
dogTwo = dog("Huddy",6,"White")

print(f"The dog one name is {dogOne.name}")
print(f"Dog Two eyes Color is {dogTwo.eyesColor}")
print(f"{dogOne.name} eyes color is {dogOne.eyesColor}")
print(f"{dogTwo.name} eyes color is {dogTwo.eyesColor}")

