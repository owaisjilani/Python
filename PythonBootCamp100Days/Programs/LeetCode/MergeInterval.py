def merge_interval(interval):
    if not interval:
        return []
    interval.sort()
    print(interval)
    result = [interval[0]]
    # print(f"This is Result -1: {result[-1]}")
    # print(f"This is Result -1,1  {result[-1][1]}")
    for i in range(1,len(interval)):
        current1=interval[i][0]
        prev_last=result[-1][1]
        if current1<=prev_last:
            if result[-1][1]< interval[i][1]:
                result[-1][1] = interval[i][1]
        else:
            result.append(interval[i])
    return result




inp=[[1,3],[2,6],[8,10],[11,12]]
a=merge_interval(inp)

print(a)