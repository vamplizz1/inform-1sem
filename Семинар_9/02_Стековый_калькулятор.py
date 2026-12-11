def calculate(expression):
    stack = []
    for part in expression.split():
        if part in '+-*/':
            if len(stack) < 2:
                raise ValueError('Некорректное выражение')
            right = stack.pop()
            left = stack.pop()
            if part == '+':
                stack.append(left + right)
            elif part == '-':
                stack.append(left - right)
            elif part == '*':
                stack.append(left * right)
            else:
                stack.append(left / right)
        else:
            try:
                stack.append(float(part))
            except ValueError:
                raise ValueError('Некорректное выражение') from None
    if len(stack) != 1:
        raise ValueError('Некорректное выражение')
    return stack[0]


if __name__ == '__main__':
    try:
        print(calculate(input()))
    except (ValueError, ZeroDivisionError) as error:
        print(error)
