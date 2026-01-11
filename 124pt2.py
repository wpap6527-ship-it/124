class computer:
    def __init__(self):
        self.__maxprice=800
    def sell(self):
        print("selling price : {}    ".format(self.__maxprice))
    def setmaxprice(self , price):
            self.__maxprice=price

c = computer()
c.sell()
c.__macprice =2000
c.sell()
c.setmaxprice(4000)
c.sell()