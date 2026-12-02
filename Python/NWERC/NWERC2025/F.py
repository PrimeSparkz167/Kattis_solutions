def main():
    n = int(input())

    a = []
    b = []

    sum_a = 0
    sum_b = 0

    for i in range(0, n):
        a_i, b_i = map(int, input().split())
        a.append(a_i)
        b.append(b_i)
        sum_a += a_i
        sum_b += b_i

    for i in range(0, n):
        if(sum_b-b[i] <= sum_a-a[i]):
            print(i+1)
            return

    print("impossible")

main()