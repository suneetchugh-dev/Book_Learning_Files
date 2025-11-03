 #linear Search aka sequential search==>
 #This searching algorithm is convenient for small list 
 
def Linear_Search(mylist,key):
    for i in range(len(mylist)):
        if mylist[i]==key:
            return i
            break
    return -1


mylist=[20,30,100,45,77,93,29]
ele = int(input("Enter the element you want to search in the list: "))
L1 = Linear_Search(mylist,ele)    
if L1!=-1:
    print("The Element is found at index",L1)
else:
    print("The Following element",ele,"is not found in the list")