class DeliveryAddress:
    def __init__(self, building_number, street, city, ):
        self.building_number = building_number
        self.street = street
        self.city = city

    def GetFullAddress(self):
        return f"{self.street} {self.city} {self.building_number}"


class Shipment:
    def __init__(self, destenation, weight, deliveryFee, description, tracking_code):
        self.delivery_address = destenation
        self.__weight = weight
        self.__deliveryFee = deliveryFee
        self.__description = description
        self.__tracking_code = tracking_code

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def weight(self):
        return self.__weight

    @property
    def deliveryFee(self):
        return self.__deliveryFee

    @property
    def description(self):
        return self.__description

    @weight.setter
    def weight(self, value):
        if value > 0:
            self.__weight = value

    @deliveryFee.setter
    def deliveryFee(self, value):
        if value > 0:
            self.__deliveryFee = value

    @description.setter
    def description(self, value):
        if value != "":
            self.__description = value

    @property
    def Fee_cost(self):
        return self.__deliveryFee + (self.__weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__deliveryFee = new_fee

    def PrintShipment(self):
        print(f"Tracking Code : {self.__tracking_code}")
        print(f"Description   : {self.__description}")
        print(f"Weight        : {self.__weight} KG")
        print(f"Delivery Fee  : {self.__deliveryFee} EGP")
        print(f"Estimated Cost: {self.Fee_cost} EGP")


class StandardShipment(Shipment):
    def __init__(self, destenation, weight, deliveryFee, description, tracking_code):
        super().__init__(destenation, weight, deliveryFee, description, tracking_code)

    def PrintShipment(self):
        print("Standard Shipment\n")
        super().PrintShipment()


class ExpressShipment(Shipment):
    def __init__(self, destenation, weight, deliveryFee, description, tracking_code, extra_fee):
        super().__init__(destenation, weight, deliveryFee, description, tracking_code)
        self.__extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if value >= 0:
            self.__extra_fee = value

    @property
    def Fee_cost(self):
        return self.deliveryFee + (self.weight * 5) + self.__extra_fee

    def PrintShipment(self):
        print("Express Shipment\n")
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description   : {self.description}")
        print(f"Weight        : {self.weight} KG")
        print(f"Delivery Fee  : {self.deliveryFee} EGP")
        print(f"Extra Fee     : {self.__extra_fee} EGP")
        print(f"Estimated Cost: {self.Fee_cost} EGP")


class InternationalShipment(Shipment):
    def __init__(self, destenation, weight, deliveryFee, description, tracking_code, country, customs_fee):
        super().__init__(destenation, weight, deliveryFee, description, tracking_code)
        self.__country = country
        self.__customs_fee = customs_fee

    @property
    def country(self):
        return self.__country

    @country.setter
    def country(self, value):
        if value != "":
            self.__country = value

    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if value >= 0:
            self.__customs_fee = value

    @property
    def Fee_cost(self):
        return self.deliveryFee + (self.weight * 5) + self.__customs_fee

    def PrintShipment(self):
        print("International Shipment\n")
        print(f"Tracking Code      : {self.tracking_code}")
        print(f"Description        : {self.description}")
        print(f"Weight             : {self.weight} KG")
        print(f"Delivery Fee       : {self.deliveryFee} EGP")
        print(f"Destination Country: {self.__country}")
        print(f"Customs Fee        : {self.__customs_fee} EGP")
        print(f"Estimated Cost     : {self.Fee_cost} EGP")


class DeliveryCenter:
    def __init__(self, center_name):
        self.center_name = center_name
        self.__shipments = []
        self.__capacity = 20

    def add_shipment(self, shipment):
        if len(self.__shipments) < self.__capacity:
            self.__shipments.append(shipment)
            print("Shipment Added Successfully.")
        else:
            print("Delivery center is full!")

    def remove_shipment(self, tracking_code):
        for s in self.__shipments:
            if s.tracking_code == tracking_code:
                self.__shipments.remove(s)
                return
        print("Shipment not found.")

    def __getitem__(self, index):
        return self.__shipments[index]

    def PrintAllShipments(self):
        print("\n" + "=" * 45)
        print(f"Delivery Center : {self.center_name}")
        print("=" * 45)
        for i, s in enumerate(self.__shipments):
            s.PrintShipment()
            if i < len(self.__shipments) - 1:
                print("\n" + "-" * 45 + "\n")


# --- Interactive Program ---
name = input("Enter Delivery Center Name:\n")
center = DeliveryCenter(name)

while True:
    print("\n1. Add Standard Shipment")
    print("2. Add Express Shipment")
    print("3. Add International Shipment")
    print("4. Print All Shipments & Exit")

    choice = input("Choose an option (1-4): ")

    if choice in ["1", "2", "3"]:
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = float(input("Weight (KG): "))
        fee = float(input("Delivery Fee (EGP): "))

        city = input("City: ")
        street = input("Street: ")
        b_num = input("Building Number: ")
        addr = DeliveryAddress(b_num, street, city)

        if choice == "1":
            s = StandardShipment(addr, weight, fee, desc, code)
        elif choice == "2":
            extra = float(input("Extra Fee (EGP): "))
            s = ExpressShipment(addr, weight, fee, desc, code, extra)
        elif choice == "3":
            country = input("Destination Country: ")
            customs = float(input("Customs Fee (EGP): "))
            s = InternationalShipment(addr, weight, fee, desc, code, country, customs)

        center.add_shipment(s)

    elif choice == "4":
        center.PrintAllShipments()
        break
    else:
        print("Invalid choice, try again.")
