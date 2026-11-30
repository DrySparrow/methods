# -*- coding: utf-8 -*-
"""
Модуль синтаксического анализатора для функции print() в Python.
Реализует сканер и рекурсивный спуск по грамматике G[<Print>]
с нейтрализацией синтаксических ошибок по методу Айронса.
"""


class PrintParser:
    @staticmethod
    def analyze(text, file_path="<текущий документ>"):
        # Анализирует текст программы на наличие синтаксических ошибок в вызовах print(...)
        errors = []
        lines = text.splitlines()

        for line_idx, line in enumerate(lines, start=1):
            stripped = line.strip()
            # Пропускаем пустые строки и комментарии
            if not stripped or stripped.startswith("#"):
                continue

            idx = 0
            while True:
                idx = line.find("print", idx)
                if idx == -1:
                    break

                is_prev_id = idx > 0 and (line[idx - 1].isalnum() or line[idx - 1] == "_")
                is_next_id = idx + 5 < len(line) and (line[idx + 5].isalnum() or line[idx + 5] == "_")

                if is_prev_id or is_next_id:
                    idx += 5
                    continue

                PrintParser._analyze_print_call(line, idx, line_idx, file_path, errors)
                idx += 5

            # Проверка баланса скобок в строках без print
            if "print" not in line:
                PrintParser._check_line_parens(line, line_idx, file_path, errors)

        return errors

    @staticmethod
    def _check_line_parens(line, line_idx, file_path, errors):
        stack = []
        in_str = None
        for i, ch in enumerate(line):
            if in_str:
                if ch == in_str and (i == 0 or line[i - 1] != "\\"):
                    in_str = None
                continue
            if ch in ('"', "'"):
                in_str = ch
            elif ch == "(":
                stack.append(i)
            elif ch == ")":
                if not stack:
                    errors.append({
                        "file": file_path,
                        "line": line_idx,
                        "column": i + 1,
                        "message": "Лишняя закрывающая скобка ')'",
                    })
                else:
                    stack.pop()
        if in_str:
            pos = line.find(in_str)
            errors.append({
                "file": file_path,
                "line": line_idx,
                "column": (pos + 1) if pos != -1 else 1,
                "message": "Незакрытая строковая константа",
            })
        for pos in stack:
            errors.append({
                "file": file_path,
                "line": line_idx,
                "column": pos + 1,
                "message": "Незакрытая круглая скобка '('",
            })

    @staticmethod
    def _tokenize(line, start_pos, line_idx, file_path, errors):
        # Разбивает срез строки начиная с start_pos на токены
        tokens = []
        i = start_pos
        n = len(line)

        while i < n:
            ch = line[i]
            if ch.isspace():
                i += 1
                continue

            col = i + 1

            if ch in ('"', "'"):
                quote = ch
                begin = i
                i += 1
                closed = False
                while i < n:
                    if line[i] == quote and line[i - 1] != "\\":
                        closed = True
                        i += 1
                        break
                    i += 1
                if not closed:
                    errors.append({
                        "file": file_path,
                        "line": line_idx,
                        "column": col,
                        "message": "Незакрытая строковая константа в вызове print",
                    })
                tokens.append(("STRING", line[begin:i], col, i))
                continue

            if ch == "(":
                tokens.append(("LPAREN", ch, col, i + 1))
                i += 1
                continue
            if ch == ")":
                tokens.append(("RPAREN", ch, col, i + 1))
                i += 1
                continue
            if ch == ",":
                tokens.append(("COMMA", ch, col, i + 1))
                i += 1
                continue
            if ch == "=":
                tokens.append(("EQ", ch, col, i + 1))
                i += 1
                continue
            if ch in ("+", "-", "*", "/", "%", "**", "//"):
                tokens.append(("OP", ch, col, i + 1))
                i += 1
                continue

            if ch.isdigit():
                begin = i
                has_dot = False
                while i < n and (line[i].isdigit() or (line[i] == "." and not has_dot)):
                    if line[i] == ".":
                        has_dot = True
                    i += 1
                tokens.append(("NUMBER", line[begin:i], col, i))
                continue

            if ch.isalpha() or ch == "_":
                begin = i
                while i < n and (line[i].isalnum() or line[i] == "_"):
                    i += 1
                tokens.append(("IDENT", line[begin:i], col, i))
                continue

            tokens.append(("OTHER", ch, col, i + 1))
            i += 1

        return tokens

    @staticmethod
    def _analyze_print_call(line, print_idx, line_idx, file_path, errors):
        # Рекурсивный спуск для вызова print(...) с нейтрализацией ошибок по Айронсу
        tokens = PrintParser._tokenize(line, print_idx + 5, line_idx, file_path, errors)
        pos = 0
        end_col = len(line) + 1

        def current():
            return tokens[pos] if pos < len(tokens) else None

        def peek(offset=1):
            idx = pos + offset
            return tokens[idx] if 0 <= idx < len(tokens) else None

        def add_err(col, msg):
            errors.append({
                "file": file_path,
                "line": line_idx,
                "column": col,
                "message": msg,
            })

        def skip_until(sync_kinds):
            # Нейтрализация по методу Айронса: отбрасываем токены до допустимого
            nonlocal pos
            while pos < len(tokens) and tokens[pos][0] not in sync_kinds:
                pos += 1

        def parse_call_args():
            # Разбор списка аргументов внутри вызова функции f(...)
            nonlocal pos
            if current() and current()[0] == "RPAREN":
                pos += 1
                return True

            while True:
                if not parse_expr():
                    skip_until({"COMMA", "RPAREN"})
                nxt = current()
                if nxt is None:
                    add_err(end_col, "Незакрытая круглая скобка '(' в вызове функции")
                    return False
                if nxt[0] == "RPAREN":
                    pos += 1
                    return True
                if nxt[0] == "COMMA":
                    pos += 1
                    after_c = current()
                    if after_c is None:
                        add_err(nxt[2], "Незакрытая круглая скобка '(' после запятой")
                        return False
                    if after_c[0] == "RPAREN":
                        add_err(after_c[2], "Лишняя запятая перед ')'")
                        pos += 1
                        return False
                else:
                    add_err(nxt[2], f"Ожидалась ',' или ')' вместо '{nxt[1]}'")
                    skip_until({"COMMA", "RPAREN"})
                    if current() and current()[0] == "COMMA":
                        pos += 1
                    elif current() and current()[0] == "RPAREN":
                        pos += 1
                        return False
                    else:
                        return False

        def parse_primary():
            # Разбор первичного выражения: STRING | NUMBER | IDENT['(' args ')'] | '(' expr ')'
            nonlocal pos
            tok = current()
            if tok is None:
                add_err(end_col, "Ожидался аргумент (строка, число, идентификатор или вызов)")
                return False

            kind, val, col, _ = tok
            if kind in ("STRING", "NUMBER"):
                pos += 1
                return True

            if kind == "IDENT":
                pos += 1
                # Если сразу после идентификатора идёт '(', это вызов функции вроде g() или g(x, 1)
                if current() and current()[0] == "LPAREN":
                    pos += 1
                    return parse_call_args()
                return True

            if kind == "LPAREN":
                pos += 1
                inner = current()
                if inner is None or inner[0] == "RPAREN":
                    err_col = inner[2] if inner else col
                    add_err(err_col, "Пустые скобки '()' не являются допустимым выражением")
                    if inner and inner[0] == "RPAREN":
                        pos += 1
                    return False
                ok = parse_expr()
                after = current()
                if after and after[0] == "RPAREN":
                    pos += 1
                    return ok
                add_err(after[2] if after else end_col, "Ожидалась закрывающая скобка ')'")
                return False

            if kind == "RPAREN":
                add_err(col, "Ожидался аргумент перед ')' (пустой аргумент или висячая запятая)")
            elif kind == "COMMA":
                add_err(col, "Лишняя запятая: пропущен аргумент перед ','")
            else:
                add_err(col, f"Неожиданный токен '{val}' вместо аргумента")
            skip_until({"COMMA", "RPAREN"})
            return False

        def parse_expr():
            # Разбор выражения (первичный элемент + возможные бинарные операции)
            nonlocal pos
            if not parse_primary():
                return False

            while current() and current()[0] == "OP":
                op_tok = current()
                pos += 1
                if not parse_primary():
                    add_err(op_tok[2], f"Ожидался операнд после оператора '{op_tok[1]}'")
                    return False
            return True

        # Обязательная '(' после print
        tok = current()
        if tok is None or tok[0] != "LPAREN":
            add_err(tok[2] if tok else end_col, "Ожидалась открывающая скобка '(' после print")
            return
        pos += 1

        # Пустой вызов print() допустим в Python
        if current() and current()[0] == "RPAREN":
            return

        # Список аргументов и именованных параметров sep / end
        seen_kwargs = set()
        while True:
            tok = current()
            if tok is None:
                add_err(end_col, "Незакрытая скобка '(' в вызове print")
                break
            if tok[0] == "RPAREN":
                add_err(tok[2], "Лишняя запятая или пустой элемент перед ')'")
                break

            # Проверяем именованный параметр sep=... или end=...
            nxt = peek(1)
            if tok[0] == "IDENT" and tok[1] in ("sep", "end") and nxt and nxt[0] == "EQ":
                param_name = tok[1]
                param_col = tok[2]
                if param_name in seen_kwargs:
                    add_err(param_col, f"Повторяющийся именованный параметр '{param_name}'")
                seen_kwargs.add(param_name)

                pos += 2
                val_tok = current()
                if val_tok is None or val_tok[0] != "STRING":
                    add_err(
                        val_tok[2] if val_tok else end_col,
                        f"Параметр '{param_name}' должен иметь строковое значение",
                    )
                    skip_until({"COMMA", "RPAREN"})
                else:
                    pos += 1
            else:
                if not parse_expr():
                    cur_after = current()
                    if cur_after and cur_after[0] not in ("COMMA", "RPAREN"):
                        pos += 1

            # После аргумента или параметра ожидаем ',' или ')'
            sep_tok = current()
            if sep_tok is None:
                add_err(end_col, "Незакрытая скобка '(' в вызове print")
                break
            if sep_tok[0] == "RPAREN":
                break
            if sep_tok[0] == "COMMA":
                pos += 1
                after_comma = current()
                if after_comma is None:
                    add_err(sep_tok[2], "Незакрытая скобка '(' после запятой")
                    break
                if after_comma[0] == "RPAREN":
                    add_err(after_comma[2], "Лишняя запятая перед ')'")
                    break
            else:
                add_err(sep_tok[2], f"Ожидалась ',' или ')' вместо '{sep_tok[1]}'")
                skip_until({"COMMA", "RPAREN"})
                if current() and current()[0] == "COMMA":
                    pos += 1
                elif current() and current()[0] == "RPAREN":
                    break
                elif current() is None:
                    break


