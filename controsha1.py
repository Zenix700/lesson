# Контрольная работа №1
# Задание: Управление библиотекой
# Создайте класс Book. Атрибуты:
# title - название книги, author - автор книги
# Методы: метод для вывода информации о книге

# Создайте класс Library
# Атрибуты: books - список книг
# Методы:
# add_book(book) - добавить книгу в библиотеку
# remove_book(title) - удалить книгу по названию
# метод для вывода всех книг библиотеки
# Реализуйте магический метод len(), который будет возвращать количество книг в библиотеке

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def show(self):
        print(self.title, self.author)


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, title):
        for book in self.books:
            if book.title == title:
                self.books.remove(book)

    def show_books(self):
        for book in self.books:
            book.show()

    def __len__(self):
        return len(self.books)


b1 = Book("1998", "ganganceli")
b2 = Book("1997", "Br br pataim")

lib = Library()
lib.add_book(b1)
lib.add_book(b2)

lib.show_books()
print(len(lib))