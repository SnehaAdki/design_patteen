from __future__ import annotations


class ChatUser: 
    mediator = None

    def __init__(self , name: str):
        self.name = name


    def set_mediator(self, med : Mediator):
        self.mediator = med

    def send(self, msg: str):
        print(f"{self.name}: Sending message {msg}")
        self.mediator.send_message(msg, self)

    def receive(self, msg: str):
        print(f"{self.name}: Receiving Message {msg}")


class Mediator:
    users = []

    def add_user(self, user: ChatUser):
        self.users.append(user)
        user.set_mediator(self)

    def send_message(self, msg:str, user :ChatUser):
        for u in self.users:
            if u != user : 
                u.receive(msg)

if __name__ == '__main__':
    mediator = Mediator()

    sneha = ChatUser('Sneha')
    vj = ChatUser('Vijay')
    sheetal = ChatUser('Sheetal')

    mediator.add_user(sneha)
    mediator.add_user(vj)
    mediator.add_user(sheetal)

    sneha.send("Hello Everyone!...")
    vj.send("Should we go for party???....")
    sheetal.send("Yaa.....")
    sneha.send("Okeys....")


# sneadki@WKMZT5C07F18 Design_Pattern % python3 Behavioural_Design_Pattern/Mediator/mediator.py
# Sneha: Sending message Hello Everyone!...
# Vijay: Receiving Message Hello Everyone!...
# Sheetal: Receiving Message Hello Everyone!...
# Vijay: Sending message Should we go for party???....
# Sneha: Receiving Message Should we go for party???....
# Sheetal: Receiving Message Should we go for party???....
# Sheetal: Sending message Yaa.....
# Sneha: Receiving Message Yaa.....
# Vijay: Receiving Message Yaa.....
# Sneha: Sending message Okeys....
# Vijay: Receiving Message Okeys....
# Sheetal: Receiving Message Okeys....