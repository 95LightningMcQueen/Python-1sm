from book import Book, EBook


def main():
    simple_book = Book('Crime and Punishment', 'F. Dostoevsky', 1866)
    simple_book.get_info()
    print(f'Status: {simple_book.is_actual()}')
    my_ebook = EBook('Clean Code', 'Robert Martin', 2022, 15.5, 'PDF', 0)
    my_ebook.get_info()
    print(f'Size: {my_ebook.file_size} MB, Format: {my_ebook.format}')
    print(f'Is actual: {my_ebook.is_actual()}')
    print(f'Availability: {my_ebook.is_available()}')
    print(f'Price: {my_ebook.is_free()}')

if __name__ == "__main__":
    main()
