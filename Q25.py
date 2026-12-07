# battery and mobile 
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')


class battery:
    def __init__(self,mah,level = 100):
        self.mah = mah
        self.level = level
    def check(self):
        if self.level < 20:
            return "low battery"
        return "fine"
    def __str__(self):
        return f'Battery: {self.mah}mAh, Level: {self.level}'

class mobile:
    def __init__(self,model,mah =5000):
        self.model = model
        self.mah = battery(mah)   #~ object with another class

    def drain(self, d = 15):
        self.mah.level -= d
        if self.mah.level < 0:
            self.mah.level = 0

    def boost(self, b = 10):
        self.mah.level += b
        if self.mah.level > 100:
            self.mah.level = 100

    def __str__(self):
        return f'Mobile Model: {self.model} and battery :{self.mah}'

m1 = mobile("Samsung", 8000)
print(m1,"|",m1.mah.check())
m1.drain(85)
print(m1,"|",m1.mah.check())
m1.boost(20)
print(m1,"|",m1.mah.check())