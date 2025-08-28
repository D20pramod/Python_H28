# 18. Without using .count(), write a program that counts the occurrences of a number using a loop.
num_list=[67,1,4,34,3,5,7,7,7,2,56778,5,6,7,28,29]
count=0
target=7
for i in num_list:
    if(i==target):
        count+=1
print(count)
