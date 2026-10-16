import time
import math


def current_milli_time():
    # perf_counter is more accurate than time.time for timing short things
    return round(time.perf_counter() * 1000)


# returns True if x is prime

def is_prime(x):
    # anything less than 2 isnt prime (the old one only checked for 1)
    if x < 2:
        return False
    if x == 2:
        return True
    # even numbers bigger than 2 cant be prime so no need to loop
    if x % 2 == 0:
        return False

    # if x has a divisor it has to have one at or below the square root
    # so theres no point checking past that. stepping by 2 skips the evens
    limit = math.isqrt(x)
    for i in range(3, limit + 1, 2):
        if (x % i) == 0:
            return False  # found a divisor, stop right here instead of finishing the loop
    return True


rs = 1000
re = 40000

start = current_milli_time()

# saving the lines in a list and printing them all at once at the end
# printing to the screen one line at a time is slow
results = []
for i in range(rs, re):
    if is_prime(i):
        results.append(str(i) + " is prime")
print("\n".join(results))

end = current_milli_time()

print((re - rs), "numbers searched in", end - start, "milliseconds")
print(len(results), "primes found")