# 13. Create a list and print only the elements at odd indices.
num_list=[1,4,3,2,5,6,7,28,29]
for i in range(0, len(num_list)+1):
    if(i%2!=0):
        print(num_list[i])