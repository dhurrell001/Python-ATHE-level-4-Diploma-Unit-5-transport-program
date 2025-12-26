import os


def ClearConsole():
    os.system("cls" if os.name == "nt" else "clear")


def DisplayStation():
    header = ["Centrala Zone", "Midtown Zone", "Downtown Zone"]
    central_zone_stations = ["Yaen", "Rede", "Bylyn", "Jaund",
                             "Centrala", "Frestin", "Soth", "Tallen", "Ninia", "Lomil"]
    midtown_zone_stations = ["Quthiel", "Wicyt", "Riladia", "Oloadus", "Riclya",
                             "Sylas", "Agralle", "Garion", "Docia", "Stonyam", "Obelyn", "Ralith"]
    downtown_zone_stations = ["Zord", "Perinad", "Keivia", "Erean", "Brunad", "Elyot",
                              "Adohad", "Marend", "Ryall", "Ederif", "Pryn", "Holmer", "Vertwall", "Ruril"]
    central_zone_stations.sort()
    midtown_zone_stations.sort()
    downtown_zone_stations.sort()

    print(header[0].ljust(15) + "|  " +
          (header[1].ljust(15))+"|  "+(header[2].ljust(20)))
    print("-" * 50)
    find_longest_station_list = max(len(central_zone_stations),
                                    len(midtown_zone_stations), len(downtown_zone_stations))
    for num in range(find_longest_station_list):
        central_list = central_zone_stations[num] if num < len(
            central_zone_stations) else ""
        midtown_list = midtown_zone_stations[num] if num < len(
            midtown_zone_stations) else ""
        downtown_stations = downtown_zone_stations[num] if num < len(
            downtown_zone_stations) else ""
        print(str(central_list).ljust(15)+"|  " +
              str(midtown_list).ljust(15)+"|  " + str(downtown_stations).ljust(15))
    print("-" * 50)


def GetStartZone():
    zones = [(1, "Centrala Zone"), (2, "Midtown Zone"), (3, "Downtown Zone")]
    print("Select your starting zone:")
    for zone in zones:
        print(f"{zone[0]}:  {zone[1]}")
    while True:
        selected_zone = input("Please select (1,2,3): ")
        if selected_zone in ['1', '2', '3']:
            return selected_zone
        else:
            print("Invalid choice. Please enter 1,2 or 3.")


def GetEndZone():
    zones = [(1, "Cental Zone"), (2, "Midtown Zone"), (3, "Downtown Zone")]
    print("Select your destination zone:")
    for zone in zones:
        print(f"{zone[0]}:  {zone[1]}")
    while True:
        selected_zone = input("Please select (1,2,3): ")
        if selected_zone in ['1', '2', '3']:
            return selected_zone
        else:
            print("Invalid choice. Please enter 1,2 or 3.")


def GetTickets(ticket_type):
    while True:
        try:
            tickets = int(
                input(f"Enter the number of {ticket_type} tickets: "))
            if tickets >= 0 and tickets <= 50:
                return tickets
            else:
                print("Please enter a number between 0 and 50.")
        except ValueError:
            print("Invalid input. Please enter a number.")


def GatherRequiredTickets():
    child_tickets = GetTickets("child")
    adult_tickets = GetTickets("adult")
    senior_tickets = GetTickets("senior")
    student_tickets = GetTickets("student")
    return (child_tickets, adult_tickets, senior_tickets, student_tickets)


ClearConsole()
DisplayStation()
# GetStartZone()
GatherRequiredTickets()
