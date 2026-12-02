class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number      #بونص بقا

    def GetFullAddress(self):
        return f"city:{self.city} ,street: {self.street},buildingnumber: {self.building_number}"

    def Copy(self):
        return DeliveryAddress(self.city, self.street, self.building_number)


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = description
        self.__weight = weight
        self.__delivery_fee = delivery_fee
        self.destination = destination

    @property
    def tracking_code(self):
        return self.__tracking_code

    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if value != "":
            self.__description = value

    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if value > 0:
            self.__weight = value

    @property
    def deliveryfee(self):
        return self.__delivery_fee

    @property
    def Fee_cost(self):
        return self.deliveryfee + (self.__weight * 5)

    def UpdateDeliveryFee(self, new_fee):
        if new_fee > 0:
            self.__delivery_fee = new_fee

    def PrintShipment(self):
        print(f"yourcode:{self.__tracking_code},description:{self.__description},weight:{self.__weight},deliveryfees:{self.__delivery_fee},yourdestination:{self.destination.GetFullAddress()},totalcost:{self.Fee_cost}")


class DeliveryCenter:
    def __init__(self):
        self.__shipments = [None] * 10

    def add_shipment(self, shipment):
        for i in range(10):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True
        return False

    def indexer(self, index, shipment=None):
        if 0 <= index < 10:
            if shipment is None:
                return self.__shipments[index]
            else:
                self.__shipments[index] = shipment
        else:
            if shipment is None:
                return None



def main():
    center = DeliveryCenter()

    for i in range(3):
        print(f"Enter Shipment {i + 1} Data")
        code = input("Tracking Code: ")
        desc = input("Description: ")
        weight = float(input("Weight: "))
        fee = float(input("Delivery Fee: "))
        city = input("City: ")
        street = input("Street: ")
        building = int(input("Building Number: "))

        addr = DeliveryAddress(city, street, building)
        s = Shipment(code, desc, weight, fee, addr)
        if center.add_shipment(s):
            print("\nShipment added successfully.\n")

    print("--- All Shipments")
    for i in range(3):
        s = center.indexer(i)
        if s is not None:
            s.PrintShipment()

    search_code = input("\nEnter a tracking code to search: ")
    found = False
    for i in range(10):
        s = center.indexer(i)
        if s is not None and s.tracking_code == search_code:
            print(f"Shipment found: {s.tracking_code} - {s.description}")
            found = True
            break

    if not found:
        print("Shipment not found.")

    # DeliveryAddress copy demo
    addr1 = DeliveryAddress("Cairo", "Tahrir Street", 15)
    addr2 = addr1.Copy()
    addr2.city = "Alexandria"
    addr2.building_number = 25

    print("\nOriginal Address:", addr1.GetFullAddress())
    print("Modified Copy:", addr2.GetFullAddress())


main()