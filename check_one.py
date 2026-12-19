import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "antlr_gen"))

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener
from parser_core import PrintParser
from PrintCallLexer import PrintCallLexer
from PrintCallParser import PrintCallParser


class CollectingErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append(f"строка {line}, столбец {column + 1}: {msg}")


code = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else input("Введи строку с print: ")

m_errs = PrintParser.analyze(code, file_path="<ввод>")
print("\n[Ручной парсер]")
if not m_errs:
    print("  OK (ошибок нет)")
for e in m_errs:
    print(f"  строка {e['line']}, столбец {e['column']}: {e['message']}")

lexer = PrintCallLexer(InputStream(code))
lex_err = CollectingErrorListener()
lexer.removeErrorListeners()
lexer.addErrorListener(lex_err)

parser = PrintCallParser(CommonTokenStream(lexer))
par_err = CollectingErrorListener()
parser.removeErrorListeners()
parser.addErrorListener(par_err)

parser.program()
a_errs = lex_err.errors + par_err.errors
print("\n[ANTLR]")
if not a_errs:
    print("  OK (ошибок нет)")
for e in a_errs:
    print(f"  {e}")
