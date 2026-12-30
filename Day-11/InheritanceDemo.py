class Parent:
    def helloP(self):
        print("hello parent")
class Child(Parent):
    def helloC(self):
        print("hello child")
child=Child()
child.helloP()
child.helloC()                