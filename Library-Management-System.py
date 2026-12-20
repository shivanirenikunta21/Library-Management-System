class Book:
 def __init__(self,title,author):
  self.title=title
  self.author=author
  self.is_available=True
 def borrow_book(self):
  if self.is_available:
   print("Book borrowed successfully")
   self.is_available=False
  else:
   print("Book is not available")
 def return_book(self):
    if not self.is_available:
        self.is_available = True
        print("Book returned successfully")
    else:
        print("Book was not borrowed")
 def display(self):
  print("title=",self.title)
  print("author=",self.author)
  print("Available=",self.is_available)
b=Book("Python Basics","John")
b.display()
b.borrow_book()
b.borrow_book()
b.return_book()
b.display()