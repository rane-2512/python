class student:
    def __init__(self, rno, name, marks):
        self.rollno = rno
        self.studentname = name
        self.studentmarks = marks

    def ave(self):
        return sum(self.studentmarks) / len(self.studentmarks)


a = student(1, "rama", [80, 53, 48, 56, 90])

print("Roll No:", a.rollno)
print("Student Name:", a.studentname)
print("Average Marks:", a.ave())
