import re


class Contact:
    def __init__(self, name, phone, email):
        self.name = name
        self.phone = phone
        self.email = email


class ContactManager:
    def __init__(self):
        self.baza = []

    def add_contact(self):
        son = r'^[\+]?[(]?[0-9]{3}[)]?[-\s\.]?[0-9]{3}[-\s\.]?[0-9]{4,6}$'
        emm = r'[^@ \t\r\n]+@[^@ \t\r\n]+\.[^@ \t\r\n]+'
        ism = r'^[A-Za-zÀ-ÖØ-öø-ÿʻʼ‘’`‘-]+(?: [A-Za-zÀ-ÖØ-öø-ÿʻʼ‘’`‘-]+)*$'

        name = input("Name: ")
        if not re.match(ism, name):
            print("=== Ism noto‘g‘ri kiritilgan ===")
            return

        phone = input("Telefon raqam: ")
        if not re.match(son, phone):
            print("=== Raqam noto‘g‘ri kiritilgan ===")
            return

        email = input("Email: ")
        if not re.match(emm, email):
            print("=== Email noto‘g‘ri kiritilgan ===")
            return

        contact = Contact(name, phone, email)
        self.baza.append(contact)
        print("<< Kontakt muvaffaqiyatli qo‘shildi >>")

    def view_contacts(self):
        if not self.baza:
            print("Kontaktlar yo‘q!")
            return

        print("\n--- Kontaktlar ro‘yxati ---")
        for c in self.baza:
            print(f"Name: {c.name} | Phone: {c.phone} | Email: {c.email}")

    def contact_update(self):
        self.view_contacts()

        email = input("\nYangilamoqchi bo‘lgan kontakt emailini kiriting: ")

        contact = None
        for c in self.baza:
            if c.email == email:
                contact = c
                break

        if contact is None:
            print("Bunday email topilmadi!")
            return

        print("\n== Email topildi, yangilash mumkin ==")

        new_name = input(f"Yangi ism ({contact.name}): ")
        new_phone = input(f"Yangi raqam ({contact.phone}): ")
        new_email = input(f"Yangi email ({contact.email}): ")

        if new_name:
            contact.name = new_name
        if new_phone:
            contact.phone = new_phone
        if new_email:
            contact.email = new_email

        print("=== Kontakt muvaffaqiyatli yangilandi ===")

    def delete_contact(self):
        phone = input("O‘chirmoqchi bo‘lgan kontakt raqamini kiriting: ")

        for c in self.baza:
            if c.phone == phone:
                self.baza.remove(c)
                print(">> Kontakt o‘chirildi <<")
                return

        print(">> Bunday kontakt topilmadi <<")

    def send_sms(self):
        phone = input("SMS yubormoqchi bo‘lgan kontakt raqamini kiriting: ")

        contact = None
        for c in self.baza:
            if c.phone == phone:
                contact = c
                break

        if contact is None:
            print("Bunday raqam topilmadi!")
            return

        print(f"\nKontakt topildi: {contact.name} ({contact.phone})")
        sms = input("SMS matnini yozing: ")

        print(f"\n>>> SMS yuborildi!\n{contact.name} ({contact.phone}) ga yuborilgan matn:")
        print(f"\"{sms}\"")

    def contact_manager(self):
        while True:
            kod = input(f"1.Tahrirlash \n 2.Kontankt qoshish \n 3.Kontaktlarni korish \n 4.Kontaktni ochirish \n 5.Sms hizmati \n 6.Break ")

            if kod == "1":
                self.contact_update()
            elif kod == "2":
                self.add_contact()
            elif kod == "3":
                self.view_contacts()
            elif kod == "4":
                self.delete_contact()
            elif kod == '5':
                self.send_sms()
            elif kod == "6":
                print("<< Siz tizimdan chiqdingiz >>")
                break

manager = ContactManager()
manager.contact_manager()
