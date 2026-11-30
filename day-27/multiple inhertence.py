#multiple iheritence 

class whatasapp1:
    def messages(self):
        print("you can send the messages")

class whatasaap2:
    def audiocalls(self):
        print("you can do audio call")

class whatasaap3(whatasaap2,whatasapp1):
    def videocalls(self):
        print("you can do the video class")

    

print("-----------------user-1-------------------")
user1=whatasapp1()
user1.messages()

print("------------------user-2-------------------")
user2=whatasaap2()

user2.audiocalls()

print("-------------------user-3-------------------")
user3=whatasaap3()
whatasapp1
user3.audiocalls()
user3.videocalls()


