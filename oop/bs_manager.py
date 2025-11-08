from uuid import uuid4

class BookStoreManager:
    global_inventory = {}  # per branch contains list of books


    def __init__(self, branch_name): 
        self.branch_name = branch_name
        self.local_inventory = {}  # needs fast look up for long term
        

    def add_local_inventory(self, book_name: str, quantity: int = 1, isbn: int = 0):
        # check if isbn exist
        if isbn in self.local_inventory.keys():
            self.local_inventory['isbn']['']
        
        else: 
            data_entry = {
                "isbn": {
                    "book_name": book_name,
                    "quantity": quantity
                }
            }
            print("Inserting new record.")
    
    def add_global_inventory(self, branch: str , data_entry: dict):
        # check if branch exist
        # check if isbn exist
        pass


qc_branch = BookStoreManager("QC")
qc_branch.add_local_inventory("Ryan Holidays", 1, uuid4)
print(qc_branch.branch_name)
print(qc_branch.local_inventory)
