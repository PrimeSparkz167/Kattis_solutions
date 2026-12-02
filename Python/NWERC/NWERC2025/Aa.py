from queue import PriorityQueue

def insert(plushies, i, j):
    mem0 = plushies[i]
    mem1 = plushies[i+1]
    mem2 = plushies[i+2]

    if(i < j):
        for k in range(0, ((j-1)-i)+1):
            index = i+k
            plushies[index] = plushies[index+3]

        plushies[j] = mem0
        plushies[j+1] = mem1
        plushies[j+2] = mem2
    else:
        for k in range(0, (i-(j-1))+1):
            index = i+2-k
            plushies[index] = plushies[index-3]
        
        plushies[j] = mem0
        plushies[j+1] = mem1
        plushies[j+2] = mem2

def main():
    n = int(input())
    plushies = list(map(int, input().split()))

    output = []

    for i in range(0, n-5):
        cuteness = n-i
        sorted_i = cuteness-1
        
        index = 0
        for j in range(0, sorted_i):
            if(plushies[j] == cuteness):
                index = j
                break

        print(index)
        print(sorted_i)
        
        if(index >= 2):
            output.append(f"{index-2+1} {sorted_i-2+1}")
            insert(plushies, index-2, sorted_i-2)
            print(plushies)
        else:
            output.append(f"{index+1} {sorted_i-3+1}")
            insert(plushies, index, sorted_i-3)
            print(plushies)
            output.append(f"{sorted_i-2+1} {sorted_i-3+1}")
            insert(plushies, sorted_i-2, sorted_i-3)
            print(plushies)

    last_five = plushies[0:5]

    pq = PriorityQueue()
    pq.put((0, last_five))

    visited = {tuple(last_five) : []}

    while(pq.not_empty):
        PQ = pq.get()
        five = PQ[1]
        
        new_five = [([five[3]] + five[0:3] + [five[4]], f"1 2"),
                    ([five[3], five[4]] + five[0:3], f"1 3"),
                    (five[1:4] + [five[0], five[4]], f"2 1"),
                    ([five[0], five[4]] + five[1:4], f"2 3"),
                    (five[2:5] + [five[0], five[1]], f"3 1"),
                    ([five[0]] + five[2:5] + [five[1]], f"3 2")]

        for new in new_five:
            if(tuple(new[0]) in visited):
                continue
            
            visited[tuple(new[0])] = visited[tuple(five)] + [new[1]]
            pq.put((PQ[0] + 1, new[0]))

            if(tuple(new[0]) == (1, 2, 3, 4, 5)):
                print(len(output) + len(visited[(1, 2, 3, 4, 5)]))
                
                print("\n".join(output + visited[(1, 2, 3, 4, 5)]) )

                return

main()