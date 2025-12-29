num = -10
arr = [[1, 2, 3], [4, -5, 6], [7, 8, -9]]

# num = 0
# print("Please input number:")
# num = int(input())

M = len(arr)
N = len(arr[0])

for i in range(M):
    for j in range(N):
        print(arr[i][j] + num, end='')
        print(" ", end='')
    print()



