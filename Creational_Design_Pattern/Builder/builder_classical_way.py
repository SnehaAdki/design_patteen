class NetworkService:
    def __init__(self):
        self.components = {}

    def add(self, key:str, value: str):
        self.components[key] = value

    def show(self):
        print(self.components)

class NetworkServiceBuilder:
    def __init__(self):
        self._service = NetworkService()

    def add_target_url(self, url:str):
        self._service.add("URL" , url)

    def add_auth(self, auth:str):
        self._service.add("Authorization",auth)

    def add_caching(self, cache:int):
        self._service.add("Cache_control",cache)


    def build(self) -> NetworkService:
        service = self._service
        self._service = NetworkService()
        return service


if __name__ == '__main__':
    builder = NetworkServiceBuilder()

    builder.add_target_url("google.com")

    service1 = builder.build()
    service1.show()

    builder1 = NetworkServiceBuilder()
    
    builder1.add_target_url("youtube.com")
    builder1.add_auth("Some Authentication...")
    builder1.add_caching(60000)
    
    service2 = builder1.build()
    service2.show()
    
# sneadki@WKMZT5C07F18 Design_Pattern % python3 Creational_Design_Pattern/Builder/builder_classical_way.py
# {'URL': 'google.com'}
# {'URL': 'youtube.com', 'Authorization': 'Some Authentication...', 'Cache_control': 60000}
    
