class Order:
    def __init__(self, order_id, customer_name, address):
        self.order_id = order_id
        self.customer_name = customer_name
        self.address = address
        self.status = "new"
        self.driver = None

    def assign_driver(self, driver):
        self.driver = driver
        self.status = "assigned"

    def update_status(self, status):
        self.status = status

class Driver:
    def __init__(self, driver_id, name):
        self.driver_id = driver_id
        self.name = name
        self.order = None

    def assign_order(self, order):
        self.order = order
        order.assign_driver(self)

class DeliverySystem:
    def __init__(self):
        self.orders = []
        self.drivers = []

    def add_order(self, order):
        self.orders.append(order)

    def add_driver(self, driver):
        self.drivers.append(driver)

    def assign_driver_to_order(self, driver, order):
        driver.assign_order(order)

    def update_order_status(self, order, status):
        order.update_status(status)

    def print_order_status(self, order):
        print(f"Order ID: {order.order_id}, Status: {order.status}, Driver: {order.driver.name if order.driver else 'None'}")

    def print_all_orders(self):
        for order in self.orders:
            self.print_order_status(order)

system = DeliverySystem()
order1 = Order(1, "John", "123 Main St")
order2 = Order(2, "Jane", "456 Elm St")
driver1 = Driver(1, "Bob")
driver2 = Driver(2, "Alice")

system.add_order(order1)
system.add_order(order2)
system.add_driver(driver1)
system.add_driver(driver2)

system.assign_driver_to_order(driver1, order1)
system.update_order_status(order1, "in_transit")
system.assign_driver_to_order(driver2, order2)
system.update_order_status(order2, "delivered")

system.print_all_orders()

class Status:
    def __init__(self, status_id, name):
        self.status_id = status_id
        self.name = name

    def __str__(self):
        return self.name

class StatusManager:
    def __init__(self):
        self.statuses = []

    def add_status(self, status):
        self.statuses.append(status)

    def get_status(self, status_id):
        for status in self.statuses:
            if status.status_id == status_id:
                return status
        return None

status_manager = StatusManager()
status_manager.add_status(Status(1, "new"))
status_manager.add_status(Status(2, "assigned"))
status_manager.add_status(Status(3, "in_transit"))
status_manager.add_status(Status(4, "delivered"))

order1.update_status(status_manager.get_status(3).name)
order2.update_status(status_manager.get_status(4).name)

system.print_all_orders()