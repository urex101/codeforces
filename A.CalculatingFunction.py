#486A

def function(x):
    if x % 2 == 0:
        return x // 2
    else:
        return -1 * (x // 2) - 1
number = int(input(""))
print(function(number))