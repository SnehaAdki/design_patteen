from abc import ABC , abstractmethod

class EventListener(ABC):
    @abstractmethod 
    def update(self, event_type: str , file):
        pass


class EventManager:
    def __init__(self, operations):
        self.operations = operations
        self.listeners = {}
        for op in operations:
            self.listeners[op] = []


    def subscribe(self, event_type : str, listeners :EventListener):
        user = self.listeners[event_type]
        user.append(listeners)


    def unscribe(self, event_type :str, listeners :EventListener):
        user = self.listeners[event_type]
        user.remove(listeners)

    def notify(self, event_type , file):
        users = self.listeners[event_type]
        [u.update(event_type , file ) for u in users]


class Editor:
    events = EventManager(["open" , "save"])
    file = None

    def open_file(self,file):
        self.file  = file
        print(f"Opening File : {self.file}")
        self.events.notify("open" , file)

    def save_file(self):
        print(f"Save File :  {self.file}")
        self.events.notify("save" , self.file)

class EmailNotificationListenert(EventListener):
    def __init__(self , email):
        self.email = email

    def update(self, event_type, file):
        print(f"Email to {self.email}: Someone has performed {event_type} Operation on the file {file} ")

class LogOpenListenert(EventListener):
    def __init__(self , log_file):
        self.log_file = log_file

    def update(self, event_type, file):
        print(f"Save to log {self.log_file} : Someone has performed {event_type} Operation on the file {file} ")


if __name__ == '__main__':
    editor = Editor()
    email_listener = EmailNotificationListenert("test@gmail.com")
    log_listener = LogOpenListenert("path/to/log_file.txt")

    editor.events.subscribe("open" , log_listener)
    editor.events.subscribe("save" , log_listener)
    editor.events.subscribe("save" , email_listener)

    editor.open_file("test.txt")
    editor.save_file()


# sneadki@WKMZT5C07F18 Design_Pattern % python3 Behavioural_Design_Pattern/Observer/observer.py 
# Opening File : test.txt
# Save to log path/to/log_file.txt : Someone has performed open Operation on the file test.txt 
# Save File :  test.txt
# Save to log path/to/log_file.txt : Someone has performed save Operation on the file test.txt 
# Email to test@gmail.com: Someone has performed save Operation on the file test.txt 



    


    