#Alternative to linear search!
#For Big Lists!
#The Elements must be sorted before-hand for binary search!
#The Key is compared and search starts from the middle element, if key==middle element then the search ends!
#if the key is smaller than the middle element the we only search in the 1st half of the list!
#else if the key is  greater than the middle element of the list the we only search in the 2nd half of the list!



#Program Execution Start Here==>

#write a program for binary search=>\

def Binary_Search(mylist,key):
    low=0
    high=len(mylist)-1
    while low<=high:
        mid=(low+high)//2 #find the middle index 
        if mylist[mid]==key: #if key matches the mid index element
            return mid #if so return index
        elif key>mylist[mid]: #else if key is greater
            low=mid+1
        else:
            high=mid-1
    return -1 #if not match return -1



Mylist=[20,30,40,70,90,200,500,900]
print(Mylist) 
key = eval(input("Enter the number to search "))
x=Binary_Search(Mylist,key)
if (x==-1):
    print("Key is not present in the list")
else:
    print("Key is present in the list and is found at index", x+1)