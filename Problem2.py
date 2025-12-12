a = int(input("Enter the number").strip())
arr = []
for i in range(1,a+1):
    arr.append(2*i-1)
print(",".join(map(str, arr)))
