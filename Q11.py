# rotate a list bt k postion
print("Name = Agam Gupta")
print("Class =  CSE -A & Roll No = 0863CS241017")
print("Output:")

list = [1,4,7,2,9,3,8,5,6]
k = int(input("Enter k roatate: "))
k = k % len(list)
print(list)
list1 = list[-k:]+list[:-k]
print(list1)