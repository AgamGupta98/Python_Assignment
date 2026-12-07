# using string
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')

class me:
    def __init__(self,name,age):
        self.name = name 
        self.age = age

    def __str__(self):
        return(f"Name: {self.name}, Age: {self.age}")


n1 = me('agam',21)
print(n1) 
