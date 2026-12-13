text = input("Введите строку из русских букв: ")

result = ""

for char in text:
    if char == 'а':
        result += 'б'
    elif char == 'б':
        result += 'а'
    elif char == 'А':
        result += 'Б'
    elif char == 'Б':
        result += 'А'
    else:
        result += char

print(result)