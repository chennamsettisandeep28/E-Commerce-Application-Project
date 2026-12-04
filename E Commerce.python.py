name=input("enter your name")
username=input("enter youe username")
phone_number=int(input("enter your phone number"))
email=input("enter your email")
password=input("create your password")
confirm_password=input("confirm your password")
print("account created successfully")

# For signup or create a account 

uname=input("enter your username")
pswrd=input("enter your password")

if username==uname and password==pswrd:
    print("login succesfull")
    
else:
    print("invalid username or password")
   
import random

while True:
    print("""
    1. Login using OTP
    2. Change Password using OTP
    3. Exit
    """)
    choice = input("Enter your choice: ")

    if choice == "1":
        otp = random.randint(1000, 9999)
        print("Your OTP is:", otp)
        user_otp = int(input("Enter your OTP: "))
        if user_otp == otp:
            print("Login Successful")
        else:
            print("Wrong OTP")

    elif choice == "2":
        otp = random.randint(1000, 9999)
        print("Your OTP is:", otp)
        user_otp = int(input("Enter your OTP: "))
        if user_otp == otp:
            new_password = input("Enter new password: ")
            confirm_password=input("confirm your password")
            if new_password==confirm_password:
             print("Password Changed Successfully.")
        else:
            print("Wrong OTP")

    elif choice == "3":
        print("Thank you")
        break

    else:
        print("Invalid choice, try again")


while True:
    print("""
    1. all products
    2. search product
    3. filter product
    4. product details
    5. add to cart
    6. wishlist
    7. my cart
    8. checkout and order
    9. exit
    """)
    choice = input("enter your choice : ")

    if choice == "1":
        print("1. t-shirt - 499")
        print("2. shoes - 999")
        print("3. mobile - 12999")
        print("4. watch - 1999")
        print("5. headphones - 1499")

    if choice == "2":
        search = input("enter product name to search : ")
        if search == "t-shirt":
            print("t-shirt - 499")
        if search == "shoes":
            print("shoes - 999")
        if search == "mobile":
            print("mobile - 12999")
        if search == "watch":
            print("watch - 1999")
        if search == "headphones":
            print("headphones - 1499")
        else:
            print("product not found")

    if choice == "3":
        print("1. clothes")
        print("2. footwear")
        print("3. electronics")
        print("4. accessories")
        filter_choice = input("enter filter choice : ")
        if filter_choice == "1":
            print("t-shirt - 499 - clothes")
        if filter_choice == "2":
            print("shoes - 999 - footwear")
        if filter_choice == "3":
            print("mobile - 12999 - electronics")
            print("headphones - 1499 - electronics")
        if filter_choice == "4":
            print("watch - 1999 - accessories")

    if choice == "4":
        pid = input("enter product id for details : ")
        if pid == "1":
            print("product name : t-shirt")
            print("price : 499")
            print("category : clothes")
            print("size : M, L, XL")
            print("colour : black")
        if pid == "2":
            print("product name : shoes")
            print("price : 999")
            print("category : footwear")
            print("size : 8, 9, 10")
            print("colour : white")
        if pid == "3":
            print("product name : mobile")
            print("price : 12999")
            print("category : electronics")
            print("ram : 8gb")
            print("storage : 128gb")
        if pid == "4":
            print("product name : watch")
            print("price : 1999")
            print("category : accessories")
            print("colour : black")
        if pid == "5":
            print("product name : headphones")
            print("price : 1499")
            print("category : electronics")
            print("colour : black")
            print("battery : 20 hours")

    if choice == "5":
        pid = input("enter product id to add to cart : ")
        if pid == "1":
            cart = cart + " t-shirt - 499 "
            total = total + 499
            print("t-shirt added to cart")
        if pid == "2":
            cart = cart + " shoes - 999 "
            total = total + 999
            print("shoes added to cart")
        if pid == "3":
            cart = cart + " mobile - 12999 "
            total = total + 12999
            print("mobile added to cart")
        if pid == "4":
            cart = cart + " watch - 1999 "
            total = total + 1999
            print("watch added to cart")
        if pid == "5":
            cart = cart + " headphones - 1499 "
            total = total + 1499
            print("headphones added to cart")

    if choice == "6":
        pid = input("enter product id to add to wishlist : ")
        if pid == "1":
            wishlist = wishlist + " t-shirt "
            print("t-shirt added to wishlist")
        if pid == "2":
            wishlist = wishlist + " shoes "
            print("shoes added to wishlist")
        if pid == "3":
            wishlist = wishlist + " mobile "
            print("mobile added to wishlist")
        if pid == "4":
            wishlist = wishlist + " watch "
            print("watch added to wishlist")
        if pid == "5":
            wishlist = wishlist + " headphones "
            print("headphones added to wishlist")
        print("your wishlist : ", wishlist)

    if choice == "7":
        print("your cart : ", cart)
        print("total : ", total)

    if choice == "8":
        print("your cart : ", cart)
        print("total : ", total)
        address = input("enter your delivery address : ")
        payment = input("enter payment method cash / upi / card : ")
        print("order placed successfully")
        print("delivery address : ", address)
        print("payment method : ", payment)
        print("total amount to pay : ", total)
        print("thank you for shopping")
        cart = ""
        total = 0

    if choice == "9":
        print("thank you bye")
        break