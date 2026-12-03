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
class Node:
    def __init__(self,data):
        self.data=data
        self.next=None
first=Node(5)
second=Node(15)
third=Node(25)
four=Node(35)
five=Node(45)
first.next=second
second.next=third
third.next=four
four.next=five
head=first
current=head
num=0
while current is not None:
    print(current.data)
    num+=1
    current=current.next
print(f"total numbers of nodes:{num}")   