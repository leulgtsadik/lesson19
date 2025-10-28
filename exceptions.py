class justnotcoolerror(Exception):
    pass

x =2
try:
    raise Exception("am exception")
    #print(x/0)
    # if not type(x) is str:
    #     raise TypeError("only string are allowed.")
except NameError:
    print('nameerror means someting is oribably undefined')
except ZeroDivisionError:
    print('pleas do not divide by zero.')
except Exception as error:
    print(error)
else:
    print('no errors')
finally:
    print("am going to print with or with out an error")