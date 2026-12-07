# list

print("Name = Agam Gupta")
print("Class =  CSE -A & Roll No = 0863CS241017")
print("Output:")

l1 = []
l1 = [1,2,3,4,5]
l1 = [[1,2,3,4,5],[6,7,8,9,10]]
print(l1)
l1 = [1,2,3,4,5]
l2 = [6,7,8,9,10]
l3 = l1 + l2
print(l3)
l4 = l1*2
print(l4)
for i in l3:
    print(i)
for i in range(0, len(l3)):
    print(l3[i])