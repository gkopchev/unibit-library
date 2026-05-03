from models import Book, Library
from colorama import Fore, init

init(autoreset=True)


def show_menu():
    print(Fore.CYAN + "\n====== МЕНЮ БИБЛИОТЕКА ======")
    print(Fore.YELLOW + "1. Покажи всички книги")
    print(Fore.YELLOW + "2. Добави нова книга")
    print(Fore.YELLOW + "3. Потърси книга по заглавие")
    print(Fore.YELLOW + "4. Заеми книга")
    print(Fore.YELLOW + "5. Върни книга")
    print(Fore.YELLOW + "6. Сортирай книгите по година")
    print(Fore.YELLOW + "7. Покажи само наличните книги")
    print(Fore.RED + "0. Изход")
    print(Fore.CYAN + "==============================")


def add_new_book(library):
    title = input("Въведете заглавие на книгата: ")
    author = input("Въведете автор: ")

    while True:
        try:
            year = int(input("Въведете година на издаване: "))
            break
        except ValueError:
            print(Fore.RED + "Моля въведете валидна година с цифри.")

    while True:
        try:
            copies = int(input("Въведете брой налични копия: "))
            if copies >= 0:
                break
            else:
                print(Fore.RED + "Броят копия не може да бъде отрицателен.")
        except ValueError:
            print(Fore.RED + "Моля въведете валидно число.")

    new_book = Book(title, author, year, copies)
    library.add_book(new_book)


def search_book(library):
    title = input("Въведете заглавие или част от заглавие за търсене: ")
    found_books = library.search_book_by_title(title)

    if len(found_books) > 0:
        print(Fore.GREEN + "\nНамерени книги:")
        print("=" * 30)

        for book in found_books:
            book.show_info()
    else:
        print(Fore.RED + "Книгата не беше намерена.")


def borrow_book(library):
    title = input("Въведете заглавие или част от заглавие на книгата, която искате да заемете: ")
    library.borrow_book_by_title(title)


def return_book(library):
    title = input("Въведете заглавие или част от заглавие на книгата, която искате да върнете: ")
    library.return_book_by_title(title)


def main():
    library = Library("Университетска библиотека")

    book1 = Book("Под игото", "Иван Вазов", 1894, 3)
    book2 = Book("Бай Ганьо", "Алеко Константинов", 1895, 2)
    book3 = Book("Тютюн", "Димитър Димов", 1951, 1)
    book4 = Book("Железният светилник", "Димитър Талев", 1952, 4)
    book5 = Book("Lords of the Rings", "J. R. R. Tolkien", 1954, 2)

    library.add_book(book1)
    library.add_book(book2)
    library.add_book(book3)
    library.add_book(book4)
    library.add_book(book5)

    while True:
        show_menu()
        choice = input("Изберете опция: ")

        if choice == "1":
            library.show_all_books()

        elif choice == "2":
            add_new_book(library)

        elif choice == "3":
            search_book(library)

        elif choice == "4":
            borrow_book(library)

        elif choice == "5":
            return_book(library)

        elif choice == "6":
            library.sort_books_by_year()
            library.show_all_books()

        elif choice == "7":
            library.show_available_books()

        elif choice == "0":
            print(Fore.GREEN + "Изход от програмата. Довиждане!")
            break

        else:
            print(Fore.RED + "Невалиден избор. Моля опитайте отново.")


if __name__ == "__main__":
    main()