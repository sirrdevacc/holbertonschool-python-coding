#!/usr/bin/python3
for i in range(8):
    for j in range(10):
        if j > i:
            print(str(i)+str(j), end=", ")
        else:
            continue
print("89")
