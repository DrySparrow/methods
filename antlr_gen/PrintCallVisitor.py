# Generated from PrintCall.g4 by ANTLR 4.13.2
from antlr4 import *
if "." in __name__:
    from .PrintCallParser import PrintCallParser
else:
    from PrintCallParser import PrintCallParser

# This class defines a complete generic visitor for a parse tree produced by PrintCallParser.

class PrintCallVisitor(ParseTreeVisitor):

    # Visit a parse tree produced by PrintCallParser#program.
    def visitProgram(self, ctx:PrintCallParser.ProgramContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#printCall.
    def visitPrintCall(self, ctx:PrintCallParser.PrintCallContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#argList.
    def visitArgList(self, ctx:PrintCallParser.ArgListContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#argItem.
    def visitArgItem(self, ctx:PrintCallParser.ArgItemContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#kwarg.
    def visitKwarg(self, ctx:PrintCallParser.KwargContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#expr.
    def visitExpr(self, ctx:PrintCallParser.ExprContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#primary.
    def visitPrimary(self, ctx:PrintCallParser.PrimaryContext):
        return self.visitChildren(ctx)


    # Visit a parse tree produced by PrintCallParser#callArgs.
    def visitCallArgs(self, ctx:PrintCallParser.CallArgsContext):
        return self.visitChildren(ctx)



del PrintCallParser