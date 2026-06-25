class Movie:
    def __init__(self, movie_name, total_seats):
        self.movie_name = movie_name
        self.total_seats = total_seats
        self.booked_seats = 0
    def display_movie_details(self):
        print("\nMovie Name:", self.movie_name)
        print("Total Seats:", self.total_seats)
        print("Booked Seats:", self.booked_seats)
        print("Available Seats:", self.total_seats - self.booked_seats)
    def book_ticket(self, seats):
        if self.booked_seats + seats <= self.total_seats:
            self.booked_seats += seats
            print(seats, "ticket(s) booked successfully")
        else:
            print("Sorry! Seats not available")
    def cancel_ticket(self, seats):
        if seats <= self.booked_seats:
            self.booked_seats -= seats
            print(seats, "ticket(s) cancelled successfully")
        else:
            print("Invalid cancellation")
movie1 = Movie("Bahubali", 100)
while True:
    print("\n===== Movie Ticket Booking System =====")
    print("1. Display Movie Details")
    print("2. Book Tickets")
    print("3. Cancel Tickets")
    print("4. Exit")
    choice = int(input("Enter your choice: "))
    if choice == 1:
        movie1.display_movie_details()
    elif choice == 2:
        seats = int(input("Enter number of seats to book: "))
        movie1.book_ticket(seats)
    elif choice == 3:
        seats = int(input("Enter number of seats to cancel: "))
        movie1.cancel_ticket(seats)
    elif choice == 4:
        print("Thank You for using Movie Ticket Booking System")
        break
    else:
        print("Invalid Choice")