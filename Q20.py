#  dictionary
print('Name = Agam Gupta')
print('Class =  CSE -A & Roll No = 0863CS241017')
print('--------------------------------')
print('Output:')

faculty = {
    'name': ['Agam Gupta','Ananya Agarwal'],
    'dept': ['CSE','MA'],
    'age': [24,20],
    'salary': [50000,60000]
}
print(faculty)
print(len(faculty))
print(faculty['dept'])
faculty['dept'] = 'CSE'
for a in faculty.keys():
    print(a)
for a in faculty.values():
    print(a)
for a,b in faculty.items():
    print(f'{a} is {b}')
    