def binarySearch(arr, target):
    if len(arr)<=1:
        print('enter valid arr')
        return

    left = 0    
    right = len(arr)-1

    while left <= right:
        mid = (left+right) // 2

        if arr[mid]==target:
            print("element found at index:",mid)
            return
        if target>arr[mid]:
            left = mid+1
        else:
            right = mid-1

    else:
        print('element not found')

binarySearch([10,20,30,40,55,60],55)