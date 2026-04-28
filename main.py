
# Class for user
class User:
    # constructor
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

    # Displays available scooters
    def view_availability(self, system):
        system.show_available_scooters()

    # Displays all stations
    def view_stations(self, system):
        system.show_stations()


# Class for guest
class Guest(User):

    # Allows the guest to register
    def register(self):
        return RegisteredMember(self.user_id, self.name)


# Class for registered member
class RegisteredMember(User):

    # Constructor
    def __init__(self, u_id, name):
        super().__init__(u_id, name)
        self.rental_history_list = []

    # Displays the rental history
    def view_rental_history(self):
        print("\nRental History:")
        for r in self.rental_history_list:
            print(r)


# Class for scooter
class Scooter:
    # Constructor
    def __init__(self, sc_id, type, battery_level, station=None):
        self.scooter_id = sc_id
        self.type = type
        self.battery_level = battery_level
        self.status = "available"
        self.station = station

    # Reserves this scooter
    def reserve(self):
        if self.status == "available":
            self.status = "reserved"
            return True
        else:
            return False

    # Marks the scooter as in use
    def mark_as_in_use(self):
        if self.status == "available" or self.status == "reserved":
            self.status = "in_use"
            self.station = None
            return True
        else:
            return False

    # Returns the scooter to the station
    def return_scooter(self, station):
        self.status = "available"
        self.station = station

    # Marks scooter as under maintenance
    def mark_as_maintenance(self):
        self.status = "maintenance"

    # Marks scooter as available
    def mark_as_available(self):
        self.status = "available"

    # Returns the scooter details
    def __str__(self):
        if self.station is not None:
            return f"Scooter ID: {self.scooter_id}, Type: {self.type}, Battery: {self.battery_level}, Status: {self.status}, Station: {self.station.name}"
        else:
            return f"Scooter ID: {self.scooter_id}, Type: {self.type}, Battery: {self.battery_level}, Status: {self.status}, Station: In Use"


# Class for station
class Station:
    # constructor
    def __init__(self, st_id, name, location, capacity):
        self.station_id = st_id
        self.name = name
        self.location = location
        self.capacity = capacity
        self.scooter_list = []

    # Adds a scooter to the station
    def add_scooter(self, sc):
        if len(self.scooter_list) < self.capacity:
            self.scooter_list.append(sc)
            sc.station = self
            return True
        else:
            return False

    # Removes a scooter from the station
    def remove_scooter(self, sc):
        if sc in self.scooter_list:
            self.scooter_list.remove(sc)
            return True
        else:
            return False

    # Returns a list of available scooters
    def get_available_scooters(self):
        available_scooter_list = []
        for sc in self.scooter_list:
            if sc.status == "available":
                available_scooter_list.append(sc)
        return available_scooter_list

    # Returns the station details
    def __str__(self):
        return f"Station ID: {self.station_id}, Name: {self.name}, Location: {self.location}, Capacity: {self.capacity}"


# Returns the rental details
class Rental:
    # Constructor
    def __init__(self, rental_id, u, sc, start_date):
        self.rental_id = rental_id
        self.user = u
        self.scooter = sc
        self.start_date = start_date
        self.end_date = None
        self.total_cost = 0

    # Ends the rental and calculates the total cost
    def end_rental(self, end_date, duration_days):
        self.end_date = end_date
        self.total_cost = self.calculate_cost(duration_days)

    # Calculates the total cost for the rental
    def calculate_cost(self, duration_days):
        if self.scooter.type == "standard":
            rate = 10
        else:
            rate = 20
        return duration_days * rate

    # Returns the rental info
    def __str__(self):
        return (
            f"Rental ID: {self.rental_id}, User: {self.user.name}, Scooter: {self.scooter.scooter_id}, "
            f"Start Date: {self.start_date}, End Date: {self.end_date}, Total Cost: {self.total_cost}"
        )


# Class for reservation
class Reservation:
    # Constructor
    def __init__(self, res_id, u, sc, res_date):
        self.reservation_id = res_id
        self.user = u
        self.scooter = sc
        self.reservation_date = res_date
        self.status = "confirmed"

    # Cancels the reservation
    def cancel(self):
        self.status = "cancelled"
        self.scooter.mark_as_available()

    # Returns the reservation details
    def __str__(self):
        return (
            f"Reservation ID: {self.reservation_id}, User: {self.user.name}, "
            f"Scooter: {self.scooter.scooter_id}, Reservation Date: {self.reservation_date}, Status: {self.status}"
        )


