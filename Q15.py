# bubble sort
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

def bubble_sort(arr):
    for i in range(len(arr)-1):
        for j in range(i+1, len(arr)):
            if arr[i] >= arr[j]:
                arr[i], arr[j] = arr[j], arr[i]
arr = eval(input('enter the arr: '))
print(f'unsorted array: {arr}')
bubble_sort(arr)
print(f'sorted array: {arr}')