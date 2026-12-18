from abc import ABC , abstractmethod


class FoodType : 
    french = 1
    american = 2


## abstract factory
class Restaurant(ABC):
    @abstractmethod
    def make_food(self):
        pass

    @abstractmethod
    def make_drink(self):
        pass


class FrenchRestaurant(Restaurant):
    def make_food(self):
        print("Cordon Blue")

    def make_drink(self):
        print("Merlot")


class AmericanRestaurant(Restaurant):
    def make_food(self):
        print("Hamburger")

    def make_drink(self):
        print("Coca cola")


class RestaurantFactory:
    @staticmethod
    def suggest_restaurant(r_type : FoodType):
        if r_type == FoodType.french:
            return FrenchRestaurant()
        else :
            return AmericanRestaurant()


def dine_at(restaurant : Restaurant):
    print("For dinner we are having.... ")
    restaurant.make_food()
    restaurant.make_drink()


if __name__ == '__main__':
    sug1 = RestaurantFactory.suggest_restaurant(FoodType.french)
    sug2 = RestaurantFactory.suggest_restaurant(FoodType.american)
    dine_at(sug1)
    dine_at(sug2)


# output 
# sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Abstract_Factory/abstract_factory.py
# For dinner we are having.... 
# Cordon Blue
# Merlot
# For dinner we are having.... 
# Hamburger
# Coca cola