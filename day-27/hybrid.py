class whatsapp1:
    def messages(self):
        print("you can send a message")

class whatsapp2(whatsapp1):
    def audiocalls(self):
        print("you can send the call")

class whatsaap3(whatsapp2):
    def videocalls(self):
        print("you can video call")

class whatsaapt1:
    def groups(self):
        print("you can create groups")

class whatsaapt2:
    def communities(self):
        print("you can create a community ")

class whatsapp4(whatsapp1,whatsapp2,whatsaap3):
    def status(self):
        print("you can upload a status for 24 hrs")



print("----------------user-4--------------")
user4 = whatsapp4()
user4.messages()
user4.audiocalls()
user4.videocalls()

user4.status()
