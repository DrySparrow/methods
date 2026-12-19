# Generated from PrintCall.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PrintCallParser import PrintCallParser
else:
    from PrintCallParser import PrintCallParser

# This class defines a complete listener for a parse tree produced by PrintCallParser.
class PrintCallListener(ParseTreeListener):

    # Enter a parse tree produced by PrintCallParser#program.
    def enterProgram(self, ctx:PrintCallParser.ProgramContext):
        pass

    # Exit a parse tree produced by PrintCallParser#program.
    def exitProgram(self, ctx:PrintCallParser.ProgramContext):
        pass


    # Enter a parse tree produced by PrintCallParser#printCall.
    def enterPrintCall(self, ctx:PrintCallParser.PrintCallContext):
        pass

    # Exit a parse tree produced by PrintCallParser#printCall.
    def exitPrintCall(self, ctx:PrintCallParser.PrintCallContext):
        pass


    # Enter a parse tree produced by PrintCallParser#argList.
    def enterArgList(self, ctx:PrintCallParser.ArgListContext):
        pass

    # Exit a parse tree produced by PrintCallParser#argList.
    def exitArgList(self, ctx:PrintCallParser.ArgListContext):
        pass


    # Enter a parse tree produced by PrintCallParser#argItem.
    def enterArgItem(self, ctx:PrintCallParser.ArgItemContext):
        pass

    # Exit a parse tree produced by PrintCallParser#argItem.
    def exitArgItem(self, ctx:PrintCallParser.ArgItemContext):
        pass


    # Enter a parse tree produced by PrintCallParser#kwarg.
    def enterKwarg(self, ctx:PrintCallParser.KwargContext):
        pass

    # Exit a parse tree produced by PrintCallParser#kwarg.
    def exitKwarg(self, ctx:PrintCallParser.KwargContext):
        pass


    # Enter a parse tree produced by PrintCallParser#expr.
    def enterExpr(self, ctx:PrintCallParser.ExprContext):
        pass

    # Exit a parse tree produced by PrintCallParser#expr.
    def exitExpr(self, ctx:PrintCallParser.ExprContext):
        pass


    # Enter a parse tree produced by PrintCallParser#primary.
    def enterPrimary(self, ctx:PrintCallParser.PrimaryContext):
        pass

    # Exit a parse tree produced by PrintCallParser#primary.
    def exitPrimary(self, ctx:PrintCallParser.PrimaryContext):
        pass


    # Enter a parse tree produced by PrintCallParser#callArgs.
    def enterCallArgs(self, ctx:PrintCallParser.CallArgsContext):
        pass

    # Exit a parse tree produced by PrintCallParser#callArgs.
    def exitCallArgs(self, ctx:PrintCallParser.CallArgsContext):
        pass



del PrintCallParser