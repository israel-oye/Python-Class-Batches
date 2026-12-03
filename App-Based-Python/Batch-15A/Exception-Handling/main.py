def divide(x, y):
    try:
        result = x / y
    except ZeroDivisionError:
        print("Sorry. You can't divide by zero")
    else:
        return result


a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

# print(divide(a, b))

# Exception handling is the process of
# anticipating runtime errors and
# implementing what to do in the case that
# the error comes up

# try:
#   sth that could potentially cause an error
# except TheActualError:
#   do this when the error comes up
# else:
#   do this in case of no error
# finally:
#   do sth either error or not
IndexError

def get_item_by_position(collection: list, position: int):
    try:
        item =  collection[position - 1]
    except IndexError:
        print(f"Invalid position.{collection} has just \
               {len(collection)} items")
    else:
        return item


letters  = list('abcd')

print(get_item_by_position(letters, 3))

print(get_item_by_position(letters, 5))
