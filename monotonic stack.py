'''' stack implementation-monotonic
                          ascending
                          descending
                          arranging the data in a linear way asc/desc'''

#write a code to manupulate a monotonic increasing order/ascending order stack 
'''stack=[]
arr=list(map(int,input("Enter numbers:").split()))
for n in arr:
    while stack and stack[-1]>n:
        stack.pop()
    stack.append(n)
print("Monotonic increasing stack:",stack)

dryrun:
4 5 2 10
1->n=4
    stack=[4] no StopIteration
2->n=5
    stack[-1]>n
        4>5-False
    stack.append(n)=[4,5]
3->n=2
    stack=[4,5]
    stack[-1]>n
        5>2-True
    stack[-1]>n
        4>2-True
    []
4->n=10
    2>10-False
    [2,10]'''

#code to manupulate a monotonic decreasind order/descending order stack
'''stack=[]
arr=list(map(int,input("Enter numbers:").split()))
for n in arr:
    while stack and stack[-1]<n:
        stack.pop()
    stack.append(n)
print("Monotonic increasing stack:",stack)


dry run:
1->n=4
    stack=[4]
2->n=5
    stack[-1]<n
        4<5-True
    stack=[]
    stack.append(5)
3->n=2
    stack[-1]<n 
       5<2-False
       stack=[5,2]
4->n=10
    stack[-1]<n
        2<10-True
        stack[-1]<n
        5<10-True
        stack[]
    stack.append(10)'''


#code to print next biggest number of each element (on its right side)
'''4 5 2 10 8
4 rs->5 2 10 8
4>5->4-5
5=rs 2 10 8
5>2/  5!>10
10>5 ->5-10
2->rs 10 8
10>2->2-10
10=rs 8
10>8=-1
8! rs ValueError8=-1'''

''''stack=[]
arr=list(map(int,input("enter elements:").split()))
l=len(arr)
result=[-1]*l
for n in range(l-1,-1,-1):
    while stack and stack[-1]<=arr[n]:
        stack.pop()
    if stack:
        result[n]=stack[-1]
    stack.append(arr[n])
print("the biggest element:",result)'''


#code to print the next biggest number of each element left
'''stack=[]
arr=list(map(int,input("enter the elements:").split()))
n=len(arr)
result=[-1]*n
for i in range(n):
    while stack and stack[-1]<=arr[i]:
        stack.pop()
    if stack:
        result[i]=stack[-1]
    stack.append(arr[i])
print(result)'''

#code to print the next biggest number of each element circular
stack=[]
arr=list(map(int,input("enter the elements:").split()))
n=len(arr)
result=[-1]*n
for i in range(2*n-1,-1,-1):
    while stack and stack[-1]<arr[i%n]:
        stack.pop()
    if i<n:
        if stack:
            result[i]=stack[-1]
    stack.append(arr[i%n])
print(result)
