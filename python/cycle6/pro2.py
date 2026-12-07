class Publisher:
    def __init__(self):
        self.publisher_id = input("Enter Publisher ID: ")
        self.publisher_name = input("Enter Publisher Name: ")

    def display(self):
        print("\nPublisher ID:", self.publisher_id)
        print("Publisher Name:", self.publisher_name)


class Book(Publisher):
    def __init__(self):
        super().__init__()
        self.title = input("Enter Book Title: ")
        self.author = input("Enter Author Name: ")

    def display(self):
        super().display()
        print("Book Title:", self.title)
        print("Author:", self.author)


class Python(Book):
    def __init__(self):
        super().__init__()
        self.price = float(input("Enter Book Price: "))
        self.no_of_pages = int(input("Enter Number of Pages: "))

    def display(self):
        super().display()
        print("Price:", self.price)
        print("Number of Pages:", self.no_of_pages)



p = Python()
p.display()
