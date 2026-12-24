
from abc import ABC , abstractmethod

class DataStorage(ABC):
    @abstractmethod 
    def setup(self):
        pass

    def check_data(self, data):
        print(f"Data Storage  : Checking {data}")

    @abstractmethod 
    def write_data(self, data):
        pass

    @abstractmethod
    def commit(self):
        pass

    @abstractmethod
    def log(self):
        pass

    def template(self, data):
        self.setup()
        self.check_data(data)
        self.write_data(data)
        self.commit()
        self.log()

class DatabaseDataStorage(DataStorage):
    def setup(self):
        print("Database Connection Established")

    def write_data(self, data):
        print(f"Database : Writing Data {data}")

    def commit(self):
        print(f"Database : Data comitted Successfuly")

    def log(self):
        print(f"Database : Writing Completed Successfuly")

class FileSystemDataStorage(DataStorage):
    def setup(self):
        print("File System Ready")

    def write_data(self, data):
        print(f"File System : Writing Data {data}")

    def commit(self):
        print(f"File System : Data comitted Successfuly")

    def log(self):
        print(f"File System : Writing Completed Successfuly")

if __name__ == '__main__':
    print ("-----------------------------------")
    data_storage = DatabaseDataStorage()
    data_storage.template("Some Data to Store in Database ")

    print ("-----------------------------------")
    file_storage = FileSystemDataStorage()
    file_storage.template("Some Data to Store in Fiel System ")

# sneadki@WKMZT5C07F18 Design_Pattern % python3 Behavioural_Design_Pattern/Template_method/template_method.py
# -----------------------------------
# Database Connection Established
# Data Storage  : Checking Some Data to Store in Database
# Database : Writing Data Some Data to Store in Database 
# Database : Data comitted Successfuly
# Database : Writing Completed Successfuly
# -----------------------------------
# File System Ready
# Data Storage  : Checking Some Data to Store in Fiel System 
# File System : Writing Data Some Data to Store in Fiel System
# File System : Data comitted Successfuly
# File System : Writing Completed Successfuly