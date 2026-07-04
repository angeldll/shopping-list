import json

class Item:
    def __init__(self, name, price, category):
        self.name = name
        self.price = price
        self.category = category
    def __str__(self):
        return f"{self.name} - {self.price} руб. ({self.category})"
    def to_dict(self):
        return {"name": self.name, "price": self.price, "category": self.category}

    @classmethod
    def from_dict(cls, data):
        return cls(
            data["name"],
            data["price"],
            data["category"]
        )
    def update_price(self, new_price):
        while True:
            if new_price <= 0:
                print("Новая цена должна быть больше нуля!")
                return False
            if new_price == self.price:
                print(f"Новая цена должна отличаться от текущей цены: ({self.price} руб.)")
                return False
            else:
                self.price = new_price
                print(f"Цена изменена на {new_price} руб. !")
                return True

class ShopList:
    def __init__(self, filename="shoplist.json"):
        self.filename = filename
        self.items = {}
    def __len__(self):
        return len(self.items)
    def __str__(self):
        return f"Список покупок '{self.filename}': {len(self.items)} товаров"
    def add(self, name, price, category="общее"):
        if name in self.items:
            print("Этот товар уже есть в списке!")
        else:
            item = Item(name, price, category)
            self.items[name] = item
            print(f"Товар {name} был добавлен!")
    def remove(self, name):
        if name in self.items:
            del self.items[name]
            print(f"Товар {name} был удалён!")
        else:
            print(f"Товара {name} нету в списке!")
    def find(self, name):
        if name in self.items:
            print(self.items[name])
        else:
            print(f"Товара {name} нету в списке!")
    def show_all(self):
        total = 0
        if len(self.items) > 0:
            for i in self.items:
                print(self.items[i])
                total += self.items[i].price
            print(f"Общая стоимость товаров: {total} руб.")
        else:
            print("В списке нет товаров!")
    def save(self):
        data = {}
        for name, item in self.items.items():
            data[name] = item.to_dict()
        with open(self.filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
            print(f"{self.filename} успешно сохранён!")
    def load(self):
        try:
            with open(self.filename, "r", encoding="utf-8") as f:
                data = json.load(f)
                self.items = {}
                for name, item in data.items():
                    self.items[name] = Item.from_dict(item)
        except FileNotFoundError:
            print("Ошибка! Файл не найден!")
            self.items = {}
        except (KeyError, json.JSONDecodeError):
            print("Файл повреждён, начинаем с пустого списка")
            self.items = {}

def show_menu():
    print("=" * 40)
    print("🛒 СПИСОК ПОКУПОК")
    print("=" * 40)
    print("1. Показать все товары")
    print("2. Добавить товар")
    print("3. Удалить товар")
    print("4. Найти товар")
    print("5. Изменить цену")
    print("0. Выход")
    print("=" * 40)


def main():
    sl = ShopList()
    sl.load()  # загрузить прошлый список

    while True:
        show_menu()
        choice = input("Выберите действие: ")
        if choice == "1":
            sl.show_all()
        elif choice == "2":
            print("=" * 40)
            print("➕ ДОБАВЛЕНИЕ ТОВАРА")
            print("=" * 40)
            print("Введите данные для добавления товара!")
            add_name = input("Введите имя товара\n> ")
            while True:
                try:
                    add_price = int(input("Введите цену товара\n> "))
                    break
                except ValueError:
                    print("Ошибка! Цена должна быть числом!")
            add_category = input("Введите категорию товара\n> ")
            sl.add(add_name, add_price, add_category)
        elif choice == "3":
            print("=" * 40)
            print("❌ УДАЛЕНИЕ ТОВАРА")
            print("=" * 40)
            remove_name = input("Введите имя товара для удаления")
            sl.remove(remove_name)
        elif choice == "4":
            print("=" * 40)
            print("🔎 ПОИСК ТОВАРА")
            print("=" * 40)
            find_input = input("Введите название товара для поиска\n>")
            sl.find(find_input)
        elif choice == "5":
            print("=" * 40)
            print("💥 ИЗМЕНЕНИЕ ЦЕНЫ ТОВАРА")
            print("=" * 40)
            name = input("Введите имя товара для изменения цены\n> ")
            if name in sl.items:
                while True:
                    try:
                        new_price = int(input("Введите новую цену\n> "))
                    except ValueError:
                        print("Цена должна быть целым числом!")
                        continue
                    if sl.items[name].update_price(new_price):
                        break
            else:
                print("Такого товара нет в списке!")

        elif choice == "0":
            sl.save()
            print("До встречи! 👋")
            break
        else:
            print("Неверный выбор, попробуйте снова")


if __name__ == "__main__":
    main()