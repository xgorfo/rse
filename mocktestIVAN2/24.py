from re import *
f = open('24.txt')
s = f.readline()
pattern = r'[789][0789]*(?:[-*][789][0789]*)*'
print(max(len(c) for c in findall(pattern, s)))
f.close()
print(bin(800))