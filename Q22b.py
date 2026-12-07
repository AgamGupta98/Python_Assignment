# part 2 bank class
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')


class bank:
    def __init__(self, name, acc_no, balance=1000):
        self.name = name
        self.acc_no = acc_no
        self.balance = balance
        self.trans = []

    def bank_info(self):
        print(f"Name: {self.name}")
        print(f"Account Number: {self.acc_no}")
        print(f"Balance: Rs{self.balance}")

    def credit(self, cr):
        self.balance += cr
        print(f'hey! {self.name} your account is credited with Rs{cr}')
        print(f'total balance is Rs{self.balance}')
        self.trans.append([cr, 'cr'])

    def debit(self, db):
        if db > self.balance:
            print(f'hey! {self.name} your account is insufficient balance')
        else:
            self.balance -= db
            print(f'hey! {self.name} your account is debited with Rs{db}')
            print(f'total balance is Rs{self.balance}')
            self.trans.append([db, 'db'])

    def passbook(self):
        print('-' * 40)
        print('passbook')
        print('-' * 40)
        print('S.no  cr/db  amount')
        print('-' * 40)
        i = 1
        for a, b in self.trans:
            print(f'{i}     {b}     {a}')
            i += 1
        print('-' * 40)
        print(f'total balance is Rs{self.balance}')

    def acc_type(self):
        print('normal bank account')

# inheritance

class saving(bank):
    def __init__(self , name, acc_no, balance=10000, rate = 5):
        # self.name = name
        # self.acc_no = acc_no
        # self.balance = balance
        super().__init__(name, acc_no, balance)
        self.rate = rate

    def interest(self):
        self.int = self.balance*self.rate
        self.balance += self.int
        print(f'interest added:Rs{self.int}')
        self.trans.append([self.int, 'INT'])

    def acc_type(self):
        print('saving bank account')

class joint(saving,bank):
    def __init__(self, name1, name2, acc_no, balance=25000, rate=5):
        super().__init__(acc_no, balance)
        self.name1 = name1
        self.name2 = name2
        self.rate = rate

    def acc_type(self):
        print('joint bank account')

# object
b1 = bank("Agam", 10121, 1000)
b1.bank_info()
b1.credit(500)
b1.credit(1000)
b1.debit(200)
b1.debit(2000)
b1.passbook()
b1.acc_type()

b2 = saving("ananya", 10122, 20000)
b2.credit(5000)
b2.debit(1000)
b2.credit(2000)
b2.interest()
b2.debit(3000)
b2.passbook()
b2.acc_type()

b3 = joint("Agam", "ananya", 10123, 30000)
b3.credit(10000)
b3.debit(5000)
b3.interest()
b3.passbook()
b3.acc_type()