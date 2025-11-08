class BookStoreManager:
    global_inventory = []  # {"branch_name": [{books}]}
    

    def __init__(self, branch_name: str):
        self.branch_name = branch_name
        self.local_inventory = []  # list of dictionary | book_name, stock 

    def buy_book(self, book:str = None, quantity: int = 1) -> dict:
        # search if book is existing in current branch.
        for each_entry in self.local_inventory:
            print(each_entry)
            if book.lower() == each_entry['book_name'].lower():
                if each_entry['stock'] > 0:
                    each_entry['stock'] -= 1
                    return {
                        "message": "Book Purchased."
                        }

                else:
                    return {
                        "message": "out of stock"
                    }
            
        else:
            return {
                "message": "Book is does not exist."
            }

    def add_stock(self, book_name):
        # check if book already exist.
        # if existing stock += 1
        self.global_inventory.append({
            "branch": self.branch_name,
            "book": book_name,
            "stock": 0
        })

    def add_stock_local():
        pass

    def find_book_in_global_inventory(self):
        # get branch books
        branch_books = self.global_inventory[self.branch_name]

    def check_inventory(self):
        return self.local_inventory

    def inquire_book(self):
        pass

    def return_book(self):
        pass


qc_branch = BookStoreManager("Quezon City")
manila_branch = BookStoreManager("Manila")

qc_branch.add_stock("A Bridge too far")
qc_branch.add_stock("A Bridge too far")
qc_branch.add_stock("A Bridge too far")
