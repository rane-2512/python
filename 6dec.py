class Parent:
    def display(self):
        print("This is parent class")

class Child(Parent):
    def show(self):
        print("This is child class")

a = Child()
a.display()
a.show()
