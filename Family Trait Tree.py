class FamilyMember:
    def __init__ (self, eye_colour, height):
        self.eye_colour = eye_colour
        self.height = height

    def ShowTraits(self):
        print("The eye colour is:",self.eye_colour)
        print("The height is: ", self.height)

class Kid(FamilyMember):

    def __init__(self, name, age, eye_colour, height):
        self.name = name
        self.age = age
        super().__init__(eye_colour, height)

    def ShowTraits(self):
        print("The name is:",self.name)
        print("The age is:", self.age)
        super().ShowTraits()

    def favorite_thing(self):
        po = input("What is your favorite thing to do?")
        print("Favortie thing to do is",po)

object_1 = Kid("Billy",14,"Blue",184)
object_1.ShowTraits()
object_1.favorite_thing()
print(issubclass(Kid,FamilyMember))

    


        
    
    
    