#Q3. rock paper scissors game
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')
print('''
-------------------------------------------------------
              lets play game
            rock paper scissor
--------------------------------------------------------
                   rules
            rock -- paper = paper 
            paper -- scissor = scissor
            rock -- scissor = rock
--------------------------------------------------------
''')
u1 = input('enter player 1 name: ')
u2 = input('enter player 2 name: ')
c1 = input('enter player 1 choice r/p/s: ')
c2 = input('enter player 2 choice r/p/s: ')
if c1 == c2:
    print('match draw')
elif ((c1 =='r' and c2 =='p') or
     (c1 =='p' and c2 == 's') or 
     (c1 == 's' and c2 =='r')):
    print(u2,'wins')
elif ((c2 == 'r' and c1 =='p') or
     (c2 =='p' and c1 =='s') or 
     (c2 =='s' and c1 =='r')):
    print(u1,'wins')
else:
    print('invalid choice')


