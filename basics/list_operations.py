# numbers = [10, 20, 30, 40]

# numbers.append(50)
# print("After append:", numbers)

# numbers.insert(0, 5)
# print("After insert:", numbers) 
# numbers = [5, 12, 18, 25, 40, 55]
# target = 40
# def linear_search(numbers, target):
#     for i in range(len(numbers)):
#         if target==numbers[i]:
#             return i
#     return -1
# numbers = [5, 12, 18, 25, 40, 55]
# result=linear_search(numbers,40)
# print(result)
# def linear_search(numbers, target):
#     for i in range(len(numbers)):
#         if numbers[i] == target:
#             return i

#     return -1
# def reverse(num):
#     left=0
#     right=len(num)-1
#     for i in range(len(num)//2):
#         num[left],num[right]=num[right],num[left]
#         left+=1
#         right-=1
#     print(num) 
# num=[50, 40, 30, 20, 10]
# reverse(num)

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# first.next=second
# second.next=third
# head=first
# current=head
# while current is not None:
#     print(current.data)
#     current = current.next
#   
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# # Existing Python list
# numbers = [5, 15, 25, 35, 45, 55]

# # Initially, the linked list is empty
# head = None
# current = None


# # Convert Python list into a singly linked list
# for value in numbers:

#     new_node = Node(value)

#     if head is None:
#         head = new_node
#         current = new_node

#     else:
#         current.next = new_node
#         current = new_node


# # Display the linked list
# current = head

# while current is not None:
#     print(current.data, end=" -> ")
#     current = current.next

# print("None")
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers=[12, 24, 36, 48, 60]
# head=None
# current=None
# for num in numbers:
#     newnode=Node(num)
#     if head is None:
#         head=newnode
#         current=newnode
#     else:
#         current.next=newnode
#         current=newnode
# current=head
# while current is not None:
    
#     print(current.data, end=" ")
#     current=current.next
# print(None)

# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers = [8, 16, 24, 32, 40, 48, 56]
# head=None
# current=None
# for num in numbers:
#     newnode=Node(num)
#     if head is None:
#         head=newnode
#         current=newnode
#     else:
#         current.next=newnode
#         current=newnode
# current=head
# count=0
# while current is not None:
#     print(current.data, end=" -> ")
#     count+=1
#     current=current.next
# print(None)
# print(f"the count is : {count}")
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# newnode=Node(100)
# current=head
# while current.next is not None:
#     current=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# newnode=Node("sivk")
# newnode.next=head
# head=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# newnode=Node("sivk")    
# current=head
# while current.next is not None:
#     current=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# newnode=Node("sivk")    
# current=head
# while current.data !=20:
#     current=current.next
# newnode.next=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(1)
# b=Node(2)
# c=Node(3)
# d=Node(4)
# a.next=b
# b.next=c
# c.next=d
# head=a
# new=Node("sivk")
# current=head
# while current.data != 2:
#     current=current.next
# new.next=current.next
# current.next=new
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# head=head.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first=Node(10)
# second=Node(20)
# third=Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# newnode=Node("sivk")
# current=head
# while current.next is not None:
#     current=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(1)
# b=Node(2)
# c=Node(3)
# a.next=b
# b.next=c
# head=a
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# number=[7, 14, 21, 28, 35, 42]
# head=None
# current=None
# for num in number:
#     new=Node(num)
#     if head is None:
#         head =new
#         current= new
#     else:
#         current.next=new
#         current=new
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers = [10, 20, 30, 40]
# head=None
# current=None
# for num in numbers:
#     new=Node(num)
#     if head is None:
#         head=new
#         current=new
#     else:
#         current.next=new
#         current=new
# news=Node(5)
# news.next=head
# head=news
# current=head
# while current is not None:
#     print(current.data,end=" -> ")
#     current=current.next
# print(None)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers = [10, 20, 30, 40]
# head=None
# current=None
# for num in numbers:
#     new=Node(num)
#     if head is None:
#         head=new
#         current=new
#     else:
#         current.next=new
#         current=new
# news=Node(5)
# news.next=head
# head=news
# current=head
# newnode=Node("sivk")
# while current.next is not None:
#     current=current.next
# current.next=newnode
# current=head
# newso=Node("shifa")
# while current.data !=20:
#     current=current.next
# newso.next=current.next
# current.next=newso
# current= head
# head=head.next
# current=head
# while current.next.next is not None:
#     current=current.next
# current.next=None
# current=head
# while current is not None:
#     print(current.data,end=" -> ")
#     current=current.next
# print(None)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# a=Node(5)
# b=Node(10)
# c=Node(15)
# a.next=b
# b.next=c
# b.prev=a
# c.prev=b
# head=a
# current=head
# print("forward")
# while current is not None:
#     print(current.data)
#     current=current.next
# current=c
# print("backward")
# while current is not None:
#     print(current.data)
#     current=current.prev
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(1)
# b=Node(2)
# c=Node(3)
# d=Node(4)
# e=Node(5)
# a.next=b
# b.next=c
# c.next=d
# d.next=e
# head=a
# head=head.next
# current=head
# while current.next.next is not None:
#     current=current.next
# current.next=None
# current=head
# while current.next.data != 4:
#     current=current.next
# current.next=current.next.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(1)
# b=Node(2)
# c=Node(3)
# d=Node(4)
# e=Node(5)
# a.next=b
# b.next=c
# c.next=d
# d.next=e
# head =a 
# new=Node("sivk")
# new.next=head
# head=new
# current=head
# news=Node("peepi")
# while current.next is not None:
#     current=current.next
# current.next=news
# current=head
# newss=Node("shifa ismail vk")
# while current.data !=2:
#     current=current.next
# newss.next=current.next
# current.next=newss
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# a =Node(1)
# b=Node(2)
# c=Node(3)
# d=Node(4)
# a.next=b
# b.next=c
# b.prev=a
# c.next=d
# c.prev=b
# d.prev=c
# head=a
# new=Node("sivk")
# new.next=head
# head.prev=new
# head=new
# current=head
# head=head.next
# head.prev=None
# current=head
# news=Node("shifa")
# current=head
# while current.next is not None:
#     current=current.next
# current.next=news
# news.prev=current
# print("forward")
# current=head   
# while current is not None:
#     print(current.data)
#     current=current.next
# print("backward")
# current=head
# while current.next is not None:
#     current= current.next
# while current is not None:
#     print(current.data)
#     current=current.prev
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# number=[1,2,3,4,5,6,7]
# head=None
# current=None
# for num in number:
#     newnode=Node(num)
#     if head is None:
#         head=newnode
#         current=newnode
#     else:
#         current.next=newnode
#         newnode.prev=current
#         current=newnode
# print("forward")
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# print ("back")
# current=head
# while current.next is not None:
#     current=current.next
# while current is not None:
#     print(current.data)
#     current=current.prev
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# a=Node(11)
# b=Node(22)
# c=Node(33)

