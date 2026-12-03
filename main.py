import Lexer

while True:
    text = input("Alurius > ")
    if text.strip() == "":
        continue
    result, Error = Lexer.run('<stdin>', text)
    
    if Error:
        print(Error.as_string())
    else:
        print(result)
