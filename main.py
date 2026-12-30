"""The last two seats | Complete the TODOs in order, then run this file."""


class Movie:
    def __init__(self, title, duration_minutes):
        self.title = title
        self.duration_minutes = duration_minutes

    def print_info(self):
        print(f'{self.title} ({self.duration_minutes} min)')

class Ticket:
    def __init__(self, customer_name, seat_number):
        self.customer_name = customer_name
        self.seat_number = seat_number

    def print_ticket(self):
        print(f'Seat {self.seat_number} - {self.customer_name}')



class Theater:
    def __init__(self, name, movie, capacity):
        self.name = name
        self.movie = movie
        self.capacity = capacity
        self.tickets = []


    def book_ticket(self, customer_name):
        if len(self.tickets) >= self.capacity:
            print(f'Sold out! No ticket for {customer_name}.')
            return

        seat_number = len(self.tickets) + 1

        ticket = Ticket(customer_name, seat_number)
        self.tickets.append(ticket)

        print(f'Booked {customer_name} in seat {seat_number}.')



    def print_tickets(self):
        print(self.name)
        self.movie.print_info()

        for ticket in self.tickets:
            ticket.print_ticket()




movie = Movie("Moon Chase", 95)
theater = Theater("Screen 1", movie, 2)

theater.book_ticket('Maya')
theater.book_ticket('Leo')
theater.book_ticket('Noor')

theater.print_tickets()
