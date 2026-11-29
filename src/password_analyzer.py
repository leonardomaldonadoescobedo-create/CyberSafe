def password_analyzer(weak, weak_password):
    password = input("\nIntroduce a password:")

    def analysis(operation, flag):
        try:
            return f"Minimum {operation}: {flag}"

        except NameError:
            return "Variable inexistente"

    operation = ""
    flag = "PASS"
    length = "PASS"

    if len(password) < 12:
        operation = "(12 characters)"
        flag = "FAIL"
        length = "FAIL"
        print(analysis(operation, flag))
    else:
        operation = "(12 characters)"
        print(analysis(operation, flag))

    flag_capital = False
    flag_lower_case = False
    flag_digit = False

    for i in password:
        if i.isupper():
            flag_capital = True
        if i.islower():
            flag_lower_case = True
        if i.isdigit():
            flag_digit = True

    if not flag_capital:
        operation = "(a capital)"
        flag = "FAIL"
        print(analysis(operation,flag))
    else:
        operation = "(a capital)"
        flag = "PASS"
        print(analysis(operation,flag))

    if not flag_lower_case:
        operation = "(a lowercase)"
        flag = "FAIL"
        print(analysis(operation, flag))
    else:
        operation = "(a lowercase)"
        flag = "PASS"
        print(analysis(operation, flag))

    if not flag_digit:
        operation = "(a digit)"
        flag = "FAIL"
        print(analysis(operation, flag))
    else:
        operation = "(a digit)"
        flag = "PASS"
        print(analysis(operation, flag))

    list_flag = [
         length,
         flag_capital,
         flag_lower_case,
         flag_digit
    ]

    if all(list_flag[1:4]) and list_flag[0] == "PASS":
         print("The password is secure")
    else:
         weak += 1
         weak_password[3] = "WARNING"

    return weak