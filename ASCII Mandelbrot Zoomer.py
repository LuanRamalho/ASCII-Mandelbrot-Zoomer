for y in range(-20, 20):
    line = ""
    for x in range(-40, 40):
        zx, zy = x / 20, y / 10
        z = 0
        c = complex(zx, zy)
        for i in range(20):
            z = z * z + c
            if abs(z) > 2:
                break
        line += "@" if i > 15 else "."
    print(line)

input()