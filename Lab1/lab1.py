a = 5
print(type(a))
a = 6
print(a)

s = 'python versiunea 3'
print(s[0:8:2])
print(s[::])
print(s[-1])
print(s[::-1])


user = 'Razvan'
passw = 'python'

print(user)
print(f"Parola ta {len(passw)*'*'} are {len(passw)} caractere")

l1 = [1, 3.14, 3, 2]
print(l1)
l1.sort()
print(l1)
l1.reverse()
print(l1)
print(l1[0:3])

print(list(reversed([1,2,5,3])))
print(l1.sort())
print(sorted(l1))

m1 = [[1,2], [3,4], [5,6]]
print(m1[1][0])

a = l1[0]
b = l1[1]

print(a,b)

a,b,*rest = l1

print(a,b,rest)

a,*rest,b = l1

print(a,rest,b)

my_tuple = ('mere', 'pere')

mere, pere = my_tuple

print(mere)

my_set = set()
li = [1,7,7,2]
s1 = set(li)
print(s1)
li = list(s1)
print(li)
set1 = set()
set2 = set()
set1.add(1)
set2.add(8)
set2 = {2,3,4}.copy()

print(set1, set2)

set3 = set1.union(set2)
print(set3)


dictionar = {'name' : 'Razvan', 'age' : 21, 4 : 5, (1,2,3) : 4}

print(dictionar.keys())
print(list(dictionar.items()))

nr = int(input())

if nr < 5:
  print("Reexaminare")
elif nr == 5 or nr == 6:
  print("Suficient")
elif nr == 7 or nr == 8:
  print("Bine")
elif nr == 9 or nr == 10:
  print("Excelent")