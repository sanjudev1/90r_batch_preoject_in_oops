from abc import ABC,abstractmethod
class Payment(ABC):
    @abstractmethod
    def pay():
        pass

class GooglePay(Payment):
    def pay(self,money):
        print(f"{money} paid successfully via Googlepay")
class PhonePay(Payment):
    def pay(self,money):
        print(f"{money} paid successfully via Phonepay")

class Customer:
    def __init__(self,name,mobile_num):
        self.name=name
        self.mobilenum=mobile_num

class Resturant:
    def __init__(self,name,menu):
        self.name=name
        self.menu=menu 
    def show_menu(self):
        print(self.menu)

class Cart:
    def __init__(self,resturant,customer):
        self.resturant=resturant
        self.customer=customer
        self.items=[]
    def add_items(self,newitem):
        self.items.append(newitem)
    def CalculateItemsCost(self):
        return sum([val for obj in self.items for val in obj.values()])

    def OrderSummary(self):
        print(self.items)
        print(f"Total bill: ₹ {self.CalculateItemsCost()}")


print("Hello Sir/Mam welcome to our ZingZing Mall")
name=input("please enter your name: ")
mobile_num=input("please enter your mobilenum: ")
customer=Customer(name,mobile_num)
print("1.creamstone 2.kfc 3.macdonals 4.dominos 5.starbucks")
selected_res=input("please choose restuarant to continue your order: ")
match(selected_res):
    case "1":
        resturant=Resturant("creamstone",{"1.sithaphal-ice-cream":399,"2.chocolate":160,"3.sapota":199,"4.mango":180})
        resturant.show_menu()
        cart=Cart(resturant,customer)
        
        while(True):
            item=input("please choose item(1 or 2 or 3 or 4 or done to complete): ")
            match(item):
                case "1":
                    cart.add_items({"sithaphal-ice-cream":399})
                case "2":
                    cart.add_items({"chocolate":160})
                case "3":
                    cart.add_items({"sapota":199})
                case "4":
                    cart.add_items({"4.mango":180})
                case __:
                    print("please select in the menu only")
            if(item=="done"):
                break
        cart.OrderSummary()    
        amount=cart.CalculateItemsCost()
        payment_option=input("1.googlepay 2.phonepay")
        match(payment_option):
            case "1":
                payment=GooglePay()
                payment.pay(amount)
            case "2":
                payment=PhonePay()
                payment.pay(amount)


    case "2":
        resturant=Resturant("kfc",{"chicken-pop-corn":349,"pepsi":70,"wings":199,"nuggets":180})
    case "3":
        resturant=Resturant("macdonals",{"chicken-lolli-pop":399,"hotdog":160,"frenchfries":199,"chicken":180})
    case "4":
        resturant=Resturant("dominos",{"largepizza":399,"mediumpizza":160,"burger":199,"softdrinks":180})
    case "5":
        resturant=Resturant("starbucks",{"black-coffe":399,"hot-chocolate":160,"expresso":199,"cold-coffe":180})
    case __:
        print("you option not available please choose any one in this list")