# a.next=b
# b.prev=a
# b.next=c
# c.prev=b

# head=a
# num=[]
# current=head
# while current is not None:
#     num.append(current.data)
#     current=current.next
# print(num)
# stack=[]
# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)
# print(stack)
# stack.pop()
# print(stack)
# print(stack[-1])
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(10)
# b=Node(20)
# c=Node(30)
# top=None
# a.next=b
# b.next=c


# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# top = None

# def push(data):
#     global top

#     newnode = Node(data)
#     newnode.next = top
#     top = newnode


# push(10)
# push(20)
# push(30)

# current = top

# while current is not None:
#     print(current.data)
#     current = current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# top=None
# def push(data):
#     global top
#     newnode=Node(data)
#     newnode.next=top
#     top=newnode
# push(10)
# push(20)
# push(30)

# current = top

# while current is not None:
#     print(current.data)
#     current = current.next

# queue=[]
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# print(queue)
# queue.pop(0)
# print(queue)
# print(queue[0])
# size=5
# queue=[None]*5
# rear=-1
# for data in [10,20,30,40,50]:
#     rear=(rear+1)%size
#     queue[rear]=data
# print(queue)
# rear=(rear+1)%size
# print("new rear :",rear)
# size =5
# queue=[None]*5
# rear=-1
# for data in [1,2,4,8,16]:
#     rear=(rear+1)%size
#     queue[rear]=data
# print(queue)
# rear=(rear+1)%size
# print("new rear : ",rear)
# from collections import deque
# queue=deque()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.popleft()
# print(queue)
# print(queue(0))
# from collections import deque
# stack=deque()
# stack.append(10)
# stack.append(20)
# stack.append(30)
# stack.append(40)
# stack.pop()
# print(stack)
# print(stack[-1])
# from collections import deque
# queue = deque()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.popleft()
# print(queue)
# print(queue[0])
# from collections import deque
# queue = deque(maxlen=4)
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# print(queue)
# print(queue.maxlen)
# print(len(queue))
# from collections import deque
# queue=deque(maxlen=4)
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.append(50)
# print(queue)
# print(len(queue))
# print(queue.maxlen)
# print(queue[1])
# print(queue[-1])
# numbers = [5, 10, 15, 20, 25, 30]
# target=20
# for i in range(len(numbers)):
#     if numbers[i]==target:
#         print(f"the index number is {i}")
#         break
# else:
#     print(f"index number is not found")
# arr = [3, 8, 12, 17, 21, 26, 31, 38, 45]
# target = 31
# low=0
# high=len(arr)-1
# while low <= high:
#     mid=(low+high)//2
#     if arr[mid]==target:
        # print("Element found at index:", mid)
        # break
#     elif arr[mid]<target:
#         low=mid+1
#     else:
#         high=mid-1

