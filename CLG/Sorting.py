
s_sort = []
size = int(input("Enter the size : "))
for i in range(size):
	ele = int(input("Enter the Elements in array : "))
	s_sort.append(ele)
	
print("User given array : ",s_sort)	
def bubble_sort(s_sort):
	n = len(s_sort)
	for i in range(0,n):
		for j in range(0,n-i-1):
			if(s_sort[j] > s_sort[j+1]):
				temp = s_sort[j] 
				s_sort[j] = s_sort[j+1]
				s_sort[j+1] = temp

	print("Sorted Array : ",s_sort)
def selection_sort(s_sort):
	n = len(s_sort)
	for i in range(0,n):
		for j in range(i+1,n):
			if s_sort[i] > s_sort[j]:
				temp = s_sort[i]
				s_sort[i] = s_sort[j]
				s_sort[j] = temp
			
	print("Sorted Array : ",s_sort)		
def menu():
	print("\n==== Menu ====")
	print("1. Bubble Sort")
	print("2. Selection")
	print("3. Exit")

while True:
	menu()
	choice = input("Enter your choice : ")
	if choice == '1':
		bubble_sort(s_sort)	
	elif choice == '2':
		selection_sort(s_sort)
	elif choice == '3':
		break					

