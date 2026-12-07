# using class using str
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')


class student:
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks

    def has_passed(self):
        return self.marks >= 33 #~$ return true or false

    def __str__(self):
        status = "Pass" if self.has_passed() else "Fail"
        return (f'Name: {self.name}, Roll No: {self.roll_no}, Marks: {self.marks}, Status: {status}')

n1 = student("Agam", 21, 25)
n2 = student("Ananya", 12, 95)
print(n1)
print(n2)
