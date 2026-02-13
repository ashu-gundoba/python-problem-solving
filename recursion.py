def count_ways(n):
    if n <= 1:
        return 1
    a, b = 1, 1  # base cases: ways to climb 0 or 1 stair
    for _ in range(2, n+1):
        a, b = b, a + b
    return b

# Main program
n = int(input("Enter number of stairs: "))
print(f"Number of ways to climb {n} stairs: {count_ways(n)}")
#def climbing_stairs(N)
if(N==0 or N==1):
    return 1
return climbing_stairs(N-1)+climbing_stairs(N-2)
N=int(input("enter the number of stairs"))
print(climing_stairs(N))