# else:
#     print("Element not found")
# arr = [2, 4, 4, 4, 6, 8, 10, 12]
# target = 4
# low=0
# high=len(arr)-1
# while low<=high:
#     mid=(low+high)//2
#     if arr[mid]==target:
#         print("Element found at index:", mid)
#         break
#     elif arr[mid]<target:
#         low=mid+1
    # else:
    #     high=mid-1

# else:
#     print("Element not found")
#bubble sort 
# arr = [5, 3, 8, 2, 1]
# n=len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# arr = [2, 4, 4, 4, 6, 8, 10, 12]
# target = 4
# high=len(arr)-1
# low=0
# while high>=low:
#     mid=(low+high)//2
#     if target==arr[mid]:
#         print(f"found at {mid}")
#         break
#     elif target<arr[mid]:
#         high=mid-1
#     else:
#         high=mid-1
    
# arr = [5, 3, 8, 2, 1]

# n = len(arr)

# for i in range(n):
#     min_index = i

#     for j in range(i + 1, n):
#         if arr[j] < arr[min_index]:
#             min_index = j

#     arr[i], arr[min_index] = arr[min_index], arr[i]

# print(arr)
# arr = [12, 5, 8, 3, 10, 1]
# n=len(arr)
# for i in range(n):
#     smallest=i
#     for j in range(i+1,n):
#         if arr[j]<arr[smallest]:
#             smallest=j
#     arr[i],arr[smallest]=arr[smallest],arr[i]
# print(arr)

# arr = [8, 4, 6]

# n = len(arr)

# for i in range(1, n):
#     current = arr[i]
#     j = i - 1

#     while j >= 0 and arr[j] > current:
#         arr[j + 1] = arr[j]
#         j -= 1

#     arr[j + 1] = current

# print(arr)
# arr = [15, 7, 12, 3, 9, 1]
# n=len(arr)
# for i in range(1,n):
#     current=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>current:
#         arr[j+1]=arr[j]
#         j-=1
#     arr[j+1]=current
# print(arr)
# arr = [20, 5, 17, 2, 14, 8, 1]
# n=len(arr)
# count=0
# for i in range(1,n):
#     current=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>current:
#         arr[j+1]=arr[j]
#         j-=1
#         count+=1
#     arr[j+1]=current
    
# print(f"sorted array: {arr} ")
# print(f"total shift:{count} ")
#arr = [14, 3, 9, 1, 20, 7]
# new=sorted(arr)
# print(arr)
# arr.sort(reverse=True)
# print(arr)
# print(new)
# new=[]
# while arr:
#     small=max(arr)
#     new.append(small)
#     arr.remove(small)
# print(new)
# a = "apple"
# b = "banana"

# print(hash(a))
# print(hash(b))

# def hash_function(key):
#     return key % 5


# # Create an empty hash table
# hash_table = [None] * 5


# # Insert elements
# keys = [10, 12, 15, 18]

# for key in keys:
#     index = hash_function(key)
#     hash_table[index] = key


# # Display hash table
# print("Hash Table:", hash_table)


# # Search for an element
# target = 12
# index = hash_function(target)

# if hash_table[index] == target:
#     print("Element found at index:", index)
# else:
#     print("Element not found")
# word = "banana"

# frequency = {}

# for char in word:
#     if char in frequency:
#         frequency[char] += 1
#     else:
#         frequency[char] = 1

# print(frequency)
# arr = [4, 2, 4, 3, 2, 4, 5, 3, 2]
# free={}
# for letter in arr:
#     if letter in free:
#         free[letter]+=1
#     else:
#         free[letter]=1
# print(free)
# arr = [2, 3, 2, 5, 3, 2]

# frequency = {num:arr.count(num) for num in set(arr)}
# print(frequency)
# arr = [5, 2, 8, 2, 5, 9, 2, 8, 10]
# free={num:arr.count(num) for num in set(arr)}
# print(free)
#arr = [2, 4, 6, 2, 8, 4,4]
# seen=set()
# free={num:arr.count(num) for num in set(arr)}
# for num in arr:
#     if num in seen:
#         if free[num]>1:
#             print(f"duplicate {num}")
#     else:
#         seen.add(num)
# print(seen)
# seen=set()
# dup=set()
# for num in arr:
#     if num in seen:
#         if num not in dup:
#             print(f"dup : {num}")
#             dup.add(num)
#     else:
#         seen.add(num)
# print(seen)
# arr = [12, 25, 38, 45, 60]
# target = 99
# for i in arr:
#     if target in arr:
#         print("element foounded")
#         break
#     else:
#         print("element is not here")
#         break
# def count(n):
#     print(n)
#     if n==5:
#         return    
#     count(n+1)
# count(1)

# def adds(n):
#     if n==0:
#         return 0
#     return n+adds(n-1)
# print(adds(10))

