class Book:

    def __init__(self, bid, name, price, author):
        self.bid = bid
        self.name = name
        self.price = price
        self.author = author

    def getId(self):
        return self.bid

    def setId(self, newId):
        self.bid = newId

    def getName(self):
        return self.name

    def setName(self, newname):
        self.name = newname

    def getPrice(self):
        return self.price

    def setPrice(self, newprice):
        self.price = newprice

    def getAuthor(self):
        return self.author

    def setAuthor(self, newauthor):
        self.author = newauthor

    def __str__(self):
        return f"Id={self.bid} Name={self.name} Price={self.price} Author={self.author}"

    def display(self):
        print("Book ID:", self.bid)
        print("Book Name:", self.name)
        print("Book Price:", self.price)
        print("Book Author:", self.author)