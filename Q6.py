# longest consecutive series
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

n = int(input('enter the no: '))
digit= str(n)
count = 1
long = 1
for i in range(1, len(digit)):
    if int(digit[i]) == int(digit[i-1])+1:
        count = count + 1
    else:
        count = 1
    if count > long:
        long = count
print(long)