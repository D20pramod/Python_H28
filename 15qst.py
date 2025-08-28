# 15. Without using built-in functions, write a program to find the largest element in a list using a loop.

num_list=[1,4,3,2,5,6,7,28,29]
largest=0
for i in num_list:
    if(i>largest):
        largest=i
print("The largest number is", largest)