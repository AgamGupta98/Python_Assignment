# bank class
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')


class bank:
    def __init__(self,name,acc_no,balance=0):
        self.name = name
        self.acc_no = acc_no
        self.balance = 0

    def bank_info(self):
        print(f"Name: {self.name}")
        print(f"Account Number: {self.acc_no}")
        print(f"Balance: ${self.balance}")

    def credit(self, cr):
        self.balance += cr
        print(f'hey! {self.name} your account is credited with Rs{cr}')
        print(f'total balance is Rs{self.balance}')
        self.trans.append([cr,'cr'])
    
    def debit(self, db):
        if db > self.balance:
            print(f'hey! {self.name} your account is insufficient balance')
        else:
            print(f'hey! {self.name} your account is debited with Rs{db}')
            print(f'total balance is Rs{self.balance}')
            self.trans.append([db,'db'])

    def passbook(self):
        print('-'*40)
        print('passbook')
        print('-'*40)
        print('S.no  cr/db  amount')
        print('-'*40)
        i = 1
        for a,b in self.trans:
            print(f'{i}     {b}     {a}')
            i += 1
        print('-'*40)
        print(f'total balance is Rs{self.balance}')


        # object
        b1 = bank("Agam", 10121, 1000)
        b1.bank_info()
        b1.credit(500)
        b1.credit(1000)
        b1.debit(200)
        b1.debit(2000)
        b1.passbook()