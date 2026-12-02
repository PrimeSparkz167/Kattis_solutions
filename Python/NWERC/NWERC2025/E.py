from functools import cache
@cache
def solve(x,y,z)->float:
    if(x==0):
        if(y==0):
            return 0
        else:
            return 3*y
    elif(y==z):
        return 1.5+solve(x-1,y,z+1)
    else:
        return 1.5+ (solve(x-1,y,z+1)+solve(x-1,y+1,z))/2
def main():
    n=int(input())
    r,g,b=0,0,0
    s=input()
    for c in s:
        match c:
            case "r":
                r+=1
            case "g":
                g+=1
            case "b":
                b+=1
    xyz=sorted([r,g,b])
    print(solve(xyz[0],xyz[1],xyz[2]))
if __name__=="__main__":
    main()