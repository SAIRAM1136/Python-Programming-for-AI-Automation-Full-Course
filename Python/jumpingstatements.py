# Jumping statements : break & continue

#break: which is usual used to terminate the loop 
# for i in range(1,10):
#     if i==6:
#         break
#     print(i)
# print("Program exited")

#continue
for i in range(1,11):
    if i==1 or i==3 or i==5:
        continue
    print(i)
print("Program exited")
