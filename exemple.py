ch = "texte"
print(ch)
classe = "3A10"
if classe == "3A10":
    print("la classe est 3A10")
else :
    print("la classe n'est pas 3A10")

class Person:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def greet(self):
        print(f"Bonjour, je m'appelle {self.nom} et j'ai {self.age} ans.")

person1 = Person("Alice", 30)
person1.greet()

class Student(Person):
    def __init__(self, nom, age, student_id):
        super().__init__(nom, age)
        self.student_id = student_id

    def greet(self):
        print(f"Bonjour, je m'appelle {self.nom}, j'ai {self.age} ans et mon ID étudiant est {self.student_id}.")


student1 = Student("Bob", 20, "S12345")
student1.greet()