# Class for maintenance record
class MaintenanceRecord:
    # Constructor
    def __init__(self, rec_id, sc, desc):
        self.record_id = rec_id
        self.scooter = sc
        self.description = desc
        self.status = "open"

    # Closes this maintenance record
    def close_record(self):
        self.status = "closed"
        self.scooter.mark_as_available()

    def __str__(self):
        return (
            f"Record ID: {self.record_id}, Scooter: {self.scooter.scooter_id}, "
            f"Description: {self.description}, Status: {self.status}"
        )


# Class for rental system
class RentalSystem:
    # Constructor
    def __init__(self):
        self.users = []
        self.scooters = []
        self.stations = []
        self.rentals = []
        self.reservations = []
        self.maintenance_records = []

    # Adds a new user to the system
    def add_user(self, u):
        self.users.append(u)

    # adds a new station to the system
    def add_station(self, st):
        self.stations.append(st)

    # adds a new scooter to the system
    def add_scooter(self, sc, st):
        if st.add_scooter(sc):
            self.scooters.append(sc)
            print(f"Success! Scooter added")
        else:
            print("Error, no space in station")

    # Shows all the available scooters
    def show_available_scooters(self):
        print("\nAvailable Scooters:")
        found = False
        for sc in self.scooters:
            if sc.status == "available":
                print(sc)
                found = True
        if not found:
            print("Error, no available scooters")

    # Shows all the available stations
    def show_stations(self):
        print("\nStations:")
        for st in self.stations:
            print(st)

    # Reserves a scooter
    def reserve_scooter(self, u, sc, reservation_date):
        if sc.reserve():
            res = Reservation(len(self.reservations) + 1, u, sc, reservation_date)
            self.reservations.append(res)
            print(f"Success! Scooter {sc.scooter_id} reserved")
            return res
        else:
            print("Error, scooter cannot be reserved")
            return None

    # Rents a scooter
    def rent_scooter(self, user, sc, start_date):
        if sc.status == "available" or sc.status == "reserved":
            if sc.station:
                sc.station.remove_scooter(sc)

            sc.mark_as_in_use()
            rental = Rental(len(self.rentals) + 1, user, sc, start_date)
            self.rentals.append(rental)
            user.rental_history_list.append(rental)
            print(f"Success! Scooter {sc.scooter_id} rented")
            return rental
        else:
            print("Error, cannot rent scooter")
            return None

    # Returns a scooter
    def return_scooter(self, rental, st, end_date, duration):
        if len(st.scooter_list) < st.capacity:
            rental.end_rental(end_date, duration)
            rental.scooter.return_scooter(st)
            st.add_scooter(rental.scooter)
            print(f"Success! Scooter returned. Total cost is {rental.total_cost}")
        else:
            print("Error, station full and cannot return here")

    # Reports a fault in the scooter
    def report_fault(self, sc, desc):
        sc.mark_as_maintenance()
        rec = MaintenanceRecord(len(self.maintenance_records) + 1, sc, desc)
        self.maintenance_records.append(rec)
        print(f"Success! Scooter marked for maintenance")
        return rec


if __name__ == "__main__":
    system = RentalSystem()

    st1 = Station(1, "Station 1", "Location 1", 5)
    st2 = Station(2, "Station 2", "Location 2", 5)

    system.add_station(st1)
    system.add_station(st2)

    sc1 = Scooter(101, "standard", 80)
    sc2 = Scooter(102, "premium", 90)

    system.add_scooter(sc1, st1)
    system.add_scooter(sc2, st1)

    mem = RegisteredMember(1, "ABC")
    system.add_user(mem)

    mem.view_stations(system)
    mem.view_availability(system)

    res = system.reserve_scooter(mem, sc1, "23/04/2026")

    rental = system.rent_scooter(mem, sc1, "23/04/2026")

    if rental:
        system.return_scooter(rental, st2, "24/04/2026", 1)

    system.report_fault(sc2, "Battery issue")
    mem.view_rental_history()