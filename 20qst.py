# 20. Write a function is_present(lst, x) that takes a list and a number x and returns True if x is in the list, otherwise False.



def is_present(lit, number):
        is_per=True
        for i in range(0, len(lit)):
            if(lit[i]==number):
                is_per= True
                break
            else:
                is_per=False
        return is_per
print(is_present([1,2,3,4,5,6,7,8],24))
    

