#single in heritence
#parent to child class access

class whatasapp1:
    def messages(self):
        print("you can send the messages")

class whatasaap2(whatasapp1):
    def audiocalls(self):
        print("you can do audio call")

print("-----------------user-1-------------------")
user1=whatasapp1()
user1.messages()

print("------------------user-2-------------------")
user2=whatasaap2()
user2.messages()
user2.audiocalls()

