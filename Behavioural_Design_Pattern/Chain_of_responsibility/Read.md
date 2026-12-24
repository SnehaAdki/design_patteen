## Chain of Responsibility
![Chain of Responsibility](cor.png)
- consider the above diagram where we have the handler which passes or handles the request.

- Define the chain of handler to proecess the request 
- Each handler contains a reference tot he next handler
- Each handler decides whetehr or not to processs the request And / PR pass it on
- Request can be of different types


## As per the exmaple below is the class diagram
![Class Diagram of the Example Implemented with cor](chain_of_responsibility.svg)