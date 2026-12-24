from abc import ABC, abstractmethod

class CoffeeMachine(ABC):
    @abstractmethod
    def make_small_coffee(self):
        pass

    @abstractmethod
    def make_large_coffee(self):
        pass

class BasicCoffeeMachine(CoffeeMachine):
    def make_small_coffee(self):
        print("Basic Coffee Machine: Making Small Coffee...")

    def make_large_coffee(self):
            print("Basic Coffee Machine: Making Large Coffee...")


class EnhancedCoffeeMachine(CoffeeMachine):
    def __init__(self , basic_machine : BasicCoffeeMachine):
        self.basic_machine = basic_machine

    def make_small_coffee(self):
        self.basic_machine.make_small_coffee()

    def make_large_coffee(self):
        print("Enhanced Coffee Machine: Making Large Coffee...")

    def make_milk_coffee(self):
        print("Enhanced Coffee Machine: Making Milk Coffee...")
        self.basic_machine.make_small_coffee()
        print("Enhanced Coffee Machine: Adding Milk.........")

if __name__ == '__main__':
    basic_machine = BasicCoffeeMachine()
    enhance_machine = EnhancedCoffeeMachine(basic_machine)

    enhance_machine.make_small_coffee()
    enhance_machine.make_large_coffee()
    enhance_machine.make_milk_coffee()

