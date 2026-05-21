import random
#Rock Paper Scissor
print("Type 0 for Rock, 1 for Paper, or 2 for Scissor")
userSel = input()
game = ['rock', 'paper', 'scissor']
gameSize = len(game)
computerSelection = random.randint(0, gameSize-1)
sel = game[computerSelection]
print(f"Computer choose {sel}")
if userSel == sel:
    print("It's a tie")
elif userSel == 'rock' and sel == 'paper':
    print("You Win")
elif userSel == 'rock' and sel == 'scissor':
    print("User You Win")
elif userSel == 'paper' and sel == 'scissor':
    print("You Win")
elif userSel == 'paper' and sel == 'rock':
    print("You Win")
elif userSel == 'scissor' and sel == 'rock':
    print("You Win")
elif userSel == 'scissor' and sel == 'paper':
    print("You Win")

#        A    B     C
line1 = [" ", " ", " "]
line2 = [" ", " ", " "]
line3 = [" ", " ", " "]
map0 = [line1, line2, line3]
print("Hiding the treasure Mark X ")
position = input()
ll = ['a','b','c']
b = ll.index(position[0].lower())
input0 = position[1]
a = int(input0)-1
map0[a][b] = 'X'
print(f"{line1} \n {line2} \n {line3}")


# dice = random.randint(1,6)
zero1 = random.randint(0,1)
if zero1 == 0:
    print("Heads")
else:
    print("Tails")
num_float = random.random()
# print(dice)
list1 = ['owais','shireen','zoraiz']
list2 = ['taskin','amrin','ammi']
list3 = list1.extend(list2)
list2.append('os')
sz= len(list1)
ind = random.randint(0,sz-1)
bakra = list1[ind]
print(f"{bakra} going to pay for the bill")