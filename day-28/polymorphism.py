# polmorphism method overriding  : same method sameparameter different behaviour

class Hotstar:
    def __init__(self):
        print("welcome to the hotstar".center(50,'-'))

    def login(self):
        print("you can login to hotstar")

    def search(self):
        print("you can search")

    def history(self):
        print("you can see history")

    def setting(self):
        print("you do settings")

    def grid(self):
        print("dasnboard grid")

    def ads(self):
        print("ads will be there")

    def quality(self):
        print("quality will be low")

    def videos(self):
        print("you have only limted access")


class Hotstarprimeuim:
    def __init__(self):
        print("welcome to the hotstarpremium".center(50,'-'))

    def login(self):
        print("you can login to hotstar")

    def search(self):
        print("you can search")

    def history(self):
        print("you can see history")

    def setting(self):
        print("you do settings")

    def grid(self):
        print("dasnboard grid")

    def ads(self):
        print("ads will not there")

    def quality(self):
        print("quality will be high")

    def videos(self):
        print("you have full access")



user1=Hotstar()
user1.login()
user1.search()
user1.history()
user1.setting()
user1.grid()
user1.ads()
user1.quality()
user1.videos()



user2=Hotstarprimeuim()
user2.login()
user2.search()
user2.history()
user2.setting()
user2.grid()
user2.ads()
user2.quality()
user2.videos()