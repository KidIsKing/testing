class Contact:
    def __init__(self, name, year_birth, is_programmer):
        self.name = name
        self.year_birth = year_birth
        self.is_programmer = is_programmer

    def age_define(self):
        if 1946 < self.year_birth < 1980:
            return "Олдскул"
        if self.year_birth >= 1980:
            return "Молодой"
        return "Старейшина"

    def programmer_define(self):
        if self.is_programmer:
            return "Программист"
        return "Нормальный"

    def show_contact(self):
        return (
            f"{self.name}, "
            f"возраст: {self.age_define()}, "
            f"статус: {self.programmer_define()}"
        )


# Создайте экземпляр класса Contact с необходимыми параметрами.
# Например, test_old_none_programmer = Contact('Пушкин', 1799, False).
test_old_none_programmer = Contact('Пушкин', 1799, False)

# Напишите assert и в нём проверьте,
# что метод programmer_define() этого экземпляра возвращает строку "Нормальный".
# Во втором assert проверьте, возвращает ли метод age_define() значение "Старейшина".
assert test_old_none_programmer.programmer_define() == "Нормальный"
assert test_old_none_programmer.age_define() == "Старейшина"

# Создайте новый экземпляр с другими параметрами;
# через assert проверьте, вернут ли и его методы ожидаемый результат.
test2 = Contact('Пушкин', 1999, True)
assert test2.programmer_define() == "Программист"

# Создайте столько экземпляров, сколько нужно,
# чтобы через разные assert проверить все методы во всех вариантах.
test3 = Contact('Пушкин', 1955, True)
assert test3.age_define() == "Олдскул"
test4 = Contact('Пушкин', 2018, True)
assert test4.age_define() == "Молодой"