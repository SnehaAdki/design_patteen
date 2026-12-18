from abc import ABC , abstractmethod

class Country:
    pass


class USA(Country):
    pass


class Spain(Country):
    pass

class India(Country):
    pass


class CurrencyFactory(ABC):
    @abstractmethod
    def currency_factory(self, country) -> str:
        pass

class FiatCurrencyFactory(CurrencyFactory):
    def currency_factory(self, country):
        if country == USA : 
            return "USD"
        elif country == Spain:
            return "EUROS"
        else: 
            return "INR"

class VirtualCurrencyFactory(CurrencyFactory):
    def currency_factory(self, country):
        if country == USA : 
            return "Bitcoin"
        elif country == Spain:
            return "Etherum"
        else: 
            return "Ind-bit"


if __name__ == '__main__':
    f1 = FiatCurrencyFactory()
    f2 = VirtualCurrencyFactory()

    print(f1.currency_factory(USA))
    print(f1.currency_factory(Spain))
    print(f1.currency_factory(India))

    print(f2.currency_factory(USA))
    print(f2.currency_factory(Spain))
    print(f2.currency_factory(India))


# sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Factory/factory_method.py
# USD
# EUROS
# INR
# Bitcoin
# Etherum
# Ind-bit