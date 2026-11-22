from datetime import datetime
from decimal import Decimal


class Driver:
    total_drivers = 0
    company_credit = Decimal('0')

    def __init__(self, username, position):
        if not isinstance(username, str):
            raise TypeError('Invalid username type')
        if not username or not username.isalnum():
            raise ValueError('Invalid username')
        if not isinstance(position, tuple):
            raise TypeError('Invalid position type')
        if len(position) != 2:
            raise ValueError('Invalid position')
        if not all(type(x) is int for x in position):
            raise TypeError('Invalid coordinates')

        self.username = username
        self.position = position
        self.credit = Decimal('0')
        self.status = 'FREE'
        self.cost = None
        self.destination = None
        Driver.total_drivers += 1

    def assign_order(self, cost, destination):
        if self.status == 'BUSY':
            raise RuntimeError('Driver is busy')
        if not isinstance(cost, Decimal):
            raise TypeError('Invalid cost type')
        if cost <= Decimal('0'):
            raise ValueError('Cost must be positive')
        if not isinstance(destination, tuple):
            raise TypeError('Invalid destination type')
        if len(destination) != 2:
            raise ValueError('Invalid destination')
        if not all(type(x) is int for x in destination):
            raise TypeError('Invalid coordinates')

        self.cost = cost
        self.destination = destination
        self.status = 'BUSY'
        return True

    def deliver(self):
        if self.status != 'BUSY':
            raise RuntimeError('No active order')

        self.position = (self.destination[1], self.destination[0])
        self.status = 'FREE'
        self.credit += self.cost * Decimal('0.8')
        Driver.company_credit += self.cost * Decimal('0.1')
        delivery_time = datetime.now()

        return (self.username, self.position,
                self.credit, delivery_time)
