from datetime import date


class Book:
	def __init__ (self, title, author, year):
		self.title = title
		self.author = author
		self.year = year

	def get_info(self):
		print(f'Title: {self.title}')
		print(f'Author: {self.author}')
		print(f'Year: {self.year}')

	def is_actual(self):
		current_year = date.today().year
		if current_year - self.year > 5:
			return 'Book is not actual'
		return 'Book is actual'
		
class EBook(Book):
	def __init__(self, title, author, year, file_size, format, price = 0):
		super(EBook, self).__init__(title, author, year)
		self.file_size = file_size
		self.format = format
		self.price = price

	def is_available(self):
		if self.file_size < 0:
			return 'File is unavaible'
		return 'File is avaible'

	def is_free(self):
		if self.price != 0:
			return f"Book's value is: {self.price} dollars."
		return 'Book is free'
	