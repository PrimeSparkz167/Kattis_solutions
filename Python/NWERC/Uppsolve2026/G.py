import sys
input = lambda:sys.stdin.readline().rstrip()
def main():
    h,w=map(int,input().split())
    grid=[list(input()) for _ in range(h)]
    masks=[[(0+i,0),(0+i,1),((2+i)%4,2),((2+i)%4,3)] for i in range(4)]
    def count_water(mask):
        sum=0
        for r in range(-(-h//4)):
            ri=r<<2
            for c in range(-(-w//4)):
                ci=c<<2
                for m in mask:
                    if(ri+m[0]<h and ci+m[1]<w):
                        sum+=1 if grid[ri+m[0]][ci+m[1]]=="." else 0
        return sum
    def apply_mask(mask):
        out=[["#" for __ in range(w)] for _ in range(h)]
        for r in range(-(-h//4)):
                    ri=r<<2
                    for c in range(-(-w//4)):
                        ci=c<<2
                        for m in mask:
                            if(ri+m[0]<h and ci+m[1]<w and grid[ri+m[0]][ci+m[1]]=="." ):
                                out[ri+m[0]][ci+m[1]]="."
        return out
    ans:list=[]
    tot_W=0
    for r in range(h):
        for c in range(w):
            tot_W+=1 if grid[r][c]=="." else 0
    for mask in masks:
        s=count_water(mask)
        if(s>=tot_W/4):
            ans=apply_mask(mask)
            break
    for i in range(h):
        print("".join(ans[i]))
    
if __name__=="__main__":
    main()