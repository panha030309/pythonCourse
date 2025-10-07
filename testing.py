#ask the user for a number
#print all the prime numbers between 2 and n using a for loop

n = int(input("Enter n: "))

for i in range(2, n + 1):         # check all numbers from 2 to n
    is_prime = True               # start by assuming i is prime

    for j in range(2, i):         # try dividing i by numbers from 2 to i-1
        if i % j == 0:            # if i divides evenly by j
            is_prime = False      # then it's not prime
            break                 # stop checking more

    if is_prime:
        print(i)                  # only print if still marked as prime
