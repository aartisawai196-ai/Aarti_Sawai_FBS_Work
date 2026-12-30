# 2. Create class television that has members to hold the model number ,screen size
# and price. Take a member function to take input from user, If more than 4 digits
# are entered for model number, if screen size is smaller than 12 inches or greater
# than 70 inches or if the price is negative or greater than 5000 Rs, then throw an
# exception.
# Write a main() that instantiates an object and allows the user to enter and display
# data. If exception is caught, replace all data member values with zero

class Telivision:
    def __init__(self):
        self.mno=0
        self.screen_size=0
        self.Price=0

    def display(self):
         print(f"Model number {self.mno}")
         print(f"Model Screen Size {self.screen_size}")
         print(f"Model Price {self.Price}")
    
    def take_io(self):
        try:
            mno=int(input("Enter Model number" ))
    
            if len(str((mno)))>4:
                raise ValueError("You've entered invalid model number")

            screen_size=int(input("Enter Screen Size "))

            if screen_size<12 or screen_size>70:
                raise ValueError("you've entered invalid screen size")

            Price=int(input("Enter the price "))
            
            if Price<0 or Price>5000:
                raise ValueError("you've entered invalid price")

        except ValueError as v:
            print(v)
            mno=0
            screen_size=0
            Price=0
        except Exception as e:
            print(e)

        finally:
           t.display()

t=Telivision()
t.take_io()        
        




# class Telivision:
#     def __init__(self):
#         self.mno=0
#         self.screen_size=0
#         self.Price=0
#     @staticmethod
#     def take_io():
#         try:
#             mno=int(input("Enter Model number" ))
    
#             if len(str((mno)))>4:
#                 raise ValueError("You've entered invalid model number")

#             screen_size=int(input("Enter Screen Size "))

#             if screen_size<12 or screen_size>70:
#                 raise ValueError("you've entered invalid screen size")

#             Price=int(input("Enter the price "))
            
#             if Price<0 or Price>5000:
#                 raise ValueError("you've entered invalid price")

#         except ValueError as v:
#             print(v)
#             mno=0
#             screen_size=0
#             Price=0
#         except Exception as e:
#             print(e)

#         finally:
#             print(f"Model number {mno}")
#             print(f"Model Screen Size {screen_size}")
#             print(f"Model Price {Price}")

# Telivision.take_io()        
        