# def factorial(n):
#     if n == 0 or n == 1:
#         return 1

#     return n * factorial(n - 1)

# print(factorial(5))
# def fibonacci(n):
#     if n <= 1:
#         return n

#     return fibonacci(n - 1) + fibonacci(n - 2)

# print(fibonacci(6))
# def reverse(word):
#     if len(word)<=1:
#         return word
#     return reverse(word[1:])+word[0]
# sentance="shifa ismail vk"
# word=sentance.split()
# word.reverse()
# result=[]
# for wo in word:
#     result.append(reverse(wo))
# print(" ".join(word))
# numbers = [15, 8, 32, 4, 21]

# mins=numbers[0]
# for i in numbers:
#     if mins >i:
#         mins=i
# print(mins)
# num=[1,2,3,4,5]
# num.remove(5)
# print(num)
# nums=("s","h","i","f","a")
# #we can't change since it is immutable
# numss={"name":"shifa",
#        "age":18,
#        "course":"bsc in ai"}
# numss["age"]=18.5
# print(numss)
# numbers = [2, 4, 2, 6, 8, 4, 10]
# sets=set(numbers)
# print(sets)
# def first(numbers):
#     print(numbers[0])
# def display(numbers):
#     for num in numbers:
#         print(num)
# def pairs(numbers):
#     for i in numbers:
#         for j in numbers:
#             print(i, j)
# def copylist(numbers):
#     newlist = []
#     for num in numbers:
#         newlist.append(num)
#     return newlist
# numbers = [3, 5, 3, 8, 5, 9, 3]
# squares=[]
# for i in numbers:
#     squares.append(i**2)
# print(squares)
# square=[i**2 for i in numbers]
# print(square)
# numbers = [3, 5, 3, 8, 5, 9, 3]
# unique=set(numbers)
# print(unique)
# num=[]
# num.append(1)
# num.append(2)
# num.append(3)
# num.append(4)
# num.append(5)
# print(num[0])
# print(num[2])
# print(num[4])
# numbers = [-5, -2, -10, -1]
# min=numbers[0]
# max=numbers[0]
# for i in numbers:
#     if i>=max:
#         max=i
#     elif i<min:
#         min=i
# print(f"maximum: {max}")
# print(f"minimum: {min}")
# numbers = [10, 20, 30, 40]
# index=2
# value=99
# numbers.append(None)
# for i in range(len(numbers)-1,index,-1):
#     numbers[i]=numbers[i-1]
# numbers[index]=value
# print(numbers)
# numbers = [10, 20, 30, 40, 50]

# left = 0
# right = len(numbers)-1

# while left < right:
#     numbers[left], numbers[right] = numbers[right], numbers[left]
#     left += 1
#     right -= 1

# print(numbers)
# numbers = [10, 20, 30, 40, 50]
# index=2
# for i in range(index,len(numbers)-1):
#     numbers[i]=numbers[i+1]
# numbers.pop()
# print(numbers)
# numbers = [10, 20, 30, 40, 50]
# target=50
# for i in numbers:
#     if target==i:
#         print(f"found {target} ")
#         break
# numbers = [10, 20, 30, 40, 50]
# left=0
# right=len(numbers)-1
# while left<=right:
#     numbers[left],numbers[right]=numbers[right],numbers[left]
#     left+=1
#     right-=1
# print(numbers)
# numbers = [5, 10, 15, 20, 25, 30, 35, 40]
# print(numbers[2:6])
# print(numbers[:4:])
# print(numbers[::2])
# print(numbers[::-1])
# new=numbers.copy()
# new.append(99)
# print(new)
# print(numbers)
# numbers = [10, 20, 30, 40, 50]
# print(numbers[3]) 
# numbers = [5, 10, 15, 20, 25]
# index = 3
# value = 99
# numbers.append(None)
# for i in range(len(numbers)-1,index,-1):
#     numbers[i]=numbers[i-1]
# numbers[index]=value
# print(numbers)
# numbers = [10, 20, 10, 30, 20, 40, 30]
# one=[]
# for i in numbers:
#     if i not in one:
#         one.append(i)
# print(one)
# numbers = [15, 8, 32, 4, 21]
# right=len(numbers)-1
# left=0

