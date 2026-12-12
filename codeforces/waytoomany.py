def abbr(string):
    l = len(string)
    resultingstring = string[0] + str(l-2) + string[-1]
    print(resultingstring)

number = int(input())

for i in range(number):
    stringi = input()

    if len(stringi) > 10:
        abbr(stringi)
    else:
        print(stringi)

