
cust_id = []
target = int(input("How many customer ID's :"))
for i in range(0, target):
	ele = int(input(f"ID Number {i + 1} :"))
	cust_id.append(ele)

print("Customer id's are :",cust_id)

def linear_search(cust_id , target):
	for i in range(0 , len(cust_id)):
		if(cust_id[i] == target):
			return i
			break
	return -1

def binary_search(ID , target):
	low = 0
	high = len(cust_id) - 1
	while(low <= high):
		mid = (low + high)//2
		print(f"Mid index {mid}")
	
		if(ID[mid] == target):
			return mid
		elif(ID[mid] > target):
			high = mid - 1
		else:
			low = mid + 1
	return -1

def menu():
	print("\n=====MENU=====")
	print("1. Linear Search")
	print("2. Binary Search")
	print("3. Exit")

while True:
	menu()
	choice = input("Enter your choice :")
	
	if choice == '1':
		key = int(input("Enter the Customer ID :"))
		res = linear_search(cust_id , key)
		
		if res != -1:
			print("Key is found at ",res)
		else:
			print("Key not found")
	elif choice == '2':
		sorted_id = sorted(cust_id)
		key = int(input("Enter the key :"))
		res = binary_search(sorted_id , key)
		
		if res != -1:
			print("Key is found")
		else:
			print("Key not found")
		
	elif choice == '3':	
		break




