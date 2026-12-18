from abc import ABC , abstractmethod

class Device(ABC):
    volume = 0

    @abstractmethod
    def get_name(self) -> str:
        pass


class Radio(Device):
    def get_name(self) -> str:
        return f"Radio {self}"


class TV(Device):
    def get_name(self) -> str:
        return f"TV {self}"

class Remote(ABC):
    @abstractmethod 
    def volume_up(self):
        pass

    @abstractmethod 
    def volume_down(self):
        pass

class BasicRemote(Remote):
    def __init__(self , device : Device):
        self.device = device

    def volume_up(self):
        self.device.volume += 1
        print(f"Name : {self.device.get_name()} \n Volume Up : {self.device.volume}")

    def volume_down(self):
        self.device.volume -= 1
        print(f"Name : {self.device.get_name()} \n Volume Down: {self.device.volume}")

if __name__ == '__main__':
    radio = Radio()
    tv = TV()

    basicremove_radio = BasicRemote(radio)
    basicremove_tv = BasicRemote(tv)

    basicremove_radio.volume_up()
    basicremove_radio.volume_down()

    basicremove_tv.volume_up()
    basicremove_tv.volume_down()

        
# sneadki@WKMZT5C07F18 Design_Pattern % python3 Structure_Design_Pattern/Bridge/bridge.py   
# Name : Radio <__main__.Radio object at 0x1047f0980> 
#  Volume Up : 1
# Name : Radio <__main__.Radio object at 0x1047f0980> 
#  Volume Down: 0
# Name : TV <__main__.TV object at 0x1047f0ad0> 
#  Volume Up : 1
# Name : TV <__main__.TV object at 0x1047f0ad0> 
#  Volume Down: 0