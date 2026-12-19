# Generated from PrintCall.g4 by ANTLR 4.13.2
# encoding: utf-8
from antlr4 import *
from io import StringIO
import sys
if sys.version_info[1] > 5:
	from typing import TextIO
else:
	from typing.io import TextIO

def serializedATN():
    return [
        4,1,12,87,2,0,7,0,2,1,7,1,2,2,7,2,2,3,7,3,2,4,7,4,2,5,7,5,2,6,7,
        6,2,7,7,7,1,0,5,0,18,8,0,10,0,12,0,21,9,0,1,0,1,0,1,1,1,1,1,1,3,
        1,28,8,1,1,1,1,1,1,2,1,2,1,2,5,2,35,8,2,10,2,12,2,38,9,2,1,2,3,2,
        41,8,2,1,3,1,3,3,3,45,8,3,1,4,1,4,1,4,1,4,1,5,1,5,1,5,5,5,54,8,5,
        10,5,12,5,57,9,5,1,6,1,6,1,6,1,6,1,6,3,6,64,8,6,1,6,3,6,67,8,6,1,
        6,1,6,3,6,71,8,6,1,6,3,6,74,8,6,1,7,1,7,1,7,5,7,79,8,7,10,7,12,7,
        82,9,7,1,7,3,7,85,8,7,1,7,0,0,8,0,2,4,6,8,10,12,14,0,1,1,0,5,6,92,
        0,19,1,0,0,0,2,24,1,0,0,0,4,31,1,0,0,0,6,44,1,0,0,0,8,46,1,0,0,0,
        10,50,1,0,0,0,12,73,1,0,0,0,14,75,1,0,0,0,16,18,3,2,1,0,17,16,1,
        0,0,0,18,21,1,0,0,0,19,17,1,0,0,0,19,20,1,0,0,0,20,22,1,0,0,0,21,
        19,1,0,0,0,22,23,5,0,0,1,23,1,1,0,0,0,24,25,5,1,0,0,25,27,5,2,0,
        0,26,28,3,4,2,0,27,26,1,0,0,0,27,28,1,0,0,0,28,29,1,0,0,0,29,30,
        5,3,0,0,30,3,1,0,0,0,31,36,3,6,3,0,32,33,5,4,0,0,33,35,3,6,3,0,34,
        32,1,0,0,0,35,38,1,0,0,0,36,34,1,0,0,0,36,37,1,0,0,0,37,40,1,0,0,
        0,38,36,1,0,0,0,39,41,5,4,0,0,40,39,1,0,0,0,40,41,1,0,0,0,41,5,1,
        0,0,0,42,45,3,8,4,0,43,45,3,10,5,0,44,42,1,0,0,0,44,43,1,0,0,0,45,
        7,1,0,0,0,46,47,7,0,0,0,47,48,5,7,0,0,48,49,5,8,0,0,49,9,1,0,0,0,
        50,55,3,12,6,0,51,52,5,11,0,0,52,54,3,12,6,0,53,51,1,0,0,0,54,57,
        1,0,0,0,55,53,1,0,0,0,55,56,1,0,0,0,56,11,1,0,0,0,57,55,1,0,0,0,
        58,74,5,8,0,0,59,74,5,9,0,0,60,66,5,10,0,0,61,63,5,2,0,0,62,64,3,
        14,7,0,63,62,1,0,0,0,63,64,1,0,0,0,64,65,1,0,0,0,65,67,5,3,0,0,66,
        61,1,0,0,0,66,67,1,0,0,0,67,74,1,0,0,0,68,70,5,2,0,0,69,71,3,10,
        5,0,70,69,1,0,0,0,70,71,1,0,0,0,71,72,1,0,0,0,72,74,5,3,0,0,73,58,
        1,0,0,0,73,59,1,0,0,0,73,60,1,0,0,0,73,68,1,0,0,0,74,13,1,0,0,0,
        75,80,3,10,5,0,76,77,5,4,0,0,77,79,3,10,5,0,78,76,1,0,0,0,79,82,
        1,0,0,0,80,78,1,0,0,0,80,81,1,0,0,0,81,84,1,0,0,0,82,80,1,0,0,0,
        83,85,5,4,0,0,84,83,1,0,0,0,84,85,1,0,0,0,85,15,1,0,0,0,12,19,27,
        36,40,44,55,63,66,70,73,80,84
    ]

