########################
# DIGITOS              #
########################

DIGITOS = '0123456789'

########################
# ERROR                #
########################

class Error:
    def __init__(self, error_name, details):
        self.error_name = error_name
        self.details = details
        
    def as_string(self):
        result = f'{self.error_name}: {self.details}'
        return result

class IllegalCharError(Error):
    def __init__(self,details):
        super().__init__('Ilegal Character', details)
        

########################
# TOKENS               #
########################

TokenType_INT          ='TOKENTYPE_INT'
TokenType_FLOAT        ='FLOAT'
TokenType_PLUS         ='PLUS'
TokenType_MINUS        ='MINUS'
TokenType_MUL          ='MUL'
TokenType_DIV          ='DIV'
TokenType_PAR_A       ='PAR_A'
TokenType_PAR_C       ='PAR_C'

########################
# LEXER                #
########################

class Token:
    def __init__(self, type_ , value = None):
        self.type = type_
        self.value = value
        
    def __repr__(self):
        if self.value: return f'{self.type}:{self.value}'
        return f'{self.type}'
    
class Lexer:
    def __init__(self, text):
        self.text = text
        self.pos = -1
        self.current_char = None
        self.advance()
        
    def  advance(self):
        self.pos += 1
        self.current_char = self.text[self.pos] if self.pos < len(self.text) else None
        
    def make_Tokens(self):
        Tokens = []
        
        while self.current_char != None:
            if self.current_char in ' \t ':
                self.advance()
                
            elif self.current_char in DIGITOS:
                Tokens.append(self.make_Number())
                
            elif self.current_char == '+':
                Tokens.append(Token(TokenType_PLUS))
                self.advance()
                
            elif self.current_char == '-':
                Tokens.append(Token(TokenType_MINUS))
                self.advance()
                
            elif self.current_char == '*':
                Tokens.append(Token(TokenType_MUL))
                self.advance()
                
            elif self.current_char == '/':
                Tokens.append(Token(TokenType_DIV))
                self.advance()
                
            elif self.current_char == '(':
                Tokens.append(Token(TokenType_PAR_A))
                self.advance()
                
            elif self.current_char == ')':
                Tokens.append(Token(TokenType_PAR_C))
                self.advance()
            else:
                char = self.current_char
                self.advance()
                return [], IllegalCharError("'" + char + "'")
        return Tokens, None
    def  make_Number(self):
        num_str = ''
        dot_count = 0
        
        while self.current_char != None and self.current_char in DIGITOS + '.':
            if self.current_char =='.':
                if dot_count ==1: break
                dot_count += 1
                num_str += '.'
            else:
                num_str += self.current_char
            self.advance()
        if dot_count == 0:
            return Token(TokenType_INT, int(num_str))
        else:
            return Token(TokenType_FLOAT, float(num_str))
        
        
        
#################

def run(text):
    lexer = Lexer(text)
    Tokens, Error = lexer.make_Tokens()
    
    return Tokens,Error