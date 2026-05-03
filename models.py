class Book:
    def __init__(self, title, author, year, copies):
        self.title = title
        self.author = author
        self.year = year
        self.copies = copies

    def show_info(self):
        print(f"Заглавие: {self.title}")
        print(f"Автор: {self.author}")
        print(f"Година: {self.year}")
        print(f"Налични бройки: {self.copies}")
        print("-" * 30)

    def borrow_book(self):
        if self.copies > 0:
            self.copies -= 1
            print(f"Успешно заехте книгата: {self.title}")
        else:
            print("Няма налични бройки от тази книга.")

    def return_book(self):
        self.copies += 1
        print(f"Успешно върнахте книгата: {self.title}")


class Library:
    def __init__(self, name):
        self.name = name
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Книгата беше добавена успешно.")

    def show_all_books(self):
        if len(self.books) == 0:
            print("В библиотеката няма добавени книги.")
        else:
            print(f"\nВсички книги в библиотека '{self.name}':")
            print("=" * 30)
            for book in self.books:
                book.show_info()

    def search_book_by_title(self, title):
        for book in self.books:
            if book.title.lower() == title.lower():
                return book
        return None

    def borrow_book_by_title(self, title):
        book = self.search_book_by_title(title)

        if book is not None:
            book.borrow_book()
        else:
            print("Книгата не беше намерена.")

    def return_book_by_title(self, title):
        book = self.search_book_by_title(title)

        if book is not None:
            book.return_book()
        else:
            print("Книгата не беше намерена.")

    def sort_books_by_year(self):
        if len(self.books) == 0:
            print("Няма книги за сортиране.")
        else:
            self.books.sort(key=lambda book: book.year)
            print("Книгите бяха сортирани по година на издаване.")

    def show_available_books(self):
        available_books = []

        for book in self.books:
            if book.copies > 0:
                available_books.append(book)

        if len(available_books) == 0:
            print("Няма налични книги в момента.")
        else:
            print("\nНалични книги:")
            print("=" * 30)
            for book in available_books:
                book.show_info()