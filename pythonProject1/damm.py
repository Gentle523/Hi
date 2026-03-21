class helloworld:
    hello="hello"

    def printer(self):
        print(self.hello)
class hi(helloworld):
    def hi_print(self):
        print(self.hello)
hw=helloworld()
hi=hi()
hw.printer()
hi.hi_print()