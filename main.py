def main():
    password = input("Введите пароль: ")
    score = 0


    def is_very_long(password):
        result = len(password) > 12
        return result


    def has_digit(password):
        return any(symbol.isdigit() for symbol in password)
        

    def has_upper_letters(password):
        return any(symbol.isupper() for symbol in password)


    def has_lower_letters(password):
        return any(symbol.islower() for symbol in password)
        

    def has_symbols(password):
        return any(not symbol.isdigit() and not symbol.isalpha() for symbol in password)


    function_list = [is_very_long(password), has_digit(password), has_upper_letters(password), has_lower_letters(password), has_symbols(password)]
    for function in function_list:
        if function:
            score = score + 2


    print(f"Рейтинг пароля: {score}")


if __name__ == '__main__':
    main()
