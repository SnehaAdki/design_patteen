from __future__ import annotations
from abc import ABC, abstractmethod



class HandlerChain(ABC):
    def __init__(self , input_header :HandlerChain):
        self.next_header = input_header

    @abstractmethod
    def add_header(self, input_header :str):
        pass

    def do_next(self, input_header: str):
        if self.next_header:
            return self.next_header.add_header(input_header)
        return input_header
        

class AuthenticationHeader(HandlerChain):
    def __init__(self, token:str, next_header : HandlerChain = None):
        super().__init__(next_header)
        self.token = token

    def add_header(self, input_header : str):
        h = f"{input_header}\n Authorization : {self.token}"
        return self.do_next(h)


class ContentTypeHeader(HandlerChain):
    def __init__(self, content_type:str, next_header : HandlerChain = None):
        super().__init__(next_header)
        self.content_type = content_type


    def add_header(self, input_header : str):
        h = f"{input_header}\n ContentType : {self.content_type}"
        return self.do_next(h)


class BodyPaloydHeader(HandlerChain):
    def __init__(self, body:str, next_header : HandlerChain = None):
        super().__init__(next_header)
        self.body = body


    def add_header(self, input_header : str):
        h = f"{input_header}\n{self.body}"
        return self.do_next(h)


if __name__ == '__main__':
    authenticationheader = AuthenticationHeader("123456")
    contenttypeheader = ContentTypeHeader("json")
    bodyheader = BodyPaloydHeader("Body:{\"user_name\" = \"Senha\"}")

    authenticationheader.next_header = contenttypeheader
    contenttypeheader.next_header = bodyheader

    message_with_authentication= authenticationheader.add_header("Header With Authentication")
    message_without_authentication = contenttypeheader.add_header("Header without Authentication")

    print(message_with_authentication)
    print(message_without_authentication)
