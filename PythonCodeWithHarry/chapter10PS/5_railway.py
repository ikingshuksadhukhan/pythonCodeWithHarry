##MY WAY TO SOLVE THIS PROBLEM
class train:
    def __init__(self,train_no,seats_available,fare):
        self.train_no=train_no
        self.seats_available=seats_available
        self.fare=fare

    def bookTicket(self):
        print("Ticket is booked in",self.train_no)
        self.seats_available-=1

    def getStatus(self):
        print(f"total seats available are {self.seats_available}")
        
    def getFare(self):
        print(f"The fare of {self.train_no} is {self.fare}")

rajdhani=train("1234567-RAJDHANI",800,599)
shatabdi=train("7654321-SHATABDI",500,399)
vandevarat=train("7811095-VANDEBHARAT",900,2000)

train.bookTicket(rajdhani)
train.bookTicket(shatabdi)
train.getStatus(rajdhani)
train.getFare(rajdhani)
train.getFare(vandevarat)