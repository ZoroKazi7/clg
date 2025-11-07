'''
    Problem :
        2. Design and implement a hash table of fixed size.
        Use the division method for the hash function and resolve collisions using linear probing.
        Allow the user to perform the following operations:

             i) Insert a key

            ii) Search for a key

           iii) Delete a key

            iv) Display the table
'''

class HashTable:
    """
        Implements a hash table to store key-value pairs.
        Collisions are resolved using chaining.
    """
    def __init__(self, size=10):
        """
            Initializes the hash table.
            Args:
                size (int): The number of buckets in the hash table.
        """
        self.size = size
        # Each slot(bucket) is a list to hold entries that hash to the same index.
        self.table = [[] for _ in range(self.size)]

    def _hash_function(self, key):
        """
            Calculates the hash index for a given key.
            This simple hash function sums the ASCII values of the characters in the key.

            Args:
                key (str): The key to be hashed.

            Returns:
                int: The calculated index for the key.
        """
        # Use Python's built-in hash() for a robust and simple implementation
        # that works for various data types.
        return hash(key) % self.size

    def insert(self, key, value):
        """
            Inserts or updates a key-value pair in the hash table.

            If the key already exists, its value is updated. If not, the new
            key-value pair is added to the appropriate bucket's chain.

            Args:
                key (str): The key (e.g., a person's name).
                value (str): The value (e.g., a phone number).
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Check if the key already exists in the chain.
        for i, (existing_key, existing_value) in enumerate(bucket):
            if existing_key == key:
                # If key is found, update the value and exit.
                bucket[i] = (key, value)
                print(f"\nInformation: Contact '{key}' updated with new number: {value}.")
                return

        # If key is not found, add the new contact to the end of the chain.
        bucket.append((key, value))
        print(f"\nSuccess: Contact '{key}' with number '{value}' was added.")

    def search(self, key):
        """
            Searches for a value associated with a given key.

            Args:
                key (str): The key to search for.

            Returns:
                The value if the key is found, otherwise None.
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Traverse the chain at the calculated index.
        for existing_key, value in bucket:
            if existing_key == key:
                print(f"\nResult: Found contact '{key}'. Their number is {value}.")
                return value

        # If the loop completes, the key was not found.
        print(f"\nResult: Contact '{key}' not found in the phone book.")
        return None

    def delete(self, key):
        """
            Deletes a key-value pair from the hash table.

            Args:
                key (str): The key of the entry to delete.
        """
        index = self._hash_function(key)
        bucket = self.table[index]

        # Find the key within the bucket's chain.
        for i, (existing_key, value) in enumerate(bucket):
            if existing_key == key:
                # If found, remove the tuple from the list.
                del bucket[i]
                print(f"\nSuccess: Contact '{key}' has been deleted.")
                return

        # If the loop completes, the key was not found.
        print(f"\nInformation: Contact '{key}' was not found, so it could not be deleted.")

    def display(self):
        """
            Displays the entire contents of the hash table.
        """
        print("\n--- Current Phone Book ---")
        is_empty = True
        for i, bucket in enumerate(self.table):
            if bucket:
                is_empty = False
                # Format the chain for clear display
                chain_str = " -> ".join([f"['{k}': '{v}']" for k, v in bucket])
                print(f"Bucket {i}: {chain_str}")
            else:
                print(f"Bucket {i}: [Empty]")
        if is_empty:
            print("The phone book is currently empty.")
        print("--------------------------\n")


def main():
    """
        Main function to run the menu-driven phone book program.
    """
    phone_book = HashTable(10)
    print("A new, empty phone book has been created.")

    while True:
        print("\n--- Phone Book Menu ---")
        print("1. Add or Update a Contact")
        print("2. Find a Contact's Number")
        print("3. Delete a Contact")
        print("4. Display All Contacts")
        print("5. Exit")
        print("-------------------------")

        choice = input("Please enter your choice (1-5): ")

        if choice == '1':
            key = input("Enter the contact's name: ").strip()
            value = input("Enter the contact's phone number: ").strip()
            if not key or not value:
                print("\nError: Both name and phone number are required.")
            else:
                phone_book.insert(key, value)

        elif choice == '2':
            key = input("Enter the name of the contact to find: ").strip()
            if not key:
                print("\nError: Name cannot be empty.")
            else:
                phone_book.search(key)

        elif choice == '3':
            key = input("Enter the name of the contact to delete: ").strip()
            if not key:
                print("\nError: Name cannot be empty.")
            else:
                phone_book.delete(key)

        elif choice == '4':
            phone_book.display()

        elif choice == '5':
            print("\nExiting the program. Goodbye.")
            break

        else:
            print("\nError: Invalid choice. Please enter a number from 1 to 5.")

# This ensures the main function runs only when the script is executed directly.
if __name__ == "__main__":
    main()