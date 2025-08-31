x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is x)   #returns True because z is the same object as x
print(x is y)   #returns Fa;se because x is not the same object as y, even if they have the same content
print(x == y)   #to demonstrate the difference betwenn "is" and "==" : this comparison returns True because x is equal to y


print(x is not z)   #returns False because z is the same object as x
print (x is not y)  #
print(x != y)