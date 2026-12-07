# lamda funcn
print("Name = Agam Gupta")
print("Class =  CSE -A & Roll No = 0863CS241017")
print('--------------------------------')
print("Output:")

'''def add(a,b):
    t = a+b
    m = a*b
    return t,m
    '''
sum = lambda a,b : a+b
print(sum(5,6))
sq = lambda n:n*n
print(sq(5))
greater = lambda a,b:a if a>b else b
print(greater(5,6))
l1 = [1,2,3,4,5]
result = list(map(lambda n:n*n, l1))
print(result)
even = list(filter(lambda n:n%2==0, l1))
print(even)