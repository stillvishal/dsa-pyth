def ClimbingStairs(n):
    #we can use the fibonacci sequence to solve this problem
    if n<=1:
        return n
    if n == 2:
        return 2
    else:
        third = 0
        first = 1
        second = 2
        sum = first + second
        for i in range(3, n + 1):
            third = first +second
            first = second
            second = third
            #sum = third + sum
        return third      


print(ClimbingStairs(5))