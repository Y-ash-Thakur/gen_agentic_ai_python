class Chai:
    origin = "India"

print(Chai.origin)

Chai.is_hot = True
print(Chai.is_hot)

# creating objects from class chai
masala = Chai()
print(masala.origin)
print(masala.is_hot)

masala.is_hot = False
print("Class: ",Chai.is_hot)
print("Object: ",masala.is_hot)