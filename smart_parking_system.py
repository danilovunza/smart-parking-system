"""
Smart Parking System

Author: Danilo Vunza
Course: COSC 2436

Description:
Smart parking system demonstrating
OOP and parking allocation algorithms.
"""

from datetime import datetime


class Vehicle:

    def __init__(
        self,
        license_plate,
        owner_name,
        vehicle_type
    ):

        self.license_plate = license_plate
        self.owner_name = owner_name
        self.vehicle_type = vehicle_type


class ParkingSpot:

    def __init__(
        self,
        spot_number
    ):

        self.spot_number = spot_number

        self.is_occupied = False


class Ticket:

    def __init__(
        self,
        ticket_id,
        vehicle,
        spot
    ):

        self.ticket_id = ticket_id

        self.vehicle = vehicle

        self.spot = spot

        self.entry_time = datetime.now()


class Payment:

    def __init__(
        self,
        ticket,
        amount
    ):

        self.ticket = ticket

        self.amount = amount


class ParkingLot:

    def __init__(self):

        self.spots = []

        self.tickets = []

        self.payments = []

        self.create_parking_spots()

    def create_parking_spots(self):

        for number in range(1, 21):

            self.spots.append(
                ParkingSpot(number)
            )

    def find_available_spot(self):

        for spot in self.spots:

            if not spot.is_occupied:

                return spot

        return None

    def park_vehicle(
        self,
        vehicle
    ):

        spot = self.find_available_spot()

        if spot is None:

            print(
                "\nParking lot is full."
            )

            return

        spot.is_occupied = True

        ticket = Ticket(
            len(self.tickets) + 1,
            vehicle,
            spot
        )

        self.tickets.append(ticket)

        print(
            f"\nVehicle parked in Spot "
            f"{spot.spot_number}"
        )

        print(
            f"Ticket ID: "
            f"{ticket.ticket_id}"
        )

    def remove_vehicle(
        self,
        ticket_id
    ):

        for ticket in self.tickets:

            if (
                str(ticket.ticket_id)
                ==
                ticket_id
            ):

                ticket.spot.is_occupied = False

                amount = 10.00

                payment = Payment(
                    ticket,
                    amount
                )

                self.payments.append(
                    payment
                )

                self.tickets.remove(
                    ticket
                )

                print(
                    "\nVehicle removed."
                )

                print(
                    f"Payment Due: "
                    f"${amount:.2f}"
                )

                return

        print("\nTicket not found.")

    def display_available_spots(self):

        available = 0

        for spot in self.spots:

            if not spot.is_occupied:

                available += 1

        print(
            f"\nAvailable Spots: "
            f"{available}"
        )

    def display_vehicles(self):

        print("\nPARKED VEHICLES")

        print("-" * 70)

        if len(self.tickets) == 0:

            print(
                "No vehicles parked."
            )

            return

        for ticket in self.tickets:

            print(
                f"Ticket: {ticket.ticket_id}"
            )

            print(
                f"Vehicle: "
                f"{ticket.vehicle.license_plate}"
            )

            print(
                f"Spot: "
                f"{ticket.spot.spot_number}"
            )

            print("-" * 70)


def display_menu():

    print("\n" + "=" * 60)

    print("SMART PARKING SYSTEM")

    print("=" * 60)

    print("1. Park Vehicle")

    print("2. Remove Vehicle")

    print("3. View Available Spots")

    print("4. View Parked Vehicles")

    print("5. Exit")

    print("=" * 60)


def main():

    parking_lot = ParkingLot()

    while True:

        display_menu()

        choice = input(
            "Select an option: "
        )

        if choice == "1":

            license_plate = input(
                "License Plate: "
            )

            owner = input(
                "Owner Name: "
            )

            vehicle_type = input(
                "Vehicle Type: "
            )

            vehicle = Vehicle(
                license_plate,
                owner,
                vehicle_type
            )

            parking_lot.park_vehicle(
                vehicle
            )

        elif choice == "2":

            ticket_id = input(
                "Ticket ID: "
            )

            parking_lot.remove_vehicle(
                ticket_id
            )

        elif choice == "3":

            parking_lot.display_available_spots()

        elif choice == "4":

            parking_lot.display_vehicles()

        elif choice == "5":

            print(
                "\nThank you for using the system."
            )

            break

        else:

            print(
                "\nInvalid option."
            )


main()
