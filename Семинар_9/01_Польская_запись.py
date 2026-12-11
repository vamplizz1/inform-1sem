import re


def tokens(expression):
    parts = re.findall(r'\d+(?:\.\d+)?|[A-Za-zА-Яа-яЁё_][\w]*|[()+*/-]', expression)
    if ''.join(parts) != re.sub(r'\s+', '', expression):
        raise ValueError('Недопустимый символ')
    return parts


def postfix(expression):
    priority = {'+': 1, '-': 1, '*': 2, '/': 2}
    result = []
    stack = []
    expected_value = True
    for part in tokens(expression):
        if part not in priority and part not in '()':
            if not expected_value:
                raise ValueError('Пропущен оператор')
            result.append(part)
            expected_value = False
        elif part == '(':
            if not expected_value:
                raise ValueError('Пропущен оператор')
            stack.append(part)
        elif part == ')':
            if expected_value:
                raise ValueError('Пустые скобки')
            while stack and stack[-1] != '(':
                result.append(stack.pop())
            if not stack:
                raise ValueError('Несогласованные скобки')
            stack.pop()
        else:
            if expected_value:
                raise ValueError('Пропущено число')
            while stack and stack[-1] != '(' and priority[stack[-1]] >= priority[part]:
                result.append(stack.pop())
            stack.append(part)
            expected_value = True
    if expected_value:
        raise ValueError('Неполное выражение')
    while stack:
        part = stack.pop()
        if part == '(':
            raise ValueError('Несогласованные скобки')
        result.append(part)
    return ' '.join(result)


def prefix(expression):
    stack = []
    for part in postfix(expression).split():
        if part in '+-*/':
            right = stack.pop()
            left = stack.pop()
            stack.append(part + ' ' + left + ' ' + right)
        else:
            stack.append(part)
    return stack[0]


if __name__ == '__main__':
    expression = input()
    print(prefix(expression))
    print(postfix(expression))
