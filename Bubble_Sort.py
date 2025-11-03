#The Various Sorting Algorithms are => Buble Sort, Selection Sort, Insertion Sort, Quick Sort, and Merge Sort

#Bubble Sort=>

def Bubble_Sort(mylist):
    for i in range(len(mylist)-1,0,-1):
        for j in range(i):
            if mylist[j]>mylist[j+1]:
                temp,mylist[j]= mylist[j], mylist[j+1]
                mylist[j+1] = temp
    return mylist
                
                
l1=[50,90,20,100,500,77,53]
test=Bubble_Sort(l1)
print(test)