class myclass:
    __privatevr=27


    def __privmeth(self):
        print("i am inside of my class")

    def hello(self):
        print("private variable value", self.__privatevr)
foo=myclass()
foo.hello()
print(foo.__privatevr)
foo.__privmeth()