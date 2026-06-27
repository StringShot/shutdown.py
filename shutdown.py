var1 = (input("Would you like to shutdown?(Y/N)"))
try:
    var1 = var1.upper
except TypeError or ValueError:
    print("Invalid answer, exiting shutdown")
    exit()
if var1 == 'Y':
    var2 = input("Have you closed your apps?(Y/N)")
    try:
        var2 = var2.upper
    except TypeError or ValueError:
        print("Invalid answer, exiting shutdown")
        exit()
    if var2 == 'Y':
        print("Shuting down")
    elif var2 == 'N':
        print("Stoping shutdown")
    else:
        print("Invalid answer, exiting shutdown")
        exit()
elif var1 == 'N':
    print("Stoping shutdown")
    exit()
else:
    print("Invalid answer, exiting shutdown")
    exit()
exit()