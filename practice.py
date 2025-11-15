# s=input()
# print(s[::-1])

# arr=list(map(int,input("Enter:").split(" ")))
# max_=arr[0]
# n=len(arr)
# for i in range(1,n):
#     if arr[i]>max_:
#         max_=arr[i]
# print(max_)

# arr=list(map(int,input("Enter:").split(" ")))
# n=len(arr)
# c=0
# for i in range(1,n):
#     if i % 2 == 0:
#         c += 1
# print(c)
    
# arr=list(map(int,input().split(" ")))
# t=int(input())
# n=len(arr)
# def fun(arr,t):
#     for i in range(n):
#         if arr[i] == t:
#             return "found"
#     return "no"
# print(fun(arr,t))

def fun(arr,t):
    for i in range(n):
        while(l<s):
            mid=(l+s)//2
            if arr[mid] == t:
                return "found"
            elif arr[mid] < t:
                l=mid+1
            else:
                s=mid-1
    return -1
arr=list(map(int,input().split(" ")))
t=int(input())
n=len(arr)
s=arr[0]
l=arr[0]-1
print(fun(arr,t))