# while left<right:
#     numbers[left],numbers[right]=numbers[right],numbers[left]
#     left+=1
#     right-=1
# print(numbers)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# result=[]
# first=Node(5)
# second=Node(15)
# third=Node(25)
# first.next=second
# second.next=third
# head=first
# current=head
# while current is not None:
#     result.append(current.data)
#     current=current.next
# print(result)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers = [10, 20, 30, 40]
# result=[]
# head=None
# current=None
# for i in numbers:
#     newnode=Node(i)
#     if head is None:
#         head=newnode
#         current=newnode
#         result.append(i)
#     else:
#         current.next=newnode
#         current=newnode
#         result.append(i)
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# print(result)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# numbers=[5, 10, 15, 20, 25]
# head=None
# current=None
# result=[]
# for i in numbers:
#     newnode=Node(i)
#     if head is None:
#         head=newnode
#         current=newnode
#     else:
#         current.next=newnode
#         current=newnode
# current=head
# while current is not None:
#     result.append(current.data)
#     current=current.next
# print(result)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# second.prev=first
# third.prev=second
# head=first
# current=head
# print("forward")
# while current is not None:
#     print(current.data)
#     current=current.next
# print("backward")
# current=head
# while current.next is not None:
#     current = current.next
# while current is not None:
#     print(current.data)
#     current=current.prev
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# numbers = [5, 10, 15, 20, 25]
# head=None
# current=None
# for i in numbers:
#     newnode=Node(i)
#     if head is None:
#         head=newnode
#         current=newnode
#     else:
#         current.next=newnode
#         newnode.prev=current
#         current=newnode
# print("forward")
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# print("backward")
# current=head
# while current.next is not None:
#     current = current.next
# while current is not None:
#     print(current.data)
#     current=current.prev
# print(result)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
#         self.prev=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# fresult=[]
# bresult=[]
# first.next=second
# second.next=third
# second.prev=first
# third.prev=second
# head=first
# current=head
# print("forward")
# while current is not None:
#     fresult.append(current.data)
#     current=current.next
# print(fresult)
# print("backward")
# current=head
# while current.next is not None:
#     current = current.next
# while current is not None:
#     bresult.append(current.data)
#     current=current.prev
# print(bresult)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# new=Node(25)
# head=new
# head.next=first
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# head=first
# newnode=Node(25)
# current=head
# while current.next is not None:
#     current=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# head=first
# newnode=Node(25)
# current=head
# while current.data != 20:
#     current=current.next
# newnode.next=current.next
# current.next=newnode
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# head=first
# head=head.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next=second
# second.next=third
# head=first
# current=head
# while current.next.next is not None:
#     current=current.next
# current.next=None
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# four=Node(40)
# first.next=second
# second.next=third
# third.next=four
# head=first
# current=head
# while current.next.data != 20:
#     current=current.next
# current.next=current.next.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None

# first = Node(10)
# second = Node(20)
# third = Node(30)
# fourth = Node(40)

# first.next = second
# second.next = third
# third.next = fourth

# head = first
# target = 50
# current = head


# while current is not None:
#     if current.data == target:
#         print("found")
#         break
#     current=current.next
# else:
#     print("not found")
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None


# # Creating nodes
# first = Node(10)
# second = Node(20)
# third = Node(30)
# fourth = Node(40)

# # Connecting nodes
# first.next = second
# second.next = third
# third.next = fourth

# head = first

# # Updating a node
# target = 200
# newvalue = 25
# current = head


# while current is not None:
#     if current.data == target:
#         current.data = newvalue
        
#         break

#     current = current.next

# else:
#     print("Target not found!")


# current = head

# while current is not None:
#     print(current.data)
#     current = current.next
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# head = first
# new=Node(40)
# new.next=head
# head.prev=new
# head=new
# current = head
# print("Forward:")
# while current is not None:
#     print(current.data)
#     current = current.next
# current = head
# while current.next is not None:
#     current = current.next
# print("Backward:")
# while current is not None:
#     print(current.data)
#     current = current.prev
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# head = first
# new=Node(40)
# current = head
# while current.next is not None:
#     current=current.next
# current.next=new
# new.prev=current
   
