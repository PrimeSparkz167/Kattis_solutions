#from functools import cache
import sys
input=lambda:sys.stdin.readline().rstrip()
def main():
    n,k= map(int,input().split())
    #@cache
    def getChildNum(ind):
        if(child_num[ind]!=-1):
            return child_num[ind]
        sum=1
        for c_i in children[ind]:
            sum+=getChildNum(c_i)
        child_num[ind]=sum
        return sum
    parents=list(map(int,input().split()))
    children=[[] for _ in range(n)]
    
    for i in range(n-1):
        children[parents[i]-1].append(i+1)
    child_num = [-1]*n
    for i in range(n):
        getChildNum(i)
    order = [(child_num[i],i) for i in range(n)]
    order.sort(key=lambda x:x[0])
    #node cuts
    dp=[[1.0 for __ in range (k+1)] for _ in range(n)]
    for i in range(n):
        ind=order[i][1]
        if(len(children[ind])==0):
            continue
        max_c_i=children[ind][0]
        for i_c in children[ind]:
            if(child_num[i_c]<child_num[max_c_i]):
                max_c_i=i_c
        for j in range(k):
            max_v=0
            max_i=0
            for i_c in children[ind]:
                if(dp[i_c][j]>max_v):
                    max_v=dp[i_c][j]
                    max_i=i_c
            max_children=max(child_num[max_c_i],dp[max_i][j])
            max_dp=child_num[ind]-child_num[max_i]+max_v
            for cuts in range(j,k+1):
                dp[ind][cuts]=max(dp[ind][cuts],max_dp)
                max_dp+=max_children
    print(dp[0][k])
if __name__=="__main__":
    main()