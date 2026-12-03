import Lexer

while True:
    text = input("Alurius > ")
    result, Error = Lexer.run(text)
    
    if Error:
        print(Error.as_string())
    else:
        print(result)