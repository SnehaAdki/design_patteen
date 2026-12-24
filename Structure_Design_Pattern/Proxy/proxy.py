from abc import ABC, abstractmethod

class Image(ABC):
    @abstractmethod
    def display(self):
        pass

class RealImage(Image):
    def __init__(self, file_name : str):
        self.file_name = file_name
        print(f"Real Image {self.file_name}")

    def display(self):
        print(f"Real Image : Displaying {self.file_name}",end= "\n\n")

class ProxyImage(Image):
    def __init__(self, file_name : str):
        self.file_name = file_name
        self.real_image = None

    def display(self):
        print(f"Proxy Image : Displaying {self.file_name}")
        if not self.real_image:
            print("From Disk")
            self.real_image = RealImage(self.file_name)
        else:
            print("From Cache..... ")
        self.real_image.display()

if __name__ == '__main__':
    image = ProxyImage("test.jpg")

    #.. load image form disk
    image.display()

    #.. load image from cache
    image.display()