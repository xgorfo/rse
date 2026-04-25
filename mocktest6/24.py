from re import *
f = open('24.txt')
s = f.readline().strip()
pattern = r'[A-F]+(?:[*+][A-F]+)*'
print(max(len(c) for c in findall(pattern, s)))