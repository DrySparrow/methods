# -*- coding: utf-8 -*-
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "antlr_gen"))

from antlr4 import CommonTokenStream, InputStream
from antlr4.error.ErrorListener import ErrorListener

from parser_core import PrintParser, TEXT_CONTENTS
from PrintCallLexer import PrintCallLexer
from PrintCallParser import PrintCallParser


class CollectingErrorListener(ErrorListener):
    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offendingSymbol, line, column, msg, e):
        self.errors.append({
            "line": line,
            "column": column + 1,
            "message": msg,
        })


def run_manual(code: str):
    t0 = time.perf_counter()
    errs = PrintParser.analyze(code, file_path="<test>")
    dt_ms = (time.perf_counter() - t0) * 1000
    return errs, dt_ms


def run_antlr(code: str):
    t0 = time.perf_counter()
    stream = InputStream(code)
    lexer = PrintCallLexer(stream)
    lex_err = CollectingErrorListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lex_err)

    tokens = CommonTokenStream(lexer)
    parser = PrintCallParser(tokens)
    par_err = CollectingErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(par_err)

    parser.program()
    dt_ms = (time.perf_counter() - t0) * 1000
    return lex_err.errors + par_err.errors, dt_ms


def main():
    cases = [
        ("valid_basic", 'print("Result:", 100)'),
        ("valid_sep_end", 'print("2026", "06", "07", sep="-", end="\\n")'),
        ("valid_call_arg", "print(a, b, 2, g())"),
        ("err_unclosed_str", 'print("Ошибка: незакрытая строка)'),
        ("err_missing_rparen", 'print("Ошибка скобок", x'),
        ("err_bad_sep", 'print("Ошибка параметров", sep=123)'),
        ("report_sample", TEXT_CONTENTS["Тестовый пример"]),
    ]

    for _, code in cases:
        run_manual(code)
        run_antlr(code)

    runs = 50
    print(f"{'CASE':<20} | {'MAN_ERR':>7} | {'ANT_ERR':>7} | {'MAN_ms':>8} | {'ANT_ms':>8}")
    print("-" * 63)

    for name, code in cases:
        m_errs, _ = run_manual(code)
        a_errs, _ = run_antlr(code)

        m_time = sum(run_manual(code)[1] for _ in range(runs)) / runs
        a_time = sum(run_antlr(code)[1] for _ in range(runs)) / runs

        print(f"{name:<20} | {len(m_errs):>7} | {len(a_errs):>7} | {m_time:>8.4f} | {a_time:>8.4f}")
        if (len(m_errs) == 0) != (len(a_errs) == 0):
            print(f"   MANUAL: {[e['message'] for e in m_errs]}")
            print(f"   ANTLR : {[e['message'] for e in a_errs]}")


if __name__ == "__main__":
    main()
