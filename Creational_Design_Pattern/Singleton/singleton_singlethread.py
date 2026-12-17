
from threading import Thread
import time 

class Singleton(type):
    _instances = {}

    def __call__(self, *args, **kwds):
        if self not in self._instances : 
            instance = super().__call__(*args, **kwds)
            time.sleep(2)
            self._instances[self] = instance
        return self._instances[self]

class NetworkDriver(metaclass=Singleton):
    def log(self):
        print(f"{self}\n") 


def create_singleton():
    singleton = NetworkDriver()
    singleton.log()
    return  singleton


if __name__ == '__main__':
    # single thread...
    # as per the rule of Singleton the only one object should is created
    #sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Singleton/singleton_1.py
    #<__main__.NetworkDriver object at 0x100a2dbe0>
    #<__main__.NetworkDriver object at 0x100a2dbe0>
    # s1 = create_singleton()
    # s2 = create_singleton()


    #multithreading.. 
    # as per the rule of Singleton the only one object should be created but the 2 instances are created
    #sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Singleton/singleton_1.py
    # <__main__.NetworkDriver object at 0x109989bd0>
    # <__main__.NetworkDriver object at 0x1099a5d30>
    p1 = Thread(target=create_singleton)
    p2 = Thread(target=create_singleton)
    p1.start()
    p2.start()

