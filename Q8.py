# hollow trnagle pattern
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

r = int(input('enter row: '))
c = int(input('enter column: '))
for i in range(r):
    for j in range(c):
        if i ==0 or i ==r-1 or j== 0:
            print('*', end=' ')
        else:
            print(' ', end=' ')
    print()
