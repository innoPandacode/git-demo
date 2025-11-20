class Phone:
	def __init__(self,os,number,is_waterproof):
		self.os = os
		self.number = number
		self.is_waterproof = is_waterproof
	def __str__(self):
		return f"Os = {self.os},Num = {self.number},Is_waterproof = {self.is_waterproof}"
	def is_ios(self):
		if self.os == "ios":
			return True
		else:
			return False
	def add (self,num1,num2):
		return(num1+num2)
	
class Fruit:
	def __init__(self,name,price):
		self.name = name
		self.price = price
		pandaphone = Phone("ios",123,True)
		self.num3 = pandaphone.add(1,2)
		self.num4 = pandaphone.add(1,5)
	def __str__(self):
		return f"Os = {self.os},Num = {self.number},Is_waterproof = {self.is_waterproof}"
	

	def subtraction (self):
		return(self.num3-self.num4)

if __name__ == '__main__':
	result = Fruit("Apple",50)
	print(result.subtraction())