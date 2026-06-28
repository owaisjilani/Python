def string_compression(s):
    count=1
    res=[]
    for i in range(1,len(s)):
        if(s[i]==s[i-1]):
            count+=1
        else:
            res.append(s[i-1] +str(count))
            count=1

    res.append(s[-1]+str(count))
    return "".join(res)


a="aaabbac"
result=string_compression(a)
print(result)