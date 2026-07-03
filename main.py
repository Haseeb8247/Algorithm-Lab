def main():
    while True:
        menu()
        choice=int(input("Enter your choice"))
        if choice == 1:
            bubble_sort()
        elif choice ==2:
            about()
            
        elif choice == 3:
            print("thanks for using Algorithm Lab")
            break
def menu():
    print("----------------------------------------------\n----------------------------------------------")
    print("-------------Bubble Sort explorer--------------")
    print("----------------------------------------------\n----------------------------------------------")
    print("1.Start Bubble Sort")
    print("2.About Bubble Sort")
    print("3.Exit")
def about():
    print("""
Bubble Sort is the simplest comparison-based sorting algorithm that works by
repeatedly swapping adjacent elements if they are in the wrong order.

The algorithm gets its name because smaller or larger elements "bubble" up
to their correct positions at the end of each pass, much like air bubbles
rising in water.
""")
def bubble_sort():
        numbers=[]
        print("=============starting Bubble sort==========")
        count=int(input("how many numbers ?"))
        for i in range(count):
            number=int(input(f"enter number {i+1}:"))
            numbers.append(number)
        original_list = numbers.copy()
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
            if not swapped:
                break
            print(f"after pass {i+1} list is :",numbers)
        print("----------------------------------------------\n----------------------------------------------")
        print("-------------Bubble Sort Summary--------------")
        print("----------------------------------------------\n----------------------------------------------")
        print("Original_List", original_list)
        print("Sorted_List",numbers)

        print("----------\n----------","\n Total Comparisons :",comparisons)
        print("----------\n----------","\n Total Swaps :",swaps)


main()

