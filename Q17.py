# quick sort
print('Agam Gupta')
print('Class : CSE - 5TH A & Roll No: 0863CS241017')
print('--------------------------------')
print('Output:')

def quick_sort(arr,start,end):
    if start >= end:
        return
    pivot = arr[(start + end)//2]
    i = start
    j = end
    while i<=j:
        while arr[i] < pivot:
            i = i + 1
        while arr[j] > pivot:
            j=j-1
        if i <= j:
            arr[i], arr[j] = arr[j], arr[i]
            i = i+1
            j = j-1
    quick_sort(arr,start,j)
    quick_sort(arr,i,end)
arr = eval(input('enter the arr: '))
print(f'unsorted array: {arr}')
quick_sort(arr,0,len(arr)-1)
print(f'sorted array: {arr}')
