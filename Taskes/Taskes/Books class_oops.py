class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year

    def getBookInfo(self):
        return "Title: " + self.title + ", Author: " + self.author + ", Year: " + str(self.year)

book1 = Book("Python", "Guido van Rossum", 1989)
print(book1.getBookInfo())
