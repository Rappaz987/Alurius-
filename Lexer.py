import string
########################
# CONSTANTE            #
########################
DIGITOS = '0123456789'
LETRAS = string.ascii_letters + '_'
LETRAS_DIGITOS = LETRAS + DIGITOS
########################
# POSICION             #
########################
class Posicion:
    def __init__(self, idx, ln, col, fn, txt):
        self.idx = idx
        self.ln = ln
        self.col = col
        self.fn = fn
        self.txt = txt
    def advance(self, current_char=None):
        self.idx += 1
        self.col += 1
        
        if current_char == '\n':
            self.ln += 1
            self.col = 0
        
        return self
    def copiar(self):
        return Posicion(self.idx, self.ln, self.col, self.fn, self.txt)
########################
# ERROR                #
########################

class Error:
    def __init__(self, pos_inicio, pos_final, error_name, details):
        self.pos_inicio = pos_inicio
        self.pos_final =  pos_final
        self.error_name = error_name
        self.details = details
        
    def as_string(self):
        result = f'{self.error_name}: {self.details}\n'
        result += f'Archivo {self.pos_inicio.fn}, línea {self.pos_inicio.ln + 1}, columna {self.pos_inicio.col + 1}\n'
        result += self.string_with_arrows()
        return result
    def string_with_arrows(self):
        linea = self.pos_inicio.txt.split('\n')[self.pos_inicio.ln]
        largo = max(1, self.pos_final.col - self.pos_inicio.col)
        return linea + '\n' + ' ' * self.pos_inicio.col + '^' * largo
    
class IllegalCharError(Error):
    def __init__(self, pos_inicio, pos_final, details):
        super().__init__(pos_inicio, pos_final, 'ERROR: CARACTER ILEGAL', details)
        
class CadenaSinCerrarError(Error):
    def __init__(self, pos_inicio, pos_final, details):
        super().__init__(pos_inicio, pos_final, 'ERROR: CADENA SIN CERRAR', details)
########################
# TOKENS               #
########################

TokenType_INT          ='INT'
TokenType_FLOAT        ='FLOAT'
TokenType_SUMA         ='PLUS'
TokenType_RESTA        ='MINUS'
TokenType_MULT         ='MUL'
TokenType_DIV          ='DIV'
TokenType_PAR_A        ='PAR_A'
TokenType_PAR_C        ='PAR_C'
TokenType_LLAVE_A      ='LLAVE_A'
TokenType_LLAVE_C      ='LLAVE_C'
TokenType_COR_A        ='COR_A'
TokenType_COR_C        ='COR_C'
TokenType_PUNTOCOMA    ='PUNTOCOMA'
TokenType_COMA         ='COMA'
TokenType_ASIGNACION   ='ASIGNACION'
TokenType_IGUAL        ='IGUAL'
TokenType_DIFERENTE    ='DIFERENTE'
TokenType_MAYOR        ='MAYOR'
TokenType_MENOR        ='MENOR'
TokenType_MAYOR_IGUAL  ='MAYOR_IGUAL'
TokenType_MENOR_IGUAL  ='MENOR_IGUAL'
TokenType_ID           ='ID'
TokenType_STRING       ='STRING'
TokenType_IF           ='IF'
TokenType_ELSE         ='ELSE'
TokenType_WHILE        ='WHILE'
TokenType_RETURN       ='RETURN'
TokenType_CHAR         ='CHAR'
TokenType_AND          ='AND'
TokenType_OR           ='OR'
TokenType_EOF          ='EOF'
PALABRAS_CLAVE = {
    'if':     TokenType_IF,
    'else':   TokenType_ELSE,
    'while':  TokenType_WHILE,
    'return': TokenType_RETURN,
    'char':   TokenType_CHAR,
    'and':    TokenType_AND,
    'or':     TokenType_OR,
}

########################
# LEXER                #
########################

class Token:
    def __init__(self, type_ , value = None, pos_inicio = None, pos_final = None):
        self.type = type_
        self.value = value
        self.pos_inicio = None
        self.pos_final = None
        
        if pos_inicio is not None:
            self.pos_inicio = pos_inicio.copiar()
            self.pos_final = pos_inicio.copiar()
            self.pos_final.advance()
        
        if pos_final is not None:
            self.pos_final = pos_final.copiar()
        
    def __repr__(self):
        if self.value is not None: return f'{self.type}:{self.value}'
        return f'{self.type}'
    
