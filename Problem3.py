def odd(a:int) -> list[int]:
    if a <= 0:
        return []
    n = a if a % 2 != 0 else a - 1
    return [2*i - 1 for i in range(1, n+1)]
for x in [1,2,3,4,5,6]:
    print(x, odd(x))
