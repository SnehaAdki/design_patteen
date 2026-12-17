
from threading import Thread , Lock
import time 

class Singleton(type):
    _instances = {}
    __lock = Lock()

    def __call__(self, *args, **kwds):
        print(self.__lock.locked())
        with self.__lock :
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
    #multithreading.. 
    # as per the rule of Singleton the only one object should be created but the 2 instances are created
    # to implement this we need to apply the lock so that other thread will nto execute this 
    #sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Singleton/singleton_mutithreaded.py 
    # False
    # True
    #<__main__.NetworkDriver object at 0x109f75d30>
    #<__main__.NetworkDriver object at 0x109f75d30>
    p1 = Thread(target=create_singleton)
    p2 = Thread(target=create_singleton)
    p1.start()
    p2.start()