class PrintCallParser ( Parser ):

    grammarFileName = "PrintCall.g4"

    atn = ATNDeserializer().deserialize(serializedATN())

    decisionsToDFA = [ DFA(ds, i) for i, ds in enumerate(atn.decisionToState) ]

    sharedContextCache = PredictionContextCache()

    literalNames = [ "<INVALID>", "'print'", "'('", "')'", "','", "'sep'", 
                     "'end'", "'='" ]

    symbolicNames = [ "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "<INVALID>", "<INVALID>", "<INVALID>", "<INVALID>", 
                      "STRING", "NUMBER", "IDENT", "OP", "WS" ]

    RULE_program = 0
    RULE_printCall = 1
    RULE_argList = 2
    RULE_argItem = 3
    RULE_kwarg = 4
    RULE_expr = 5
    RULE_primary = 6
    RULE_callArgs = 7

    ruleNames =  [ "program", "printCall", "argList", "argItem", "kwarg", 
                   "expr", "primary", "callArgs" ]

    EOF = Token.EOF
    T__0=1
    T__1=2
    T__2=3
    T__3=4
    T__4=5
    T__5=6
    T__6=7
    STRING=8
    NUMBER=9
    IDENT=10
    OP=11
    WS=12

    def __init__(self, input:TokenStream, output:TextIO = sys.stdout):
        super().__init__(input, output)
        self.checkVersion("4.13.2")
        self._interp = ParserATNSimulator(self, self.atn, self.decisionsToDFA, self.sharedContextCache)
        self._predicates = None




    class ProgramContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def EOF(self):
            return self.getToken(PrintCallParser.EOF, 0)

        def printCall(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PrintCallParser.PrintCallContext)
            else:
                return self.getTypedRuleContext(PrintCallParser.PrintCallContext,i)


        def getRuleIndex(self):
            return PrintCallParser.RULE_program

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterProgram" ):
                listener.enterProgram(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitProgram" ):
                listener.exitProgram(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitProgram" ):
                return visitor.visitProgram(self)
            else:
                return visitor.visitChildren(self)




    def program(self):

        localctx = PrintCallParser.ProgramContext(self, self._ctx, self.state)
        self.enterRule(localctx, 0, self.RULE_program)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 19
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==1:
                self.state = 16
                self.printCall()
                self.state = 21
                self._errHandler.sync(self)
                _la = self._input.LA(1)

            self.state = 22
            self.match(PrintCallParser.EOF)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrintCallContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def argList(self):
            return self.getTypedRuleContext(PrintCallParser.ArgListContext,0)


        def getRuleIndex(self):
            return PrintCallParser.RULE_printCall

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrintCall" ):
                listener.enterPrintCall(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrintCall" ):
                listener.exitPrintCall(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrintCall" ):
                return visitor.visitPrintCall(self)
            else:
                return visitor.visitChildren(self)




    def printCall(self):

        localctx = PrintCallParser.PrintCallContext(self, self._ctx, self.state)
        self.enterRule(localctx, 2, self.RULE_printCall)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 24
            self.match(PrintCallParser.T__0)
            self.state = 25
            self.match(PrintCallParser.T__1)
            self.state = 27
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1892) != 0):
                self.state = 26
                self.argList()


            self.state = 29
            self.match(PrintCallParser.T__2)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgListContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def argItem(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PrintCallParser.ArgItemContext)
            else:
                return self.getTypedRuleContext(PrintCallParser.ArgItemContext,i)


        def getRuleIndex(self):
            return PrintCallParser.RULE_argList

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgList" ):
                listener.enterArgList(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgList" ):
                listener.exitArgList(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgList" ):
                return visitor.visitArgList(self)
            else:
                return visitor.visitChildren(self)




    def argList(self):

        localctx = PrintCallParser.ArgListContext(self, self._ctx, self.state)
        self.enterRule(localctx, 4, self.RULE_argList)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 31
            self.argItem()
            self.state = 36
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,2,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 32
                    self.match(PrintCallParser.T__3)
                    self.state = 33
                    self.argItem() 
                self.state = 38
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,2,self._ctx)

            self.state = 40
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==4:
                self.state = 39
                self.match(PrintCallParser.T__3)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ArgItemContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def kwarg(self):
            return self.getTypedRuleContext(PrintCallParser.KwargContext,0)


        def expr(self):
            return self.getTypedRuleContext(PrintCallParser.ExprContext,0)


        def getRuleIndex(self):
            return PrintCallParser.RULE_argItem

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterArgItem" ):
                listener.enterArgItem(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitArgItem" ):
                listener.exitArgItem(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitArgItem" ):
                return visitor.visitArgItem(self)
            else:
                return visitor.visitChildren(self)




    def argItem(self):

        localctx = PrintCallParser.ArgItemContext(self, self._ctx, self.state)
        self.enterRule(localctx, 6, self.RULE_argItem)
        try:
            self.state = 44
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [5, 6]:
                self.enterOuterAlt(localctx, 1)
                self.state = 42
                self.kwarg()
                pass
            elif token in [2, 8, 9, 10]:
                self.enterOuterAlt(localctx, 2)
                self.state = 43
                self.expr()
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class KwargContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(PrintCallParser.STRING, 0)

        def getRuleIndex(self):
            return PrintCallParser.RULE_kwarg

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterKwarg" ):
                listener.enterKwarg(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitKwarg" ):
                listener.exitKwarg(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitKwarg" ):
                return visitor.visitKwarg(self)
            else:
                return visitor.visitChildren(self)




    def kwarg(self):

        localctx = PrintCallParser.KwargContext(self, self._ctx, self.state)
        self.enterRule(localctx, 8, self.RULE_kwarg)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 46
            _la = self._input.LA(1)
            if not(_la==5 or _la==6):
                self._errHandler.recoverInline(self)
            else:
                self._errHandler.reportMatch(self)
                self.consume()
            self.state = 47
            self.match(PrintCallParser.T__6)
            self.state = 48
            self.match(PrintCallParser.STRING)
        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class ExprContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def primary(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PrintCallParser.PrimaryContext)
            else:
                return self.getTypedRuleContext(PrintCallParser.PrimaryContext,i)


        def OP(self, i:int=None):
            if i is None:
                return self.getTokens(PrintCallParser.OP)
            else:
                return self.getToken(PrintCallParser.OP, i)

        def getRuleIndex(self):
            return PrintCallParser.RULE_expr

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterExpr" ):
                listener.enterExpr(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitExpr" ):
                listener.exitExpr(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitExpr" ):
                return visitor.visitExpr(self)
            else:
                return visitor.visitChildren(self)




    def expr(self):

        localctx = PrintCallParser.ExprContext(self, self._ctx, self.state)
        self.enterRule(localctx, 10, self.RULE_expr)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 50
            self.primary()
            self.state = 55
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            while _la==11:
                self.state = 51
                self.match(PrintCallParser.OP)
                self.state = 52
                self.primary()
                self.state = 57
                self._errHandler.sync(self)
                _la = self._input.LA(1)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class PrimaryContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def STRING(self):
            return self.getToken(PrintCallParser.STRING, 0)

        def NUMBER(self):
            return self.getToken(PrintCallParser.NUMBER, 0)

        def IDENT(self):
            return self.getToken(PrintCallParser.IDENT, 0)

        def callArgs(self):
            return self.getTypedRuleContext(PrintCallParser.CallArgsContext,0)


        def expr(self):
            return self.getTypedRuleContext(PrintCallParser.ExprContext,0)


        def getRuleIndex(self):
            return PrintCallParser.RULE_primary

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterPrimary" ):
                listener.enterPrimary(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitPrimary" ):
                listener.exitPrimary(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitPrimary" ):
                return visitor.visitPrimary(self)
            else:
                return visitor.visitChildren(self)




    def primary(self):

        localctx = PrintCallParser.PrimaryContext(self, self._ctx, self.state)
        self.enterRule(localctx, 12, self.RULE_primary)
        self._la = 0 # Token type
        try:
            self.state = 73
            self._errHandler.sync(self)
            token = self._input.LA(1)
            if token in [8]:
                self.enterOuterAlt(localctx, 1)
                self.state = 58
                self.match(PrintCallParser.STRING)
                pass
            elif token in [9]:
                self.enterOuterAlt(localctx, 2)
                self.state = 59
                self.match(PrintCallParser.NUMBER)
                pass
            elif token in [10]:
                self.enterOuterAlt(localctx, 3)
                self.state = 60
                self.match(PrintCallParser.IDENT)
                self.state = 66
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if _la==2:
                    self.state = 61
                    self.match(PrintCallParser.T__1)
                    self.state = 63
                    self._errHandler.sync(self)
                    _la = self._input.LA(1)
                    if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1796) != 0):
                        self.state = 62
                        self.callArgs()


                    self.state = 65
                    self.match(PrintCallParser.T__2)


                pass
            elif token in [2]:
                self.enterOuterAlt(localctx, 4)
                self.state = 68
                self.match(PrintCallParser.T__1)
                self.state = 70
                self._errHandler.sync(self)
                _la = self._input.LA(1)
                if (((_la) & ~0x3f) == 0 and ((1 << _la) & 1796) != 0):
                    self.state = 69
                    self.expr()


                self.state = 72
                self.match(PrintCallParser.T__2)
                pass
            else:
                raise NoViableAltException(self)

        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx


    class CallArgsContext(ParserRuleContext):
        __slots__ = 'parser'

        def __init__(self, parser, parent:ParserRuleContext=None, invokingState:int=-1):
            super().__init__(parent, invokingState)
            self.parser = parser

        def expr(self, i:int=None):
            if i is None:
                return self.getTypedRuleContexts(PrintCallParser.ExprContext)
            else:
                return self.getTypedRuleContext(PrintCallParser.ExprContext,i)


        def getRuleIndex(self):
            return PrintCallParser.RULE_callArgs

        def enterRule(self, listener:ParseTreeListener):
            if hasattr( listener, "enterCallArgs" ):
                listener.enterCallArgs(self)

        def exitRule(self, listener:ParseTreeListener):
            if hasattr( listener, "exitCallArgs" ):
                listener.exitCallArgs(self)

        def accept(self, visitor:ParseTreeVisitor):
            if hasattr( visitor, "visitCallArgs" ):
                return visitor.visitCallArgs(self)
            else:
                return visitor.visitChildren(self)




    def callArgs(self):

        localctx = PrintCallParser.CallArgsContext(self, self._ctx, self.state)
        self.enterRule(localctx, 14, self.RULE_callArgs)
        self._la = 0 # Token type
        try:
            self.enterOuterAlt(localctx, 1)
            self.state = 75
            self.expr()
            self.state = 80
            self._errHandler.sync(self)
            _alt = self._interp.adaptivePredict(self._input,10,self._ctx)
            while _alt!=2 and _alt!=ATN.INVALID_ALT_NUMBER:
                if _alt==1:
                    self.state = 76
                    self.match(PrintCallParser.T__3)
                    self.state = 77
                    self.expr() 
                self.state = 82
                self._errHandler.sync(self)
                _alt = self._interp.adaptivePredict(self._input,10,self._ctx)

            self.state = 84
            self._errHandler.sync(self)
            _la = self._input.LA(1)
            if _la==4:
                self.state = 83
                self.match(PrintCallParser.T__3)


        except RecognitionException as re:
            localctx.exception = re
            self._errHandler.reportError(self, re)
            self._errHandler.recover(self, re)
        finally:
            self.exitRule()
        return localctx





