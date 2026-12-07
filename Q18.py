# merge sort
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr) // 2
        left = arr[:mid]
        right = arr[mid:]
        merge_sort(left)
        print('left -->', left)
        merge_sort(right)
        print('right -->', right)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                arr[k] = left[i]
                k = k+1;i = i+1
            else:
                arr[k] = right[j]
                k = k+1;j = j+1
        while i < len(left):
            arr[k] = left[i]
            k = k+1;i = i+1
        while j < len(right):
            arr[k] = right[j]
            k = k+1;j = j+1
arr = eval(input('enter the arr: '))
print(f'unsorted array: {arr}')
merge_sort(arr)
print(f'sorted array: {arr}')
