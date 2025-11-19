import datetime

class CreditCard:
    def __init__( self, expiryMonth, expiryYear, firstName, lastName, ccNumber):
        self.__expiryMonth = int(expiryMonth)
        self.__expiryYear = int(expiryYear)
        self.__firstName = str(firstName)
        self.__lastName = str(lastName)
        self.__ccNumber = str(ccNumber)

    def formatExpiryDate(self):
        print(f"{self.__expiryMonth}/{self.__expiryYear % 100:02d}")

    def formatFullName(self):
        print(f"{self.__firstName} {self.__lastName}")

    def formatCreditCardNumber(self):
        print(f"{self.__ccNumber[0:4]} {self.__ccNumber[4:8]} {self.__ccNumber[8:12]} {self.__ccNumber[12:16]}")

    def isValid(self):
        expiry_date = datetime(self.__expiryYear, self.__expiryMonth, 1)
        return expiry_date > datetime.today

    def __str__(self):
        return f"Number: {self.formatCreditCardNumber()} \n Expiry Date: {self.formatExpiryDate()} \n Account Holder: {self.formatFullName()}"

c1 = CreditCard(10, 2014, "Bob", "Jones", "1234567890123456")
print(c1)