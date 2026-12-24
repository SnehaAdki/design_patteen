# from abc import ABC, abstractmethod

class AbstractExpression:
    @staticmethod
    def interpret():
        pass

## terminal Expression
class Number(AbstractExpression):
    def __init__(self, value):
        self.value = float(value)

    def interpret(self):
        return self.value

## Non termianl Expression
class AlgebraExpression(AbstractExpression):
    def __init__(self , left, right):
        self.left = left
        self.right = right


class Add(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() + self.right.interpret()

class Sub(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() - self.right.interpret()


class Multiply(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() * self.right.interpret()

class Division(AlgebraExpression):
    def interpret(self):
        return self.left.interpret() / self.right.interpret()

if __name__ == '__main__':
    target = "3 + 5 - 2 * 7 / 5 + 11"

    tokens = target.split(" ")
    print(tokens)
    expression = []

    for i in range(len(tokens)):
        if i == 0 :
            expression.append(Number(tokens[i]))
        elif tokens[i] == "+":
            expression.append(Add(expression.pop() ,Number(tokens[i+1])))
        elif tokens[i] == "-":
            expression.append(Sub(expression.pop() ,Number(tokens[i+1])))
        elif tokens[i] == "*":
            expression.append(Multiply(expression.pop() ,Number(tokens[i+1])))
        elif tokens[i] == "/":
            expression.append(Division(expression.pop() ,Number(tokens[i+1])))

    result = expression.pop().interpret()
    print(result)    
