'''def find_odd_occurence(a,N):
    for x in range(0,N):
        occurence = 0
        for y in range(0,N):
            if a [x] == a[y]:
                occurence +=1
        if occurence %2 !=0:
            return a[x]
    return - 1
arr = [2,3,2,3,5,5,7]
N = len(arr)

result = find_odd_occurence(arr,N)
print(" Elements with odd occurence:  ",result)'''

'''def checkIfSame(number1,number2):
    if((number1^number2) != 0):
        print("Both numbers are equal :)")
    else:
        print("Both numbers are not equal")

number1 = int(input("Enter first number to compare"))
number2 = int(input("Enter secondnumber to compare"))

checkIfSame(number1,number2)'''

'''Sorting:
merge sort
1. divide the array into two halves
a=[38,27,43,3,9,82,10]
[38,27,43] [3,9,82,10]
2. Recursively sort both halves
[38] [27] [43], [3] [9]
3. merge the two sorted values'''

def merge(arr):
    if len(arr)<=1:
        return arr
    
    mid=len(arr)//2
    left=merge(arr[:mid])
    right=merge(arr[mid:])
    result=[]
    i=j=0
    while i<len(left) and j<len(right):
        if left[i] <right[j]:
            result.append(left[i])
            i=i+1
        else:
            result.append(right[j])
            j=j+1
    result.extend(left[i:])
    result.extend(right[j:])
    return result
arr=[34,4,32,33,54,12,98,56,76,66,57,67,49,69,39]
print("Original Array : ",arr)
sorted_arr=merge(arr)
print("merge sort :",sorted_arr)
        


