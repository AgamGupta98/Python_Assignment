# insertion sort
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

def insertion_sort(arr):
    for i in range(1, len(arr)):
        pos = i-1
        temp = arr[i]
        while pos >= 0 and arr[pos] > temp:
            arr[pos+1] = arr[pos]
            pos = pos-1
        arr[pos+1] = temp
arr = eval(input('enter the arr: '))
print(f'unsorted array: {arr}')
insertion_sort(arr)
print(f'sorted array: {arr}')