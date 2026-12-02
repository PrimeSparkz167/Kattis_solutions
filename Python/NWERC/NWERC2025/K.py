h, w, k, i, t = map(int, input().split())

output = []

for y in range(0, h):
    for x in range(0, w):
        if(i > 1):
            output.append("I")
            i -= 1
        elif(k > 1):
            output.append("K")
            k -= 1
        elif(t > 1):
            output.append("T")
            t -= 1
        else:
            output.append("KIT")
            break
    output.append("\n")

print("".join(output))