# current=head
# print("Forward:")
# while current is not None:
#     print(current.data)
#     current = current.next
# current = head
# while current.next is not None:
#     current = current.next
# print("Backward:")
# while current is not None:
#     print(current.data)
#     current = current.prev
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# head = first
# new=Node(40)
# current=head
# while current.data !=20:
#     current=current.next
# new.next=current.next
# current.next=new
# new.prev=current
# new.next.prev=new
# current=head
# print("Forward:")
# while current is not None:
#     print(current.data)
#     current = current.next
# current = head
# while current.next is not None:
#     current = current.next
# print("Backward:")
# while current is not None:
#     print(current.data)
#     current = current.prev
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# head = first
# head=head.next
# head.prev=None
# current=head
# print("Forward:")
# while current is not None:
#     print(current.data)
#     current = current.next
# current = head
# while current.next is not None:
#     current = current.next
# print("Backward:")
# while current is not None:
#     print(current.data)
#     current = current.prev
# class Node:
#     def __init__(self, data):
#         self.data = data
#         self.next = None
#         self.prev = None
# first = Node(10)
# second = Node(20)
# third = Node(30)
# fourth=Node(40)
# first.next = second
# second.prev = first
# second.next = third
# third.prev = second
# third.next=fourth
# fourth.prev=third
# head = first
# current=head
# while current.next.data !=20:
#     current=current.next
# current.next=current.next.next
# current.next.prev=current
# print("Forward:")
# while current is not None:
#     print(current.data)
#     current = current.next
# current = head
# while current.next is not None:
#     current = current.next
# print("Backward:")
# while current is not None:
#     print(current.data)
#     current = current.prev
# empty=[]
# empty.append(5)
# empty.append(10)
# empty.append(15)
# empty.append(20)
# print(empty)
# another=[10,20,30,40]
# another.pop()
# another.pop()
# print(another)
# num=[100, 200, 300]
# print(num[-1])
# class Node:
#     def __init__(self, data):
#         self.data=data
#         self.next=None
# first = Node(" ")
# # second = Node(200)
# # third = Node(300)
# # fourth=Node(400)
# # first.next = second
# # second.next = third
# # third.next=fourth
# head=first
# new1=Node(10)
# new2=Node(20)
# new3=Node(30)
# new4=Node(40)
# current=head
# while current.next is not None:
#     current=current.next
# current.next=new1
# current=head
# while current.next is not None:
#     current=current.next
# current.next=new2
# current=head
# while current.next is not None:
#     current=current.next
# current.next=new3
# current=head
# while current.next is not None:
#     current=current.next
# current.next=new4
# current=head
# while current is not None :
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self, data):
#         self.data=data
#         self.next=None
# head=None
# new1=Node(10)
# new1.next=head
# head=new1
# new2=Node(20)
# new2.next=head
# head=new2
# new3=Node(30)
# new3.next=head
# head=new3
# new4=Node(40)
# new4.next=head
# head=new4
# current=head
# while current.next.next is not None:
#     current=current.next
# current.next=None
# current=head
# while current is not None :
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self, data):
#         self.data=data
#         self.next=None
# head=None
# new1=Node(10)
# new1.next=head
# head=new1
# new2=Node(20)
# new2.next=head
# head=new2
# new3=Node(30)
# new3.next=head
# head=new3
# new4=Node(40)
# new4.next=head
# head=new4
# head=head.next

# current=head
# while current is not None :
#     print(current.data)
#     print(head.data)
#     current=current.next
# queue=[]
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.pop(0)
# queue.pop(0)
# print(queue)
# queue=[100, 200, 300]
# print(queue[0])
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# head=None
# rear=None
# new=Node(10)
# if head is None:
#     rear=None
# if head is None:
#     head=new
#     rear=new
# else:
#     rear.next=new
#     rear=new

# new1=Node(20)
# if head is None:
#     head=new1
#     rear=new1
# else:
#     rear.next=new1
#     rear=new1
# new2=Node(30)
# if head is None:
#     head=new2
#     rear=new2
# else:
#     rear.next=new2
#     rear=new2
# new3=Node(40)
# if head is None:
#     head=new3
#     rear=new3
# else:
#     rear.next=new3
#     rear=new3
# head=head.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# head=None
# rear=None
# new=Node(10)
# if head is None:
#     rear=None
# if head is None:
#     head=new
#     rear=new
# else:
#     rear.next=new
#     rear=new

# new1=Node(20)
# if head is None:
#     head=new1
#     rear=new1
# else:
#     rear.next=new1
#     rear=new1
# new2=Node(30)
# if head is None:
#     head=new2
#     rear=new2
# else:
#     rear.next=new2
#     rear=new2
# new3=Node(40)
# if head is None:
#     head=new3
#     rear=new3
# else:
#     rear.next=new3
#     rear=new3
# head=head.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# print(f"front element: {head.data}")
# size=5
# queue=[None]*5
# front=0
# rear=-1
# for i in [10,20,30,40,50]:
#     rear=(rear+1)%size
#     queue[rear]=i
# print(queue)
# queue[0]=None
# queue[1]=None
# front=2
# rear=(rear+1)%size
# queue[rear]=60
# rear=(rear+1)%size
# queue[rear]=70
# print(queue)
# print(rear)
# print(front)
# num=[10,20,30,40]
# size=4
# front=0
# rear=3
# print(num)
# num[0]=None
# print(num)
# front=1
# rear=(rear+1)%size
# num[rear]=70
# print(num)
# from collections import deque
# queue=deque()
# queue.append(10)
# queue.append(20)
# queue.append(30)
# queue.append(40)
# queue.popleft()
# queue.popleft()
# queue.append(50)
# print(queue[0])
# print(queue)
# arr = [10, 25, 30, 45, 50]
# target=30

# for i in range(len(arr)):
    
