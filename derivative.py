NO_TOKEN = 0
INTEGER = 1
LEFT_PAREN = 2
RIGHT_PAREN = 3
PLUS = 4
MINUS = 5
MULTIPLY = 6
DIVIDE = 7
EXPONENT = 8
SINE = 9
COSINE = 10
TANGENT = 11
VARIABLE = 12

def get_all_tokens(all_text):
    tokens = []
    current_index = 0
    while current_index < len(all_text):
        (next_index, current_token) = get_next_token(current_index, all_text)
        current_index = next_index
        if current_token[0] != NO_TOKEN:
            tokens.append(current_token)
        else:
            break
    return tokens

def get_next_token(current_index, all_text):
    if current_index >= len(all_text):
        return (current_index, (NO_TOKEN,))
    while current_index < len(all_text) and all_text[current_index].isspace():
        current_index += 1
        if current_index >= len(all_text):
            return (current_index, (NO_TOKEN,))

    if all_text[current_index] >= '0' and all_text[current_index] <= '9':
        num_string = ""
        num_string += all_text[current_index]
        current_index += 1
        while current_index < len(all_text) and '0' <= all_text[current_index] <= '9':
            num_string += all_text[current_index]
            current_index += 1
        our_number = int(num_string)
        return (current_index, (INTEGER, our_number))
    if (all_text[current_index] >= 'a' and all_text[current_index] <= 'z') or (all_text[current_index] >= 'A' and all_text[current_index] <= 'Z'):
        var_string = ""
        var_string += all_text[current_index]
        current_index += 1
        while current_index < len(all_text) and (('a' <= all_text[current_index] <= 'z') or ('A' <= all_text[current_index] <= 'Z')):
            var_string += all_text[current_index]
            current_index += 1
        functions = {"sin": SINE, "cos": COSINE, "tan": TANGENT}
        if var_string in functions:
            return (current_index, (functions[var_string],))
        return (current_index, (VARIABLE, var_string))
    
    if all_text[current_index] == '(':
        return (current_index + 1, (LEFT_PAREN,))
    if all_text[current_index] == ')':
        return (current_index + 1, (RIGHT_PAREN,))
    if all_text[current_index] == '+':
        return (current_index + 1, (PLUS,))
    if all_text[current_index] == '-':
        return (current_index + 1, (MINUS,))
    if all_text[current_index] == '*':
        return (current_index + 1, (MULTIPLY,))
    if all_text[current_index] == '/':
        return (current_index + 1, (DIVIDE,))
    if all_text[current_index] == '^':
        return (current_index + 1, (EXPONENT,))
    print("Error!")
    exit()

text = input("Enter function: ")
print(get_all_tokens(text))