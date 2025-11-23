def book_ticket():
    print("\n--- Book a Ticket ---")

    passenger_name = input("Enter Passenger Name: ").strip()
    destination = input("Enter Destination: ").strip()

    # Get distance
    while True:
        distance_input = input("Enter Distance to destination (in km): ")
        distance = float(distance_input)
        if distance > 0:
            break
        else:
            print("Distance must be a positive number!")

    # Calculate fare
    fare = distance * 30

    # Format booking information
    booking_info = f"{passenger_name},{destination},{distance},{fare:.2f}\n"

    # Save to file
    with open("tickets.txt", "a") as file:
        file.write(booking_info)

    print(f"\nTicket booked successfully!")
    print(f"Passenger: {passenger_name}")
    print(f"Destination: {destination}")
    print(f"Distance: {distance} km")
    print(f"Fare: Rs. {fare:.2f}")


def view_all_tickets():

    print("\n--- All Booked Tickets ---")

    file_exists = True
    tickets = []

    file = open("tickets.txt", "a")
    file.close()

    with open("tickets.txt", "r") as file:
        tickets = file.readlines()

    if not tickets:
        print("No tickets booked yet!")
        return

    print(f"{'Name':<20} {'Destination':<20} {'Distance(km)':<15} {'Fare(Rs.)':<10}")
    print("-" * 70)

    # Display each ticket
    total_fare = 0
    ticket_count = 0
    for ticket in tickets:
        ticket = ticket.strip()
        if ticket:
            name, destination, distance, fare = ticket.split(",")
            print(f"{name:<20} {destination:<20} {distance:<15} {fare:<10}")
            total_fare = total_fare + float(fare)
            ticket_count = ticket_count + 1

    print(f"\nTotal tickets: {ticket_count}")
    print(f"Total fare amount: Rs. {total_fare:.2f}")


def display_menu():
    print("\n" + "=" * 50)
    print("        TICKET BOOKING SYSTEM")
    print("=" * 50)
    print("Option 1: Book Ticket")
    print("Option 2: View all Booked Tickets")
    print("Option 3: Exit")
    print("=" * 50)


def main():
    print("Welcome to the Ticket Booking System!")

    while True:
        display_menu()

        choice = input("Enter your choice (1/2/3): ").strip()

        if choice == "1":
            book_ticket()
        elif choice == "2":
            view_all_tickets()
        elif choice == "3":
            print("\nThank you for using the Ticket Booking System!")
            print("Goodbye!")
            break
        else:
            print("Invalid choice! Please enter 1, 2, or 3.")
main()