#     if arr[i]==target:
#         ind=i
#         print(f"founded {target} at {i}")
#         break
# else:
#     print("not founded")
# arr = [10, 20, 30, 40, 50, 60, 70, 80]
# target = 70
# low=0
# high=len(arr)-1
# while low<=high:
#     mid=(low+high)//2
#     if target==arr[mid]:
#         print(f"founded at index {mid}")
#         break
#     elif arr[mid] > target:
#         high=mid-1
#     else:
#         low=mid+1
# arr = [5, 15, 25, 35, 45, 55, 65, 75, 85]
# target = 45
# low=0
# high=len(arr)-1
# while low<=high:
#     mid=(low+high)//2
#     if target==arr[mid]:
#         print(f"{target} founded at the index {mid}")
#         break
#     elif arr[mid]<target:
#         low=mid+1
#     else:
#         high=mid-1
# arr = [5, 15, 25, 35, 45, 55, 65, 75, 85]
# target=15
# low=0
# high=len(arr)-1
# while low<=high:
#     mid=(low+high)//2
#     if target==arr[mid]:
#         print(f"{target} founded at index {mid}")
#         break
#     elif arr[mid]>target:
#         high=mid-1
#     else:
#         low=mid+1
# arr = [5, 3, 8, 2]
# n=len(arr)

# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# arr = [12, 5, 8, 3, 10, 1]
# n=len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# arr = [8, 3, 6, 2, 5]
# n=len(arr)
# for i in range(n):
#     smallest=i
#     for j in range(i+1,n):
#         if arr[j]<arr[smallest]:
#             smallest=j
#     arr[i],arr[smallest]=arr[smallest],arr[i]
# print(arr)
# arr = [25, 12, 18, 5, 30, 9]

# n=len(arr)
# for i in range(n):
#     smallest=i
#     for j in range(i+1,n):
#         if arr[j]<arr[smallest]:
#             smallest=j
#     arr[i],arr[smallest]=arr[smallest],arr[i]
# print(arr)
# arr = [5,10,3]

# n = len(arr)

# for i in range(1, n):
#     key = arr[i]
#     j = i - 1

#     while j >= 0 and arr[j] > key:
#         arr[j + 1] = arr[j]
#         j -= 1

#     arr[j + 1] = key

# print(arr)
# arr = [15, 8, 20, 3, 12, 5]
# n=len(arr)
# for i in range(1,n):
#     key=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>key:
#         arr[j+1]=arr[j]
#         j-=1
#     arr[j+1]=key
# print(arr)
# arr = [14, 25, 8, 32, 17, 40]
# target = 325
# for i in arr:
#     if i==target:
#         print("founded")
#         break
# else:
#     print("not founded") 
# arr = [5, 12, 18, 24, 31, 39, 45, 52, 60]
# target =39
# low=0
# high=len(arr)-1
# while low<=high:
#     mid=(low+high)//2
#     if arr[mid]==target:
#         print("founded at ",mid )
#         break
#     elif arr[mid]<target:
#         low=mid+1
#     else:
#         high=mid-1
# arr = [45, 12, 30, 5, 18, 2]
# n=len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# arr = [28, 10, 35, 4, 19, 7]
# n=len(arr)
# for i in range(n):
#     smallest=i
#     for j in range(i+1,n):
#         if arr[j]<arr[smallest]:
#             smallest=j
#     arr[i],arr[smallest]=arr[smallest],arr[i]
# print(arr)
# arr = [22, 9, 16, 3, 14, 6]
# n=len(arr)
# for i in range(1,n):
#     key=arr[i]
#     j=i-1
#     while j >=0 and arr[j]>key:
#         arr[j+1]=arr[j]
#         j-=1
#     arr[j+1]=key
# print(arr)
# arr = [34, 12, 45, 8, 21, 5]
# n=len(arr)
# for i in range(n):
#     for j in range(n-i-1):
#         if arr[j]>arr[j+1]:
#             arr[j],arr[j+1]=arr[j+1],arr[j]
# print(arr)
# arr = [29, 7, 18, 3, 25, 11]
# n=len(arr)
# for i in range(n):
#     smallest=i
#     for j in range(i+1,n):
#         if arr[j]<arr[smallest]:
#             smallest=j
#     arr[i],arr[smallest]=arr[smallest],arr[i]
# print(arr)
# arr = [20, 8, 15, 3, 12, 5]
# n=len(arr)
# for i in range(1,n):
#     key=arr[i]
#     j=i-1
#     while j>=0 and arr[j]>=key:
#         arr[j+1]=arr[j]
#         j-=1
#     arr[j+1]=key
# print(arr)
# arr = [5, 2, 8, 1, 3]
# new=sorted(arr,reverse=True)
# print(new)
# arr.sort(reverse=True)
# print(arr)
# arr = [30, 10, 50, 20, 40]
# new=sorted(arr)
# news=sorted(arr, reverse=True)
# print(arr)
# arr = [15, 5, 25, 10, 20]
# print(arr)
# arr.sort(reverse=True)
# print(arr)
# import time

# start = time.time()

# arr = [5, 3, 8, 2, 1]
# arr.sort()

# end = time.time()

