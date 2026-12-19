grammar PrintCall;

program
    : printCall* EOF
    ;

printCall
    : 'print' '(' argList? ')'
    ;

argList
    : argItem (',' argItem)* ','?
    ;

argItem
    : kwarg
    | expr
    ;

kwarg
    : ('sep' | 'end') '=' STRING
    ;

expr
    : primary (OP primary)*
    ;

primary
    : STRING
    | NUMBER
    | IDENT ('(' callArgs? ')')?
    | '(' expr? ')'
    ;

callArgs
    : expr (',' expr)* ','?
    ;

STRING
    : '"' ( '\\' . | ~["\\\r\n] )* '"'
    | '\'' ( '\\' . | ~['\\\r\n] )* '\''
    ;

NUMBER
    : [0-9]+ ('.' [0-9]+)?
    ;

IDENT
    : [a-zA-Z_] [a-zA-Z0-9_]*
    ;

OP
    : '**' | '//' | '+' | '-' | '*' | '/' | '%'
    ;

WS
    : [ \t\r\n]+ -> skip
    ;
