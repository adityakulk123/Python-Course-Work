class whatsappv1:
    def status(self):
        print('you can upload your images and videos as status for 24hrs')

class  whatsappv2(whatsappv1):
    def status(self):
        super().status()
        print('you can react/reply to the status')

class whatsappv3(whatsappv2):
    def status(self):
        super().status()
        print('you can add the songs in the status')

print("--------------------------user-1--------------------")
user1=whatsappv1()
user1.status()

print("-----------user-2------------------------------")
user2=whatsappv2()
user2.status()

print("-----------user-3------------------------------")
user3=whatsappv3()
user3.status()