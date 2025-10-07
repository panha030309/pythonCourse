# print numbers from 100 to 1 skip multiples of 5 and print
for i in range(100, 0, -1):
    if i % 5 == 0:
        KeyboardInterrupt
    elif i % 7 == 0:
        print("Boom!")
    else:
        print(i)
