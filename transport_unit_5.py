import os
from datetime import datetime

# Trainstation Ticketing System - For ATHE level 4 computing diploma Unit 5
# Author : David Hurrell


def clear_console():
    # Clear the console based on the operating system.
    os.system("cls" if os.name == "nt" else "clear")


def display_station():
    # Display sorted list of stations in each zone in table format.
    header = ["Centrala Zone", "Midtown Zone", "Downtown Zone"]
    central_zone_stations = [
        "Yaen",
        "Rede",
        "Bylyn",
        "Jaund",
        "Centrala",
        "Frestin",
        "Soth",
        "Tallen",
        "Ninia",
        "Lomil",
    ]
    midtown_zone_stations = [
        "Quthiel",
        "Wicyt",
        "Riladia",
        "Oloadus",
        "Riclya",
        "Sylas",
        "Agralle",
        "Garion",
        "Docia",
        "Stonyam",
        "Obelyn",
        "Ralith",
    ]
    downtown_zone_stations = [
        "Zord",
        "Perinad",
        "Keivia",
        "Erean",
        "Brunad",
        "Elyot",
        "Adohad",
        "Marend",
        "Ryall",
        "Ederif",
        "Pryn",
        "Holmer",
        "Vertwall",
        "Ruril",
    ]

    # Sort the station lists.
    central_zone_stations.sort()
    midtown_zone_stations.sort()
    downtown_zone_stations.sort()
    print("=" * 50)
    # Print the header.
    print(
        header[0].ljust(15)
        + "|  "
        + (header[1].ljust(15))
        + "|  "
        + (header[2].ljust(20))
    )
    print("-" * 50)
    # Calculate the length of the longest station list.
    find_longest_station_list = max(
        len(central_zone_stations),
        len(midtown_zone_stations),
        len(downtown_zone_stations),
    )

    # Loop through the longest list and print stations side by side.
    # If a list is shorter, print empty strings for missing stations.
    for num in range(find_longest_station_list):
        central_list = (
            central_zone_stations[num] if num < len(central_zone_stations) else ""
        )
        midtown_list = (
            midtown_zone_stations[num] if num < len(midtown_zone_stations) else ""
        )
        downtown_stations = (
            downtown_zone_stations[num] if num < len(downtown_zone_stations) else ""
        )
        print(
            central_list.ljust(15)
            + "|  "
            + midtown_list.ljust(15)
            + "|  "
            + downtown_stations.ljust(15)
        )
    print("-" * 50)

    print("=" * 50)


def get_start_zone():
    # Prompt user to select starting zone. Validate input. Return selected zone.
    zones = [(1, "Centrala Zone"), (2, "Midtown Zone"), (3, "Downtown Zone")]
    print("Select your starting zone:")

    for zone in zones:
        print(f"{zone[0]}:  {zone[1]}")
    while True:
        selected_zone = input("Please select (1,2,3): ")
        if selected_zone in ["1", "2", "3"]:
            return int(selected_zone)
        else:
            print("Invalid choice. Please enter 1,2 or 3.")


def get_end_zone():
    # Prompt user to select destination zone. Validate input. Return selected zone.
    zones = [(1, "Centrala Zone"), (2, "Midtown Zone"), (3, "Downtown Zone")]
    print("Select your destination zone:")
    for zone in zones:
        print(f"{zone[0]}:  {zone[1]}")
    while True:
        selected_zone = input("Please select (1,2,3): ").strip()
        if selected_zone in ["1", "2", "3"]:
            return int(selected_zone)
        else:
            print("Invalid choice. Please enter 1,2 or 3.")


def get_zones(prompt):
    zones = [(1, "Centrala Zone"), (2, "Midtown Zone"), (3, "Downtown Zone")]
    print("\n" + prompt)
    for zone in zones:
        print(f"{zone[0]}:  {zone[1]}")
    while True:
        selected_zone = input("Please select (1,2,3): ").strip()
        if selected_zone in ["1", "2", "3"]:
            return int(selected_zone)
        else:
            print("Invalid choice. Please enter 1,2 or 3.")


