# object ori
class Fruits:
    __name = ""
    # def __init__(self,fruit_name):
    #     self.name = fruit_name
    #     print("Hello this is constructor...")
    #     self.printName()
    def printName(self):
        print("My Name is",self.__name)
    def setName(self,fruitName):
        self.__name = fruitName

obj = Fruits()
obj.setName("Apple")
obj.printName()
# print(obj.name)

# obj = Fruits("Banana")
# obj.printName()

