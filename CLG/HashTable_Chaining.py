'''
    Problem :
        Implement a hash table of size 10 and use the division method as a hash function.
        In case of a collision, use chaining. Implement the following operations:

            i) Insert(key): Insert key-value pairs into the hash table.
            
            ii) Search(key): Search for the value associated with a given key.

            iii) Delete(key): Delete a key-value pair from the hash table.
'''

class HashTable:
    """
        A class to represent a hash table with chaining for collision resolution.
    """
    def __init__(self, size=10):
        """
            Initializes the hash table.
            :param size: The size of the hash table.
        """
        self.size = size
        # Initialize the table with empty lists for chaining
        self.table = [[] for _ in range(size)]

    def _hash_function(self, key):
        """
            Division method hash function.
            :param key: The key to hash.
            :return: The index for the key.
        """
        # A simple way to handle non-integer keys is to use their built-in hash
        return hash(key) % self.size

    def insert(self, key, value):
        """
            Inserts a key-value pair into the hash table.
            If the key already exists, it updates the value.
            :param key: The key.
            :param value: The value associated with the key.
        """
        # Get the index for the key
        index = self._hash_function(key)
        # Get the bucket (chain) at the index
        bucket = self.table[index]

        # Check if the key already exists in the bucket
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                # Update the value if the key is found
                bucket[i] = (key, value)
                print(f"\nKey '{key}' updated with new value: '{value}'.")
                return

        # If the key does not exist, append the new key-value pair to the chain
        bucket.append((key, value))
        print(f"\nInserted key '{key}' with value '{value}'.")

    def search(self, key):
        """
            Searches for a value by its key.
            :param key: The key to search for.
            :return: The value associated with the key, or None if not found.
        """
        # Get the index for the key
        index = self._hash_function(key)
        # Get the bucket (chain) at the index
        bucket = self.table[index]

        # Search for the key in the bucket
        for existing_key, value in bucket:
            if existing_key == key:
                print(f"\n🔎 Found key '{key}': The associated value is '{value}'.")
                return value

        # If the key is not found in the bucket
        print(f"\nKey '{key}' not found.")
        return None

    def delete(self, key):
        """
            Deletes a key-value pair from the hash table.
            :param key: The key to delete.
        """
        # Get the index for the key
        index = self._hash_function(key)
        # Get the bucket (chain) at the index
        bucket = self.table[index]

        # Find the key in the bucket and remove it
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                # Remove the key-value pair from the list
                del bucket[i]
                print(f"\n🗑️ Deleted key '{key}'.")
                return

        # If the key is not found
        print(f"\nKey '{key}' not found for deletion.")

    def display(self):
        """
            Displays the contents of the hash table.
            """
        print("\n----- Hash Table Contents -----")
        for i, bucket in enumerate(self.table):
            # Format the bucket content for better readability
            bucket_content = " -> ".join([f"({k}: {v})" for k, v in bucket])
            print(f"Bucket {i}: [ {bucket_content} ]")
        print("-----------------------------\n")

def get_key_input(prompt="Enter key: "):
    """Helper function to get and try to convert key to int."""
    key_str = input(prompt)
    try:
        # Try to convert to integer if possible, as it's common for examples
        return int(key_str)
    except ValueError:
        # Otherwise, use the string itself as the key
        return key_str

def main():
    """
        Main function to run the menu-driven hash table program.
    """
    # Create a hash table of size 10
    ht = HashTable(10)
    print("Hash Table created with size 10.")

    while True:
        # Display menu options
        print("\n--- Hash Table Operations ---")
        print("1. Insert a key-value pair")
        print("2. Search for a value by key")
        print("3. Delete a key-value pair")
        print("4. Display the hash table")
        print("5. Exit")
        print("-----------------------------")

        choice = input("Enter your choice (1-5): ")

        if choice == '1':
            # Insert operation
            key = get_key_input("Enter the key to insert: ")
            value = input("Enter the value to insert: ")
            ht.insert(key, value)

        elif choice == '2':
            # Search operation
            if not any(ht.table):
                print("\nHash Table is empty. Nothing to search.")
                continue
            key = get_key_input("Enter the key to search for: ")
            ht.search(key)

        elif choice == '3':
            # Delete operation
            if not any(ht.table):
                print("\nHash Table is empty. Nothing to delete.")
                continue
            key = get_key_input("Enter the key to delete: ")
            ht.delete(key)

        elif choice == '4':
            # Display operation
            ht.display()

        elif choice == '5':
            # Exit the program
            print("\nExiting the program. Goodbye!")
            break

        else:
            # Handle invalid input
            print("\nInvalid choice. Please enter a number between 1 and 5.")

# Run the main program
if __name__ == "__main__":
    main()

'''
    While running the Code:
        1) Use Integer for KEYS
        2) USe Names for VALUES
'''