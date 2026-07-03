numbers=[]
print("----------------------------------------------\n----------------------------------------------")
print("-------------Bubble Sort explorer--------------")
print("----------------------------------------------\n----------------------------------------------")
while True:
    print("1.Start Bubble Sort")
    print("2.About Bubble Sort")
    print("3.Exit")
    choice=int(input("Enter your choice"))
    if choice == 1:
        print("=============starting Bubble sort==========")
        count=int(input("how many numbers ?"))
        for i in range(count):
            number=int(input(f"enter number {i+1}:"))
            numbers.append(number)
        orignal_list = numbers.copy()
        comparisons=0
        swaps=0
        for i in range(len(numbers)-1):
            print(f"\npass {i+1}")
            swapped=False
            for j in range(len(numbers)-1-i):
                print("comparing ", numbers[j], "and", numbers[j+1])
                comparisons=comparisons+1
                if numbers[j]>numbers[j+1]:
                    numbers[j],numbers[j+1]=numbers[j+1],numbers[j]
                    swaps=swaps+1
                    swapped=True
                    print("swap done")
                    print(numbers,"\n")
            if swapped==False:
                break
            print(f"after pass {i+1} list is :",numbers)
        print("----------------------------------------------\n----------------------------------------------")
        print("-------------Bubble Sort Summary--------------")
        print("----------------------------------------------\n----------------------------------------------")
        print("orignal_list", orignal_list)
        print("sorted_list",numbers)

        print("----------\n----------","\n Total Comparisons :",comparisons)
        print("----------\n----------","\n Total Swaps :",swaps)
    
    if choice ==2:
        print("the bubble sort is sorting algorthm which sorts the numbers in ascending order")
        break
    if choice == 3:
        print("thanks for using Algorithm Lab")
        break
