# 9. Use pop() to remove the last element of a list until the list becomes empty. Print each removed element.
num_list=[1,4,3,2,5,6,7]
while num_list:
    data=num_list.pop()
    print("remove list element",data)