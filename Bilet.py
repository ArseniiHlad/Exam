def dec_to_hex(n: int) -> str:
    if n == 0:
        return "0"
    digits = "0123456789ABCDEF"
    sign = "-" if n < 0 else ""
    n = abs(n)
    res = ""
    while n > 0:
        res = digits[n % 16] + res
        n //= 16
    return sign + res

with open("input.txt", "r", encoding="utf-8") as f:
    raw = f.read().strip()

result = []
for item in raw.split(";"):
    item = item.strip()
    if not item:
        continue
    num = int(item)
    if -127 <= num <= 127:
        result.append(dec_to_hex(num))
    else:
        result.append(f"ERR({num})")

with open("output.txt", "w", encoding="utf-8") as f:
    f.write(";".join(result))

print("Готово! Результат записан в output.txt")