def get_tickets(ticket_type):
    # Prompt user for number of tickets of a given type. Validate input.
    # Assumption: max 50 tickets of each type. Return number of tickets.
    while True:
        try:
            tickets = input(f"Enter the number of {ticket_type} tickets: ").strip()
            if int(tickets) >= 0 and int(tickets) <= 50:
                return int(tickets)
            else:
                print("Please enter a number between 0 and 50.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def select_ticket_menu():
    # Allow user to select ticket types and quantities. Loop until they choose to continue.
    # Return the quantities of each ticket type.
    ticket_options = [
        (1, "Adult"),
        (2, "Child"),
        (3, "Senior"),
        (4, "Student"),
        (5, "Continue"),
    ]
    child_tickets = 0
    adult_tickets = 0
    senior_tickets = 0
    student_tickets = 0
    clear_console()
    display_ticket_prices()
    print("Select ticket type to purchase:")
    for option in ticket_options:
        print(f"{option[0]}:  {option[1]}")
    while True:
        selected_option = input("Please select (1,2,3,4 or 5): ").strip()
        if selected_option not in ["1", "2", "3", "4", "5"]:
            print("Invalid choice. Please enter 1,2,3,4 or 5.")
        else:
            if selected_option == "1":
                adult_tickets = get_tickets("adult")
            elif selected_option == "2":
                child_tickets = get_tickets("child")
            elif selected_option == "3":
                senior_tickets = get_tickets("senior")
            elif selected_option == "4":
                student_tickets = get_tickets("student")
            elif selected_option == "5":
                if (
                    child_tickets + adult_tickets + senior_tickets + student_tickets
                ) == 0:
                    print("You must select at least one ticket before continuing.")
                else:
                    break
            if selected_option in ["1", "2", "3", "4"]:
                print("Please select another ticket type or press 5 to continue.")

    return (child_tickets, adult_tickets, senior_tickets, student_tickets)


def calculate_ticket_price(
    start_zone, end_zone, child_tickets, adult_tickets, senior_tickets, student_tickets
):
    #  function to calculate ticket price per type based on zones and ticket quantities and
    # calculate total price. Return individual and total prices and zones travelled.
    adult_price = 2105  # per zone
    child_price = 1410  # per zone
    senior_price = 1025  # per zone
    student_price = 1750  # per zone
    zones_travelled = abs(end_zone - start_zone) + 1

    total_child_price = child_tickets * child_price * zones_travelled
    total_adult_price = adult_tickets * adult_price * zones_travelled
    total_senior_price = senior_tickets * senior_price * zones_travelled
    total_student_price = student_tickets * student_price * zones_travelled
    total_price = (
        total_child_price + total_adult_price + total_senior_price + total_student_price
    )

    return (
        total_child_price,
        total_adult_price,
        total_senior_price,
        total_student_price,
        total_price,
        zones_travelled,
    )


def display_ticket_prices():
    print("\n" + "=" * 30)
    print("TICKET PRICES PER ZONE IN CENT\n")
    print("Adult: 2105   Child: 1410")
    print("Senior: 1025  Student: 1750")
    print("=" * 30 + "\n")


def display_ticket_voucher(
    start_zone,
    end_zone,
    child_tickets,
    adult_tickets,
    senior_tickets,
    student_tickets,
    total_child_price,
    total_adult_price,
    total_senior_price,
    total_student_price,
    total_price,
    zones_travelled,
):
    # Function to display ticket voucher including total cost, amount of passengers and date of issue.
    zone_names = {1: "Centrala Zone", 2: "Midtown Zone", 3: "Downtown Zone"}
    current_time = datetime.now()
    date_issued = f'Date issued: {current_time.strftime("%d-%m-%Y")} Time: {current_time.strftime("%H:%M:%S")}'
    total_passengers = adult_tickets + child_tickets + senior_tickets + student_tickets
    clear_console()
    print("\n" + "=" * 40)
    print("TICKET VOUCHER")
    print("=" * 40)
    print(date_issued)
    print(f"From: {zone_names[start_zone]} To: {zone_names[end_zone]}")
    print(f"Zones Travelled: {zones_travelled}")
    print("-" * 40)
    print(f"Adult Tickets: {adult_tickets} - Total: {total_adult_price} Cents")
    print(f"Child Tickets: {child_tickets} - Total: {total_child_price} Cents")
    print(f"Senior Tickets: {senior_tickets} - Total: {total_senior_price} Cents")
    print(f"Student Tickets: {student_tickets} - Total: {total_student_price} Cents")
    print("-" * 40)
    print(f"Total Passengers: {total_passengers}")
    print("-" * 40)
    print(f"TOTAL PRICE: {total_price} Cents")
    print("=" * 40 + "\n")


def check_continue():
    # Prompt user to make another purchase or exit. Validate input.
    while True:
        choice = (
            input("Would you like to make another purchase? (y/n): ").strip().lower()
        )
        if choice in ["y", "n"]:
            return choice == "y"
        else:
            print("Invalid input. Please enter 'y' for yes or 'n' for no.")


def main():
    # Main program loop.
    while True:
        clear_console()
        display_station()
        # Get start and end zones
        start_zone = get_zones("Select your starting zone:")
        end_zone = get_zones("Select your destination zone:")

        # Get tickets required
        (child_tickets, adult_tickets, senior_tickets, student_tickets) = (
            select_ticket_menu()
        )

        # Calculate ticket prices
        (
            total_child_price,
            total_adult_price,
            total_senior_price,
            total_student_price,
            total_price,
            zones_travelled,
        ) = calculate_ticket_price(
            start_zone,
            end_zone,
            child_tickets,
            adult_tickets,
            senior_tickets,
            student_tickets,
        )

        # Display ticket voucher
        display_ticket_voucher(
            start_zone,
            end_zone,
            child_tickets,
            adult_tickets,
            senior_tickets,
            student_tickets,
            total_child_price,
            total_adult_price,
            total_senior_price,
            total_student_price,
            total_price,
            zones_travelled,
        )
        # Check if user wants to continue
        continue_choice = check_continue()
        if not continue_choice:
            print("Thank you for using the ticketing system. Goodbye!")
            break


# Run the main program
if __name__ == "__main__":
    main()
