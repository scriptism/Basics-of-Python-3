print(10 > 9)
print(10 == 9)
print(10 < 9)
a = 200
b = 33

if b > a:
  print("b is greater than a")
else:
  print("b is not greater than a")
#   using bool()
print(bool("Hello"))
print(bool(15))

x = "Hello"
y = 15
z = {}

print(f'boolean of x : {bool(x)} and the value of x is : {x}')
print(bool(y))
print(f'boolean of z : {bool(z)} and the value of z is : {z}')


# Almost any value is evaluated to True if it has some sort of content.
# Any string is True, except empty strings.
# Any number is True, except 0.
# Any list, tuple, set, and dictionary are True, except empty ones.

print(bool("abc"))
bool(123)
print(bool(["apple", "cherry", "banana"]))
# say yes or no using function
def myFunction() :
  return True

if myFunction():
  print("YES!")
else:
  print("NO!")

#   operators
x = 20
y = 2
print(x + y)
print(x ** y)
print(x / y)
print(x // y)
# // is floor division, rounds down to the nearest whole number
print(f'x % y {x % y}')
x %= 3 # is the same as x = x % 3
print(x)
x &= 3 # x = x & 3
print(x)
x = 7
print(x > 5 and  x < 10)
print(x < 5 and  x < 10)
print(not(x < 5 and x < 10))
