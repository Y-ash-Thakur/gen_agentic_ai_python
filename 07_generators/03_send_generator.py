def chai_customer():
    print("Welcome, What chai would you like to have?")
    order = yield
    while True:
        print(f"Preparing: {order}")
        order = yield

stall = chai_customer() # holding the reference of the chai_customer function
next(stall) # starting the generator

stall.send("Masala Chai") # sending the value to the generator
stall.send("Lemon Chai") # sending the value to the generator inside the while loop
