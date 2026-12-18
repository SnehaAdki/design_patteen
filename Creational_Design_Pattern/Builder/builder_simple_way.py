
class NetworkService:
    def __init__(self , url:str = "", auth: str = "" , cache : int =0):
        self.components = {}
        if url :
            self.components['URL'] = url
        elif auth:
            self.components['Authorization'] = auth
        elif cache:
            self.components['Cache_control'] = cache

    def show(self):
        print(self.components)


if __name__ == '__main__':
    builder = NetworkService(url="google.com")
    builder.show()

    builder1 = NetworkService(url='youtube.com' , auth='Some Authentication...', cache=60000)
    builder1.show()

# sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Builder/builder_classical_way.py
# {'URL': 'google.com'}
# {'URL': 'youtube.com', 'Authorization': 'Some Authentication...', 'Cache_control': 60000}