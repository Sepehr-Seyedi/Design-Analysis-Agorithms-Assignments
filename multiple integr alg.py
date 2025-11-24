def multiply(u, v):
    u_str, v_str = str(u), str(v)


    n = max(len(u_str), len(v_str))

    if u == 0 or v == 0:
        return 0

    if n <= threshold:
        return u * v
    else:
        m = n // 2
        x, y = divmod(u, 10**m)
        w, z = divmod(v, 10**m)

        a = multiply(x, w)
        b = multiply(x + y, w + z)
        c = multiply(y, z)

        result = a * 10**(2*m) + (b - a - c) * 10**m + c
        return result

# Example usage
u = 12345678901234567890
v = 98765432109876543210

threshold = 3  

result = multiply(u, v)
print(f"The result of multiplying {u} and {v} is: {result}")
