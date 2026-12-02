import bisect
def main():
    n,k,q=map(int, input().split())

    times = []
    events = []
    output = []

    for line in range(q): 
        p, l, r = map(int, input().split())
        events.append((p,l,r))
        times.append((l,-1))
        times.append((r,1)) 

    times.sort(key=(lambda x:x[0]))

    empty_house = set()
    nbrPeople = n 
    keyvalues = []

    for event in times:
        if nbrPeople == 0: 
            empty_house.add(event[0])
        nbrPeople += event[1] 

    for event in events: 
        if event[2] in empty_house: 
            output.append("1")
            keyvalues.append((event[1], 1))
            keyvalues.append((event[2], -1))
        else: 
            output.append("0")

    keyvalues.sort(key=(lambda x:x[0]))
    keys_out = 0

    for event in keyvalues:
        keys_out += event[1]
        if(keys_out > k):
            print("impossible")
            return
        
    print("".join(output))
    



    def find():
        return 2
    return 1
if __name__=="__main__":
    main()