# print(arr)
# print("Time taken:", end - start)
# import time
# start=time.time()
# arr=[7,5,3,4,8,9]
# arr.sort()
# end=time.time()
# print(end-start)
# print(hash(10))
# print(hash(20))
# print(hash("hello"))
# print(hash("world"))
# hell={"name":"shifa","age":18,"coursse":"bca",}
# print(hell["name"])
# print(hell["course"
# numbers = [10, 20, 10, 30, 40, 20, 50]
# print(set(numbers))
# word = "banana"
# free={}
# for i in word:
#     if i in free:
#         free[i]+=1
    
#     else:
#         free[i]=1
# print(free)
# word = "banana"
# free={i:word.count(i) for i in set(word)}
# print(free)
arr = [4, 5, 1, 2, 1, 4, 5]
# free={}

# for i in arr:
#     if i in free:
#         free[i]+=1
#     else:
#         free[i]=1
# for i in arr:
#     if free[i]==1:
#         print(i)
#         break
# else:
#     print("No non-repeating element found")
# print(free)
# seen=set()
# for i in arr:
#     if i in seen:
#         print(i)
#     seen.add(i)
# print(seen)
# list1 = [10, 20, 30, 40, 50]
# list2 = [30, 40, 50, 60, 70]
# new=set(list1)
# newa=set(list2)
# co=new&newa
# print(co)
# def count(n):
#     print(n)
#     if n==1:
#         return
#     count(n-1)
# count(10)
# def fact(n):
#     if n==1 or n==0:
#         return 1
#     return n*fact(n-1)
# print(fact(5))
# def fact(n):
#     if n==0 or n==1:
#         return 1
#     return n*fact(n-1)
# print(fact(5))
# def fib(n):
#     if n<=1:
#         return n
#     return fib(n-1)+fib(n-2)
# print(fib(7))
# def reverse(word):
#     if len(word)==0:
#         return word
#     return reverse(word[1:])+word[0]
# print(reverse("hello"))
# def reverse(word):
#     if len(word)==0:
#         return word
#     return reverse(word[1:])+word[0]
# word="shiifa ismail vk"
# words=word.split()
# result=[]
# for i in words:
#     result.append(reverse(i))
# print(" ".join(result))
# import copy
# og=[[6,8],[9,7]]
# hel=copy.deepcopy(og)
# og[0][1]=5
# hel[1][0]="sivk"
# print(og)
# print(hel)
# arr = [10, 20, 30, 40, 50]
# max=arr[0]
# min=arr[0]
# for i in arr:
#     if max <i:
#         max=i
#     elif min>i:
#         min=i
# print(min,max)
# arr = [10, 20, 30, 40, 50, 60]
# index=2
# value=25
# arr.append(None)
# for i in range(len(arr)-1,index,-1):
#     arr[i]=arr[i-1]
# arr[index]=value
# print(arr)
# index=2
# value=25
# arr.append(None)
# for i in range(len(arr)-1,index,-1):
#     arr[i]=arr[i-1]
# arr[index]=value
# print(arr)
# arr = [10, 20, 25, 30, 40, 50, 60]
# index=4
# for i in range(index,len(arr)-1):
#     arr[i]=arr[i+1]
# arr=arr[:-1]
# print(arr)
# arr = [10, 20, 30, 40, 50]
# low=0
# high=len(arr)-1
# while low<high:
#     arr[low],arr[high]=arr[high],arr[low]
#     high-=1
#     low+=1
# print(arr)
# arr = [10, 20, 10, 30, 20, 40, 50, 30]
# seen=[]
# for i in arr:
#     if i not in seen:
#         seen.append(i)
        
# print(seen)
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# f=Node(10)
# s=Node(20)
# t=Node(25)
# fo=Node(40)
# f.next=s
# s.next=t
# t.next=fo
# head=f
# current=head
# while current.next.data != 25:
#     current=current.next
# current.next=current.next.next
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# a=Node(10)
# b=Node(20)
# c=Node(30)
# d=Node(40)
# a.next=b
# b.next=c
# c.next=d
# head=a
# new=Node(100)
# current=head
# while current.next is not None:
#     current=current.next
# current.next=new
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next


# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# num=[1,2,3,4,5,6,7]
# head=None
# current=None
# for i in num:
#     new=Node(i)
#     if head is None:
#         head=new
#         current=new
#     else:
#         current.next=new
#         current=new
# current=head
# while current is not None:
#     print(current.data)
#     current=current.next
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None
# list=[]
# a=Node(10)
# b=Node(20)
# c=Node(30)
# d=Node(40)
# a.next=b
# b.next=c
# c.next=d
# head=a
# current=head
# while current is not None:
#     list.append(current.data)
#     current=current.next
# print(list)
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
list=[]
a=Node(10)
b=Node(20)
c=Node(30)
d=Node(40)
a.next=b
b.next=c
c.next=d
head=a
current=head
while current is not None:
    list.append(current.data)
    current=current.next
print(list)