class Lexer:
    def __init__(self, fn, text):
        self.fn = fn
        self.text = text
        self.pos = Posicion(-1, 0, -1, fn, text)
        self.current_char = None
        self.advance()
        
    def  advance(self):
        self.pos.advance(self.current_char)
        self.current_char = self.text[self.pos.idx] if self.pos.idx < len(self.text) else None
        
    def make_Tokens(self):
        Tokens = []
        
        while self.current_char != None:
            if self.current_char in ' \t\r\n':
                self.advance()
                
            elif self.current_char == '#':
                self.skip_Comment()
                
            elif self.current_char in DIGITOS:
                Tokens.append(self.make_Number())
            
            elif self.current_char in LETRAS:
                Tokens.append(self.make_Identifier())
            
            elif self.current_char == '"':
                token, error = self.make_String()
                if error: return [], error
                Tokens.append(token)
            
            elif self.current_char == '+':
                Tokens.append(Token(TokenType_SUMA, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '-':
                Tokens.append(Token(TokenType_RESTA, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '*':
                Tokens.append(Token(TokenType_MULT, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '/':
                Tokens.append(Token(TokenType_DIV, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '(':
                Tokens.append(Token(TokenType_PAR_A, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == ')':
                Tokens.append(Token(TokenType_PAR_C, pos_inicio=self.pos))
                self.advance()
            
            elif self.current_char == '{':
                Tokens.append(Token(TokenType_LLAVE_A, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '}':
                Tokens.append(Token(TokenType_LLAVE_C, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == '[':
                Tokens.append(Token(TokenType_COR_A, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == ']':
                Tokens.append(Token(TokenType_COR_C, pos_inicio=self.pos))
                self.advance()
                
            elif self.current_char == ';':
                Tokens.append(Token(TokenType_PUNTOCOMA, pos_inicio=self.pos))
                self.advance()
            
            elif self.current_char == ',':
                Tokens.append(Token(TokenType_COMA, pos_inicio=self.pos))
                self.advance()
            elif self.current_char == '=':
                Tokens.append(self.make_Operador(TokenType_ASIGNACION, TokenType_IGUAL))
                
            elif self.current_char == '>':
                Tokens.append(self.make_Operador(TokenType_MAYOR, TokenType_MAYOR_IGUAL))
                
            elif self.current_char == '<':
                Tokens.append(self.make_Operador(TokenType_MENOR, TokenType_MENOR_IGUAL))
                
            elif self.current_char == '!':
                pos_inicio = self.pos.copiar()
                self.advance()
                if self.current_char == '=':
                    self.advance()
                    Tokens.append(Token(TokenType_DIFERENTE, pos_inicio=pos_inicio, pos_final=self.pos))
                else:
                    return [], IllegalCharError(pos_inicio, self.pos.copiar(), "'!'")
                
            else:
                pos_inicio = self.pos.copiar()
                char = self.current_char
                self.advance()
                return [], IllegalCharError(pos_inicio, self.pos.copiar(), "'" + char + "'")
        Tokens.append(Token(TokenType_EOF, pos_inicio=self.pos))
        return Tokens, None
    def  make_Number(self):
        num_str = ''
        Contar_Puntos = 0
        pos_inicio = self.pos.copiar()
        
        while self.current_char != None and self.current_char in DIGITOS + '.':
            if self.current_char =='.':
                if Contar_Puntos ==1: break
                Contar_Puntos += 1
                num_str += '.'
            else:
                num_str += self.current_char
            self.advance()
        if Contar_Puntos == 0:
            return Token(TokenType_INT, int(num_str), pos_inicio, self.pos)
        else:
            return Token(TokenType_FLOAT, float(num_str), pos_inicio, self.pos)
        
    def make_Identifier(self):
        id_str = ''
        pos_inicio = self.pos.copiar()
        
        while self.current_char != None and self.current_char in LETRAS_DIGITOS:
            id_str += self.current_char
            self.advance()
        if id_str in PALABRAS_CLAVE:
            return Token(PALABRAS_CLAVE[id_str], pos_inicio=pos_inicio, pos_final=self.pos)
        return Token(TokenType_ID, id_str, pos_inicio, self.pos)
    
    def make_String(self):
        pos_inicio = self.pos.copiar()
        cadena = ''
        escapar = False
        escapes = {'n': '\n', 't': '\t'}
        self.advance()
        
        while self.current_char != None and (self.current_char != '"' or escapar):
            if escapar:
                cadena += escapes.get(self.current_char, self.current_char)
                escapar = False
            elif self.current_char == '\\':
                escapar = True
            else:
                cadena += self.current_char
            self.advance()
            
        if self.current_char != '"':
            return None, CadenaSinCerrarError(pos_inicio, self.pos.copiar(), 'Falta cerrar las comillas')
        
        self.advance()
        return Token(TokenType_STRING, cadena, pos_inicio, self.pos), None
    
    def make_Operador(self, simple, doble):
        pos_inicio = self.pos.copiar()
        self.advance()
        if self.current_char == '=':
            self.advance()
            return Token(doble, pos_inicio=pos_inicio, pos_final=self.pos)
        return Token(simple, pos_inicio=pos_inicio, pos_final=self.pos)
    
    def skip_Comment(self):
        self.advance()
        while self.current_char != None and self.current_char != '\n':
            self.advance()
             
########################
#   RUN LEXER          #
########################

def run(fn, text):
    lexer = Lexer(fn, text)
    Tokens, Error = lexer.make_Tokens()
    return Tokens,Error