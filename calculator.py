while True:
    op = input()
    if op == 'стоп':
      break
    num1 = float(input())
    num2 = float(input())
    if op == '+':
      print(num1 + num2)
    elif op == '-':
      print(num1 - num2)
    elif op == '*':
      print(num1 * num2)
    elif op == '**':
      print(num1 ** num2)
    elif op == '/':
      if num2 == 0:
        print('На 0 делить нельзя!')
      else:
        print(round(num1 / num2, 2))
    elif op == '//':
      if num2 == 0:
        print('На 0 делить нельзя!')
      else:
        print(num1 // num2)
    elif op == '%':
      if num2 == 0:
        print('На 0 делить нельзя!')
      else:
        print(round(num1 % num2, 2))
    else:
      print('Неверный знак операции!')