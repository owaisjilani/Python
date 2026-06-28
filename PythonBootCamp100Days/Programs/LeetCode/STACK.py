def stack_check(symbol):
    keys={")":"(","}":"{","]":"["}
    stack=[]
    for s in symbol:
        if s in keys.values():
            stack.append(s)
        elif s in keys:
            if len(stack)==0 :
                return False
            if stack.pop()!=keys[s]:
                return False
    return len(stack) == 0

print(stack_check("({})([{}])"))