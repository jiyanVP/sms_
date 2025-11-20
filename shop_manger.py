class Product:
    def __init__(self,tittle,price,year):
        self.tittle = tittle
        self.price = price
        self.year = year
        self.type = ''

class Shop:
    def __init__(self,tittle,phone):
        self.tittle = tittle
        self.phone = phone
        self.baza = []

    def add_water(self):
        tittle = input("Tittle:")
        price = int(input("Price:"))
        year = int(input("Year:"))
        p = Product(tittle,price,year)
        p.type = 'water'
        self.baza.append(p)

    def add_food(self):
        tittle = input("Tittle:")
        price = int(input("Price:"))
        year = int(input("Year:"))
        p = Product(tittle,price,year)
        p.type = 'food'
        self.baza.append(p)

    def view_water(self):
        for item in self.baza:
            if item.type == 'water':
                print("suv mahsulotlari")
                print(f"Tittle: {item.tittle} price: {item.price} year: {item.year} type: {item.type}")
    def view_food(self):
        for item in self.baza:
            if item.type == 'food':
                print("Foods")
                print(f"Tittle: {item.tittle} price: {item.price} year: {item.year} type: {item.type}")
    def view_all(self):
        for item in self.baza:
            print(f"Tittle: {item.tittle} price: {item.price} year: {item.year} type: {item.type}")

    def del_prodocts(self):
        del_pr = input("Ochrmoqchi bolgan tovaringizni nomini kriting:")

        for item in self.baza:
            if item.tittle == del_pr:
                self.baza.remove(item)
                print(f"{del_pr} tovar ochirldi>>")
                return

            print(">>Bunday tovar yoq>>")

    def update_prodocts(self):
        name = input("Qaysi mahsulotni tahrirlamoqchisiz:")

        for item in self.baza:
            if item.tittle == name:
                print("1.Nomini ozgartirish>>")
                print("2.Narxini ozgartirish>>")
                print("3.Yilini ozgartirish>>")

                kod = input("Tanlang:")

                if kod == '1':
                    item.tittle = input("Yangi nomni kriting>>")
                elif kod == '2':
                    item.price = input("Yangi narxni kriting>>")
                elif kod == '3':
                    item.year = input("Yangi yilni kriting>>")
                else:
                    print("Tanlovda xatolik bor<<")

                print("Tovar tahrirlandi>>")
                return

shop1 = Shop('shopp',123456)

def shop_manager(shop:Shop):
    while True:
        kod = input(f" 1.Add water \n 2.Add food \n 3.View products \n 4.Update products \n 5.Delete products \n 6.break")
        if kod == '1':
            shop.add_water()
        elif kod == '2':
            shop.add_food()
        elif kod == '3':
            vieww = input(f" 1. Suv mahsulotlarini korish \n 2.Foods")
            if vieww == '1':
                shop.view_water()
            elif vieww == '2':
                shop.view_food()
        elif kod == '4':
            shop.update_prodocts()
        elif kod == '5':
            shop.del_prodocts()
        elif kod == '6':
            break

shop_manager(shop1)