# Содержимое для пунктов меню "Текст"
TEXT_CONTENTS = {
    "Постановка задачи": (
        "Постановка задачи:\n\n"
        "Разработать языковой процессор (синтаксический анализатор) для проверки синтаксиса "
        "и корректности использования функции print() в языке Python.\n"
        "Программа должна выполнять лексический и синтаксический анализ исходного кода, "
        "выявлять ошибки (незакрытые скобки, незакрытые кавычки, ошибки в параметрах sep/end), "
        "отображать их в таблице с возможностью перехода к строке ошибки и предоставлять "
        "полнофункциональный текстовый редактор с подсветкой синтаксиса."
    ),
    "Грамматика": (
        "Грамматика языка (описание для print):\n\n"
        "G = (V_N, V_T, P, S)\n"
        "V_N = {<Print>, <ArgList>, <Arg>, <Kwargs>, <SepParam>, <EndParam>, <String>, <Ident>, <Number>}\n"
        "V_T = {print, '(', ')', ',', '=', sep, end, string, num, id}\n"
        "S = <Print>\n\n"
        "Правила вывода (P):\n"
        "1. <Print> ::= print '(' <ArgList> ')'\n"
        "2. <ArgList> ::= <Arg> { ',' <Arg> } [ ',' <Kwargs> ] | <Kwargs>\n"
        "3. <Arg> ::= <String> | <Number> | <Ident>\n"
        "4. <Kwargs> ::= <SepParam> [ ',' <EndParam> ] | <EndParam> [ ',' <SepParam> ]\n"
        "5. <SepParam> ::= sep '=' <String>\n"
        "6. <EndParam> ::= end '=' <String>"
    ),
    "Классификация грамматики": (
        "Классификация грамматики по Хомскому:\n\n"
        "Грамматика является контекстно-свободной (тип 2 по иерархии Хомского), так как все правила "
        "вывода имеют вид A -> alpha, где A — нетерминальный символ, а alpha — цепочка терминальных "
        "и нетерминальных символов."
    ),
    "Метод анализа": (
        "Метод анализа:\n\n"
        "Используется метод рекурсивного спуска (нисходящий синтаксический анализ) "
        "совместно с лексическим сканером для токенизации входной строки и построения "
        "таблицы ошибок с нейтрализацией по методу Айронса."
    ),
    "Тестовый пример": (
        '# Пример кода для проверки анализатора print()\n'
        'x = 100\n'
        'y = 200\n'
        'print("Результат:", x + y, sep=" - ")\n'
        'print(a, b, 2, g())\n'
        'print("Ошибка: незакрытая строка)\n'
        'print("Ошибка скобок", x\n'
        'print("Ошибка параметров", sep=123)\n'
    ),
    "Список литературы": (
        "Список литературы:\n\n"
        "1. Овчинников В. А. Методы трансляции и верификации. — М.: МГТУ им. Баумана, 2020.\n"
        "2. Ахо А., Лам М., Сети Р., Ульман Д. Компиляторы: принципы, технологии и инструменты. — М.: Вильямс, 2008.\n"
        "3. Лутц М. Изучаем Python, 5-е издание. — СПб.: Символ-Плюс, 2017."
    ),
    "Исходный код программы": (
        "Исходный код программы распределен по двум модулям:\n"
        "• main.py — графический интерфейс на Tkinter, редактор с нумерацией строк и таблицей результатов.\n"
        "• parser_core.py — синтаксический анализатор вызовов print() и справочные материалы."
    )
}

HELP_TEXT = (
    "Руководство пользователя (Справка):\n\n"
    "• Файл -> Создать/Открыть/Сохранить: управление документами.\n"
    "• Правка: стандартные операции редактирования, дублирование строки (Ctrl+D).\n"
    "• Пуск (F5): запуск синтаксического анализатора функции print().\n"
    "• Таблица результатов: двойной клик по ошибке переносит курсор на нужную строку."
)

ABOUT_TEXT = (
    "О программе:\n\n"
    "Языковой процессор: Анализатор print() для Python\n"
    "Дисциплина: Методы трансляции и верификации\n"
    "Версия: 1.0 (Tkinter)"
)