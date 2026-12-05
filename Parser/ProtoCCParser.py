# $ANTLR 3.5.3 ProtoCC.g 2026-12-05 14:51:33

import sys
from antlr3 import *

from antlr3.tree import *




# for convenience in actions
HIDDEN = BaseRecognizer.HIDDEN

# token types
EOF=-1
T__111=111
T__112=112
T__113=113
T__114=114
T__115=115
T__116=116
T__117=117
T__118=118
T__119=119
T__120=120
T__121=121
T__122=122
T__123=123
T__124=124
T__125=125
T__126=126
T__127=127
T__128=128
T__129=129
T__130=130
T__131=131
T__132=132
T__133=133
T__134=134
T__135=135
T__136=136
T__137=137
T__138=138
T__139=139
T__140=140
T__141=141
T__142=142
T__143=143
T__144=144
T__145=145
T__146=146
T__147=147
T__148=148
T__149=149
ACCESS=4
ACCESS_=5
ARCH=6
ARCH_=7
ARRAY=8
ARRAY_=9
ASSIGN_=10
AWAIT=11
AWAIT_=12
BCAST_=13
BOOL=14
BOOLID=15
BOOL_=16
BREAK=17
BREAK_=18
CACHE=19
CACHE_=20
CBRACE=21
CCBRACE=22
CEBRACE=23
COMMA=24
COMMENT=25
COND_=26
CONSTANT=27
CONSTANT_=28
DATA=29
DATA_=30
DATA_RULE_=31
DDOT=32
DIR=33
DIR_=34
DOT=35
ELEMENT_=36
ELSE=37
ENDIFELSE_=38
ENDIF_=39
ENDPROC_=40
ENDWHEN_=41
EQUALSIGN=42
EVENT_=43
EVENT_ACK_=44
EVICT=45
FIFO=46
FIFO_=47
GUARD_=48
ID=49
ID_=50
IF=51
IFELSE_=52
IF_=53
INITSTATE_=54
INITVAL_=55
INT=56
INTID=57
INT_=58
LABEL_MESSAGE_=59
LABEL_STATE_=60
LINE_COMMENT=61
LOCAL_RULE_=62
MACHN_=63
MCAST_=64
MEM=65
MEM_=66
MINUS=67
MSG=68
MSGCSTR_=69
MSG_=70
MULT=71
NCOND_=72
NEG=73
NETWORK=74
NETWORK_=75
NEXT=76
NEXT_=77
NID=78
OBJSET_=79
OBRACE=80
OCBRACE=81
OEBRACE=82
PLUS=83
POLICY_=84
POLICY_COH_=85
POLICY_DATA_=86
POLICY_OP_=87
POLICY_POST_ACTION_=88
POLICY_PRE_ACTION_=89
POL_FILE_=90
PROC=91
PROC_=92
RANGE_=93
RULE_=94
SEMICOLON=95
SEND_=96
SET=97
SETFUNC_=98
SET_=99
STABLE=100
STABLE_=101
STALL=102
STALL_=103
STATE=104
TRANS_=105
UNDEF=106
UNDEF_=107
WHEN=108
WHEN_=109
WS=110

# token names
tokenNamesMap = {
    0: "<invalid>", 1: "<EOR>", 2: "<DOWN>", 3: "<UP>",
    -1: "EOF", 111: "T__111", 112: "T__112", 113: "T__113", 114: "T__114", 
    115: "T__115", 116: "T__116", 117: "T__117", 118: "T__118", 119: "T__119", 
    120: "T__120", 121: "T__121", 122: "T__122", 123: "T__123", 124: "T__124", 
    125: "T__125", 126: "T__126", 127: "T__127", 128: "T__128", 129: "T__129", 
    130: "T__130", 131: "T__131", 132: "T__132", 133: "T__133", 134: "T__134", 
    135: "T__135", 136: "T__136", 137: "T__137", 138: "T__138", 139: "T__139", 
    140: "T__140", 141: "T__141", 142: "T__142", 143: "T__143", 144: "T__144", 
    145: "T__145", 146: "T__146", 147: "T__147", 148: "T__148", 149: "T__149", 
    4: "ACCESS", 5: "ACCESS_", 6: "ARCH", 7: "ARCH_", 8: "ARRAY", 9: "ARRAY_", 
    10: "ASSIGN_", 11: "AWAIT", 12: "AWAIT_", 13: "BCAST_", 14: "BOOL", 
    15: "BOOLID", 16: "BOOL_", 17: "BREAK", 18: "BREAK_", 19: "CACHE", 20: "CACHE_", 
    21: "CBRACE", 22: "CCBRACE", 23: "CEBRACE", 24: "COMMA", 25: "COMMENT", 
    26: "COND_", 27: "CONSTANT", 28: "CONSTANT_", 29: "DATA", 30: "DATA_", 
    31: "DATA_RULE_", 32: "DDOT", 33: "DIR", 34: "DIR_", 35: "DOT", 36: "ELEMENT_", 
    37: "ELSE", 38: "ENDIFELSE_", 39: "ENDIF_", 40: "ENDPROC_", 41: "ENDWHEN_", 
    42: "EQUALSIGN", 43: "EVENT_", 44: "EVENT_ACK_", 45: "EVICT", 46: "FIFO", 
    47: "FIFO_", 48: "GUARD_", 49: "ID", 50: "ID_", 51: "IF", 52: "IFELSE_", 
    53: "IF_", 54: "INITSTATE_", 55: "INITVAL_", 56: "INT", 57: "INTID", 
    58: "INT_", 59: "LABEL_MESSAGE_", 60: "LABEL_STATE_", 61: "LINE_COMMENT", 
    62: "LOCAL_RULE_", 63: "MACHN_", 64: "MCAST_", 65: "MEM", 66: "MEM_", 
    67: "MINUS", 68: "MSG", 69: "MSGCSTR_", 70: "MSG_", 71: "MULT", 72: "NCOND_", 
    73: "NEG", 74: "NETWORK", 75: "NETWORK_", 76: "NEXT", 77: "NEXT_", 78: "NID", 
    79: "OBJSET_", 80: "OBRACE", 81: "OCBRACE", 82: "OEBRACE", 83: "PLUS", 
    84: "POLICY_", 85: "POLICY_COH_", 86: "POLICY_DATA_", 87: "POLICY_OP_", 
    88: "POLICY_POST_ACTION_", 89: "POLICY_PRE_ACTION_", 90: "POL_FILE_", 
    91: "PROC", 92: "PROC_", 93: "RANGE_", 94: "RULE_", 95: "SEMICOLON", 
    96: "SEND_", 97: "SET", 98: "SETFUNC_", 99: "SET_", 100: "STABLE", 101: "STABLE_", 
    102: "STALL", 103: "STALL_", 104: "STATE", 105: "TRANS_", 106: "UNDEF", 
    107: "UNDEF_", 108: "WHEN", 109: "WHEN_", 110: "WS"
}
Token.registerTokenNamesMap(tokenNamesMap)

# token names
tokenNames = [
    "<invalid>", "<EOR>", "<DOWN>", "<UP>",
    "ACCESS", "ACCESS_", "ARCH", "ARCH_", "ARRAY", "ARRAY_", "ASSIGN_", 
    "AWAIT", "AWAIT_", "BCAST_", "BOOL", "BOOLID", "BOOL_", "BREAK", "BREAK_", 
    "CACHE", "CACHE_", "CBRACE", "CCBRACE", "CEBRACE", "COMMA", "COMMENT", 
    "COND_", "CONSTANT", "CONSTANT_", "DATA", "DATA_", "DATA_RULE_", "DDOT", 
    "DIR", "DIR_", "DOT", "ELEMENT_", "ELSE", "ENDIFELSE_", "ENDIF_", "ENDPROC_", 
    "ENDWHEN_", "EQUALSIGN", "EVENT_", "EVENT_ACK_", "EVICT", "FIFO", "FIFO_", 
    "GUARD_", "ID", "ID_", "IF", "IFELSE_", "IF_", "INITSTATE_", "INITVAL_", 
    "INT", "INTID", "INT_", "LABEL_MESSAGE_", "LABEL_STATE_", "LINE_COMMENT", 
    "LOCAL_RULE_", "MACHN_", "MCAST_", "MEM", "MEM_", "MINUS", "MSG", "MSGCSTR_", 
    "MSG_", "MULT", "NCOND_", "NEG", "NETWORK", "NETWORK_", "NEXT", "NEXT_", 
    "NID", "OBJSET_", "OBRACE", "OCBRACE", "OEBRACE", "PLUS", "POLICY_", 
    "POLICY_COH_", "POLICY_DATA_", "POLICY_OP_", "POLICY_POST_ACTION_", 
    "POLICY_PRE_ACTION_", "POL_FILE_", "PROC", "PROC_", "RANGE_", "RULE_", 
    "SEMICOLON", "SEND_", "SET", "SETFUNC_", "SET_", "STABLE", "STABLE_", 
    "STALL", "STALL_", "STATE", "TRANS_", "UNDEF", "UNDEF_", "WHEN", "WHEN_", 
    "WS", "'!='", "'&'", "'<'", "'<='", "'=='", "'>'", "'>='", "'Bcast'", 
    "'Clean'", "'Dirty'", "'Event'", "'Local'", "'Mcast'", "'NP'", "'None'", 
    "'Ordered'", "'P'", "'Policy'", "'Rd'", "'RdWr'", "'Rule'", "'Send'", 
    "'Unordered'", "'Wr'", "'_'", "'add'", "'bcast'", "'clear'", "'coh'", 
    "'contains'", "'count'", "'del'", "'mcast'", "'nco'", "'post'", "'pre'", 
    "'send'", "'smallest'", "'|'"
]



class ProtoCCParser(Parser):
    grammarFileName = "ProtoCC.g"
    api_version = 1
    tokenNames = tokenNames

    def __init__(self, input, state=None, *args, **kwargs):
        if state is None:
            state = RecognizerSharedState()

        super().__init__(input, state, *args, **kwargs)




        self.delegates = []

        self._adaptor = None
        self.adaptor = CommonTreeAdaptor()



    def getTreeAdaptor(self):
        return self._adaptor

    def setTreeAdaptor(self, adaptor):
        self._adaptor = adaptor

    adaptor = property(getTreeAdaptor, setTreeAdaptor)


    class send_function_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "send_function"
    # ProtoCC.g:142:1: send_function : ( 'send' | 'Send' );
    def send_function(self, ):
        retval = self.send_function_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set1 = None

        set1_tree = None

        try:
            try:
                # ProtoCC.g:143:2: ( 'send' | 'Send' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set1 = self.input.LT(1)

                if self.input.LA(1) in {132, 147}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set1))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "send_function"


    class mcast_function_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "mcast_function"
    # ProtoCC.g:147:1: mcast_function : ( 'mcast' | 'Mcast' );
    def mcast_function(self, ):
        retval = self.mcast_function_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set2 = None

        set2_tree = None

        try:
            try:
                # ProtoCC.g:148:2: ( 'mcast' | 'Mcast' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set2 = self.input.LT(1)

                if self.input.LA(1) in {123, 143}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set2))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "mcast_function"


    class bcast_function_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "bcast_function"
    # ProtoCC.g:152:1: bcast_function : ( 'bcast' | 'Bcast' );
    def bcast_function(self, ):
        retval = self.bcast_function_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set3 = None

        set3_tree = None

        try:
            try:
                # ProtoCC.g:153:2: ( 'bcast' | 'Bcast' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set3 = self.input.LT(1)

                if self.input.LA(1) in {118, 137}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set3))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "bcast_function"


    class internal_event_function_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "internal_event_function"
    # ProtoCC.g:157:1: internal_event_function : 'Event' ;
    def internal_event_function(self, ):
        retval = self.internal_event_function_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal4 = None

        string_literal4_tree = None

        try:
            try:
                # ProtoCC.g:158:2: ( 'Event' )
                # ProtoCC.g:158:4: 'Event'
                pass 
                root_0 = self._adaptor.nil()


                string_literal4 = self.match(self.input, 121, self.FOLLOW_121_in_internal_event_function757)
                string_literal4_tree = self._adaptor.createWithPayload(string_literal4)
                self._adaptor.addChild(root_0, string_literal4_tree)





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "internal_event_function"


    class set_function_types_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_function_types"
    # ProtoCC.g:161:1: set_function_types : ( 'add' | 'count' | 'contains' | 'del' | 'clear' | 'smallest' );
    def set_function_types(self, ):
        retval = self.set_function_types_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set5 = None

        set5_tree = None

        try:
            try:
                # ProtoCC.g:162:2: ( 'add' | 'count' | 'contains' | 'del' | 'clear' | 'smallest' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set5 = self.input.LT(1)

                if self.input.LA(1) in {136, 138, 140, 141, 142, 148}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set5))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_function_types"


    class relational_operator_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "relational_operator"
    # ProtoCC.g:170:1: relational_operator : ( '==' | '!=' | '<=' | '>=' | '<' | '>' );
    def relational_operator(self, ):
        retval = self.relational_operator_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set6 = None

        set6_tree = None

        try:
            try:
                # ProtoCC.g:171:2: ( '==' | '!=' | '<=' | '>=' | '<' | '>' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set6 = self.input.LT(1)

                if (113 <= self.input.LA(1) <= 117) or self.input.LA(1) in {111}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set6))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "relational_operator"


    class combinatorial_operator_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "combinatorial_operator"
    # ProtoCC.g:179:1: combinatorial_operator : ( '&' | '|' );
    def combinatorial_operator(self, ):
        retval = self.combinatorial_operator_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set7 = None

        set7_tree = None

        try:
            try:
                # ProtoCC.g:180:5: ( '&' | '|' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set7 = self.input.LT(1)

                if self.input.LA(1) in {112, 149}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set7))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "combinatorial_operator"


    class document_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "document"
    # ProtoCC.g:210:1: document : ( ( const_decl | init_hw | arch_block | expressions )* | policy_file );
    def document(self, ):
        retval = self.document_return()
        retval.start = self.input.LT(1)


        root_0 = None

        const_decl8 = None
        init_hw9 = None
        arch_block10 = None
        expressions11 = None
        policy_file12 = None


        try:
            try:
                # ProtoCC.g:211:2: ( ( const_decl | init_hw | arch_block | expressions )* | policy_file )
                alt2 = 2
                LA2_0 = self.input.LA(1)

                if (LA2_0 in {EOF, ACCESS, ARCH, CACHE, CONSTANT, DIR, ID, IF, MEM, MSG, NETWORK, STALL, STATE, UNDEF, 121}) :
                    alt2 = 1
                elif (LA2_0 == 128) :
                    alt2 = 2
                else:
                    nvae = NoViableAltException("", 2, 0, self.input)

                    raise nvae


                if alt2 == 1:
                    # ProtoCC.g:211:4: ( const_decl | init_hw | arch_block | expressions )*
                    pass 
                    root_0 = self._adaptor.nil()


                    # ProtoCC.g:211:4: ( const_decl | init_hw | arch_block | expressions )*
                    while True: #loop1
                        alt1 = 5
                        LA1 = self.input.LA(1)
                        if LA1 in {CONSTANT}:
                            alt1 = 1
                        elif LA1 in {CACHE, DIR, MEM, MSG, NETWORK}:
                            alt1 = 2
                        elif LA1 in {ARCH}:
                            alt1 = 3
                        elif LA1 in {ACCESS, ID, IF, STALL, STATE, UNDEF, 121}:
                            alt1 = 4

                        if alt1 == 1:
                            # ProtoCC.g:211:5: const_decl
                            pass 
                            self._state.following.append(self.FOLLOW_const_decl_in_document1085)
                            const_decl8 = self.const_decl()

                            self._state.following.pop()
                            self._adaptor.addChild(root_0, const_decl8.tree)



                        elif alt1 == 2:
                            # ProtoCC.g:211:18: init_hw
                            pass 
                            self._state.following.append(self.FOLLOW_init_hw_in_document1089)
                            init_hw9 = self.init_hw()

                            self._state.following.pop()
                            self._adaptor.addChild(root_0, init_hw9.tree)



                        elif alt1 == 3:
                            # ProtoCC.g:211:28: arch_block
                            pass 
                            self._state.following.append(self.FOLLOW_arch_block_in_document1093)
                            arch_block10 = self.arch_block()

                            self._state.following.pop()
                            self._adaptor.addChild(root_0, arch_block10.tree)



                        elif alt1 == 4:
                            # ProtoCC.g:211:41: expressions
                            pass 
                            self._state.following.append(self.FOLLOW_expressions_in_document1097)
                            expressions11 = self.expressions()

                            self._state.following.pop()
                            self._adaptor.addChild(root_0, expressions11.tree)



                        else:
                            break #loop1



                elif alt2 == 2:
                    # ProtoCC.g:212:4: policy_file
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_policy_file_in_document1105)
                    policy_file12 = self.policy_file()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, policy_file12.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "document"


    class declarations_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "declarations"
    # ProtoCC.g:216:1: declarations : ( int_decl | bool_decl | state_decl | data_decl | id_decl );
    def declarations(self, ):
        retval = self.declarations_return()
        retval.start = self.input.LT(1)


        root_0 = None

        int_decl13 = None
        bool_decl14 = None
        state_decl15 = None
        data_decl16 = None
        id_decl17 = None


        try:
            try:
                # ProtoCC.g:216:14: ( int_decl | bool_decl | state_decl | data_decl | id_decl )
                alt3 = 5
                LA3 = self.input.LA(1)
                if LA3 in {INTID}:
                    alt3 = 1
                elif LA3 in {BOOLID}:
                    alt3 = 2
                elif LA3 in {STATE}:
                    alt3 = 3
                elif LA3 in {DATA}:
                    alt3 = 4
                elif LA3 in {NID, SET}:
                    alt3 = 5
                else:
                    nvae = NoViableAltException("", 3, 0, self.input)

                    raise nvae


                if alt3 == 1:
                    # ProtoCC.g:216:16: int_decl
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_int_decl_in_declarations1116)
                    int_decl13 = self.int_decl()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, int_decl13.tree)



                elif alt3 == 2:
                    # ProtoCC.g:216:27: bool_decl
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_bool_decl_in_declarations1120)
                    bool_decl14 = self.bool_decl()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, bool_decl14.tree)



                elif alt3 == 3:
                    # ProtoCC.g:216:39: state_decl
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_state_decl_in_declarations1124)
                    state_decl15 = self.state_decl()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, state_decl15.tree)



                elif alt3 == 4:
                    # ProtoCC.g:216:52: data_decl
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_data_decl_in_declarations1128)
                    data_decl16 = self.data_decl()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, data_decl16.tree)



                elif alt3 == 5:
                    # ProtoCC.g:216:64: id_decl
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_id_decl_in_declarations1132)
                    id_decl17 = self.id_decl()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, id_decl17.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "declarations"


    class const_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "const_decl"
    # ProtoCC.g:218:5: const_decl : CONSTANT ID INT -> ^( CONSTANT_ ID INT ) ;
    def const_decl(self, ):
        retval = self.const_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        CONSTANT18 = None
        ID19 = None
        INT20 = None

        CONSTANT18_tree = None
        ID19_tree = None
        INT20_tree = None
        stream_CONSTANT = RewriteRuleTokenStream(self._adaptor, "token CONSTANT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_INT = RewriteRuleTokenStream(self._adaptor, "token INT")

        try:
            try:
                # ProtoCC.g:218:16: ( CONSTANT ID INT -> ^( CONSTANT_ ID INT ) )
                # ProtoCC.g:218:18: CONSTANT ID INT
                pass 
                CONSTANT18 = self.match(self.input, CONSTANT, self.FOLLOW_CONSTANT_in_const_decl1144) 
                stream_CONSTANT.add(CONSTANT18)


                ID19 = self.match(self.input, ID, self.FOLLOW_ID_in_const_decl1146) 
                stream_ID.add(ID19)


                INT20 = self.match(self.input, INT, self.FOLLOW_INT_in_const_decl1148) 
                stream_INT.add(INT20)


                # AST Rewrite
                # elements: ID, INT
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 218:34: -> ^( CONSTANT_ ID INT )
                # ProtoCC.g:218:37: ^( CONSTANT_ ID INT )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(CONSTANT_, "CONSTANT_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_INT.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "const_decl"


    class int_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "int_decl"
    # ProtoCC.g:220:5: int_decl : INTID range ID ( EQUALSIGN INT )* SEMICOLON -> ^( INT_ ID range ( ^( INITVAL_ INT ) )* ) ;
    def int_decl(self, ):
        retval = self.int_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        INTID21 = None
        ID23 = None
        EQUALSIGN24 = None
        INT25 = None
        SEMICOLON26 = None
        range22 = None

        INTID21_tree = None
        ID23_tree = None
        EQUALSIGN24_tree = None
        INT25_tree = None
        SEMICOLON26_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_INTID = RewriteRuleTokenStream(self._adaptor, "token INTID")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_INT = RewriteRuleTokenStream(self._adaptor, "token INT")
        stream_range = RewriteRuleSubtreeStream(self._adaptor, "rule range")
        try:
            try:
                # ProtoCC.g:220:14: ( INTID range ID ( EQUALSIGN INT )* SEMICOLON -> ^( INT_ ID range ( ^( INITVAL_ INT ) )* ) )
                # ProtoCC.g:220:16: INTID range ID ( EQUALSIGN INT )* SEMICOLON
                pass 
                INTID21 = self.match(self.input, INTID, self.FOLLOW_INTID_in_int_decl1170) 
                stream_INTID.add(INTID21)


                self._state.following.append(self.FOLLOW_range_in_int_decl1172)
                range22 = self.range()

                self._state.following.pop()
                stream_range.add(range22.tree)


                ID23 = self.match(self.input, ID, self.FOLLOW_ID_in_int_decl1174) 
                stream_ID.add(ID23)


                # ProtoCC.g:220:31: ( EQUALSIGN INT )*
                while True: #loop4
                    alt4 = 2
                    LA4_0 = self.input.LA(1)

                    if (LA4_0 == EQUALSIGN) :
                        alt4 = 1


                    if alt4 == 1:
                        # ProtoCC.g:220:32: EQUALSIGN INT
                        pass 
                        EQUALSIGN24 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_int_decl1177) 
                        stream_EQUALSIGN.add(EQUALSIGN24)


                        INT25 = self.match(self.input, INT, self.FOLLOW_INT_in_int_decl1179) 
                        stream_INT.add(INT25)



                    else:
                        break #loop4


                SEMICOLON26 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_int_decl1183) 
                stream_SEMICOLON.add(SEMICOLON26)


                # AST Rewrite
                # elements: ID, range, INT
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 220:58: -> ^( INT_ ID range ( ^( INITVAL_ INT ) )* )
                # ProtoCC.g:220:61: ^( INT_ ID range ( ^( INITVAL_ INT ) )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(INT_, "INT_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, stream_range.nextTree())

                # ProtoCC.g:220:77: ( ^( INITVAL_ INT ) )*
                while stream_INT.hasNext():
                    # ProtoCC.g:220:77: ^( INITVAL_ INT )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(INITVAL_, "INITVAL_")
                    , root_2)

                    self._adaptor.addChild(root_2, 
                    stream_INT.nextNode()
                    )

                    self._adaptor.addChild(root_1, root_2)


                stream_INT.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "int_decl"


    class bool_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "bool_decl"
    # ProtoCC.g:221:5: bool_decl : BOOLID ID ( EQUALSIGN BOOL )* SEMICOLON -> ^( BOOL_ ID ( ^( INITVAL_ BOOL ) )* ) ;
    def bool_decl(self, ):
        retval = self.bool_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        BOOLID27 = None
        ID28 = None
        EQUALSIGN29 = None
        BOOL30 = None
        SEMICOLON31 = None

        BOOLID27_tree = None
        ID28_tree = None
        EQUALSIGN29_tree = None
        BOOL30_tree = None
        SEMICOLON31_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_BOOL = RewriteRuleTokenStream(self._adaptor, "token BOOL")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_BOOLID = RewriteRuleTokenStream(self._adaptor, "token BOOLID")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")

        try:
            try:
                # ProtoCC.g:221:15: ( BOOLID ID ( EQUALSIGN BOOL )* SEMICOLON -> ^( BOOL_ ID ( ^( INITVAL_ BOOL ) )* ) )
                # ProtoCC.g:221:17: BOOLID ID ( EQUALSIGN BOOL )* SEMICOLON
                pass 
                BOOLID27 = self.match(self.input, BOOLID, self.FOLLOW_BOOLID_in_bool_decl1211) 
                stream_BOOLID.add(BOOLID27)


                ID28 = self.match(self.input, ID, self.FOLLOW_ID_in_bool_decl1213) 
                stream_ID.add(ID28)


                # ProtoCC.g:221:27: ( EQUALSIGN BOOL )*
                while True: #loop5
                    alt5 = 2
                    LA5_0 = self.input.LA(1)

                    if (LA5_0 == EQUALSIGN) :
                        alt5 = 1


                    if alt5 == 1:
                        # ProtoCC.g:221:28: EQUALSIGN BOOL
                        pass 
                        EQUALSIGN29 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_bool_decl1216) 
                        stream_EQUALSIGN.add(EQUALSIGN29)


                        BOOL30 = self.match(self.input, BOOL, self.FOLLOW_BOOL_in_bool_decl1218) 
                        stream_BOOL.add(BOOL30)



                    else:
                        break #loop5


                SEMICOLON31 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_bool_decl1222) 
                stream_SEMICOLON.add(SEMICOLON31)


                # AST Rewrite
                # elements: ID, BOOL
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 221:55: -> ^( BOOL_ ID ( ^( INITVAL_ BOOL ) )* )
                # ProtoCC.g:221:58: ^( BOOL_ ID ( ^( INITVAL_ BOOL ) )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(BOOL_, "BOOL_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:221:69: ( ^( INITVAL_ BOOL ) )*
                while stream_BOOL.hasNext():
                    # ProtoCC.g:221:69: ^( INITVAL_ BOOL )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(INITVAL_, "INITVAL_")
                    , root_2)

                    self._adaptor.addChild(root_2, 
                    stream_BOOL.nextNode()
                    )

                    self._adaptor.addChild(root_1, root_2)


                stream_BOOL.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "bool_decl"


    class state_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "state_decl"
    # ProtoCC.g:223:5: state_decl : STATE ID SEMICOLON -> ^( INITSTATE_ ID ) ;
    def state_decl(self, ):
        retval = self.state_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        STATE32 = None
        ID33 = None
        SEMICOLON34 = None

        STATE32_tree = None
        ID33_tree = None
        SEMICOLON34_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_STATE = RewriteRuleTokenStream(self._adaptor, "token STATE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")

        try:
            try:
                # ProtoCC.g:223:16: ( STATE ID SEMICOLON -> ^( INITSTATE_ ID ) )
                # ProtoCC.g:223:18: STATE ID SEMICOLON
                pass 
                STATE32 = self.match(self.input, STATE, self.FOLLOW_STATE_in_state_decl1249) 
                stream_STATE.add(STATE32)


                ID33 = self.match(self.input, ID, self.FOLLOW_ID_in_state_decl1251) 
                stream_ID.add(ID33)


                SEMICOLON34 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_state_decl1253) 
                stream_SEMICOLON.add(SEMICOLON34)


                # AST Rewrite
                # elements: ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 223:37: -> ^( INITSTATE_ ID )
                # ProtoCC.g:223:40: ^( INITSTATE_ ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(INITSTATE_, "INITSTATE_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "state_decl"


    class data_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "data_decl"
    # ProtoCC.g:224:5: data_decl : DATA ID SEMICOLON -> ^( DATA_ ID ) ;
    def data_decl(self, ):
        retval = self.data_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        DATA35 = None
        ID36 = None
        SEMICOLON37 = None

        DATA35_tree = None
        ID36_tree = None
        SEMICOLON37_tree = None
        stream_DATA = RewriteRuleTokenStream(self._adaptor, "token DATA")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")

        try:
            try:
                # ProtoCC.g:224:15: ( DATA ID SEMICOLON -> ^( DATA_ ID ) )
                # ProtoCC.g:224:17: DATA ID SEMICOLON
                pass 
                DATA35 = self.match(self.input, DATA, self.FOLLOW_DATA_in_data_decl1272) 
                stream_DATA.add(DATA35)


                ID36 = self.match(self.input, ID, self.FOLLOW_ID_in_data_decl1274) 
                stream_ID.add(ID36)


                SEMICOLON37 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_data_decl1276) 
                stream_SEMICOLON.add(SEMICOLON37)


                # AST Rewrite
                # elements: ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 224:35: -> ^( DATA_ ID )
                # ProtoCC.g:224:38: ^( DATA_ ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(DATA_, "DATA_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "data_decl"


    class id_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "id_decl"
    # ProtoCC.g:225:5: id_decl : ( set_decl )* NID ID ( EQUALSIGN ( set_decl )* ID )* SEMICOLON -> ^( ID_ ID ( set_decl )* ( ^( INITVAL_ ( set_decl )* ID ) )* ) ;
    def id_decl(self, ):
        retval = self.id_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        NID39 = None
        ID40 = None
        EQUALSIGN41 = None
        ID43 = None
        SEMICOLON44 = None
        set_decl38 = None
        set_decl42 = None

        NID39_tree = None
        ID40_tree = None
        EQUALSIGN41_tree = None
        ID43_tree = None
        SEMICOLON44_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_NID = RewriteRuleTokenStream(self._adaptor, "token NID")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_set_decl = RewriteRuleSubtreeStream(self._adaptor, "rule set_decl")
        try:
            try:
                # ProtoCC.g:225:13: ( ( set_decl )* NID ID ( EQUALSIGN ( set_decl )* ID )* SEMICOLON -> ^( ID_ ID ( set_decl )* ( ^( INITVAL_ ( set_decl )* ID ) )* ) )
                # ProtoCC.g:225:15: ( set_decl )* NID ID ( EQUALSIGN ( set_decl )* ID )* SEMICOLON
                pass 
                # ProtoCC.g:225:15: ( set_decl )*
                while True: #loop6
                    alt6 = 2
                    LA6_0 = self.input.LA(1)

                    if (LA6_0 == SET) :
                        alt6 = 1


                    if alt6 == 1:
                        # ProtoCC.g:225:15: set_decl
                        pass 
                        self._state.following.append(self.FOLLOW_set_decl_in_id_decl1295)
                        set_decl38 = self.set_decl()

                        self._state.following.pop()
                        stream_set_decl.add(set_decl38.tree)



                    else:
                        break #loop6


                NID39 = self.match(self.input, NID, self.FOLLOW_NID_in_id_decl1298) 
                stream_NID.add(NID39)


                ID40 = self.match(self.input, ID, self.FOLLOW_ID_in_id_decl1300) 
                stream_ID.add(ID40)


                # ProtoCC.g:225:32: ( EQUALSIGN ( set_decl )* ID )*
                while True: #loop8
                    alt8 = 2
                    LA8_0 = self.input.LA(1)

                    if (LA8_0 == EQUALSIGN) :
                        alt8 = 1


                    if alt8 == 1:
                        # ProtoCC.g:225:33: EQUALSIGN ( set_decl )* ID
                        pass 
                        EQUALSIGN41 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_id_decl1303) 
                        stream_EQUALSIGN.add(EQUALSIGN41)


                        # ProtoCC.g:225:43: ( set_decl )*
                        while True: #loop7
                            alt7 = 2
                            LA7_0 = self.input.LA(1)

                            if (LA7_0 == SET) :
                                alt7 = 1


                            if alt7 == 1:
                                # ProtoCC.g:225:43: set_decl
                                pass 
                                self._state.following.append(self.FOLLOW_set_decl_in_id_decl1305)
                                set_decl42 = self.set_decl()

                                self._state.following.pop()
                                stream_set_decl.add(set_decl42.tree)



                            else:
                                break #loop7


                        ID43 = self.match(self.input, ID, self.FOLLOW_ID_in_id_decl1308) 
                        stream_ID.add(ID43)



                    else:
                        break #loop8


                SEMICOLON44 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_id_decl1312) 
                stream_SEMICOLON.add(SEMICOLON44)


                # AST Rewrite
                # elements: set_decl, set_decl, ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 225:68: -> ^( ID_ ID ( set_decl )* ( ^( INITVAL_ ( set_decl )* ID ) )* )
                # ProtoCC.g:225:71: ^( ID_ ID ( set_decl )* ( ^( INITVAL_ ( set_decl )* ID ) )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ID_, "ID_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:225:80: ( set_decl )*
                while stream_set_decl.hasNext():
                    self._adaptor.addChild(root_1, stream_set_decl.nextTree())


                stream_set_decl.reset();

                # ProtoCC.g:225:90: ( ^( INITVAL_ ( set_decl )* ID ) )*
                while stream_ID.hasNext():
                    # ProtoCC.g:225:90: ^( INITVAL_ ( set_decl )* ID )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(INITVAL_, "INITVAL_")
                    , root_2)

                    # ProtoCC.g:225:101: ( set_decl )*
                    while stream_set_decl.hasNext():
                        self._adaptor.addChild(root_2, stream_set_decl.nextTree())


                    stream_set_decl.reset();

                    self._adaptor.addChild(root_2, 
                    stream_ID.nextNode()
                    )

                    self._adaptor.addChild(root_1, root_2)


                stream_ID.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "id_decl"


    class set_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_decl"
    # ProtoCC.g:227:9: set_decl : SET OEBRACE val_range CEBRACE -> ^( SET_ val_range ) ;
    def set_decl(self, ):
        retval = self.set_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        SET45 = None
        OEBRACE46 = None
        CEBRACE48 = None
        val_range47 = None

        SET45_tree = None
        OEBRACE46_tree = None
        CEBRACE48_tree = None
        stream_SET = RewriteRuleTokenStream(self._adaptor, "token SET")
        stream_CEBRACE = RewriteRuleTokenStream(self._adaptor, "token CEBRACE")
        stream_OEBRACE = RewriteRuleTokenStream(self._adaptor, "token OEBRACE")
        stream_val_range = RewriteRuleSubtreeStream(self._adaptor, "rule val_range")
        try:
            try:
                # ProtoCC.g:227:18: ( SET OEBRACE val_range CEBRACE -> ^( SET_ val_range ) )
                # ProtoCC.g:227:20: SET OEBRACE val_range CEBRACE
                pass 
                SET45 = self.match(self.input, SET, self.FOLLOW_SET_in_set_decl1349) 
                stream_SET.add(SET45)


                OEBRACE46 = self.match(self.input, OEBRACE, self.FOLLOW_OEBRACE_in_set_decl1351) 
                stream_OEBRACE.add(OEBRACE46)


                self._state.following.append(self.FOLLOW_val_range_in_set_decl1353)
                val_range47 = self.val_range()

                self._state.following.pop()
                stream_val_range.add(val_range47.tree)


                CEBRACE48 = self.match(self.input, CEBRACE, self.FOLLOW_CEBRACE_in_set_decl1355) 
                stream_CEBRACE.add(CEBRACE48)


                # AST Rewrite
                # elements: val_range
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 227:50: -> ^( SET_ val_range )
                # ProtoCC.g:227:53: ^( SET_ val_range )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(SET_, "SET_")
                , root_1)

                self._adaptor.addChild(root_1, stream_val_range.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_decl"


    class range_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "range"
    # ProtoCC.g:228:9: range : OEBRACE val_range DOT DOT val_range CEBRACE -> ^( RANGE_ OEBRACE val_range DOT DOT val_range CEBRACE ) ;
    def range(self, ):
        retval = self.range_return()
        retval.start = self.input.LT(1)


        root_0 = None

        OEBRACE49 = None
        DOT51 = None
        DOT52 = None
        CEBRACE54 = None
        val_range50 = None
        val_range53 = None

        OEBRACE49_tree = None
        DOT51_tree = None
        DOT52_tree = None
        CEBRACE54_tree = None
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_CEBRACE = RewriteRuleTokenStream(self._adaptor, "token CEBRACE")
        stream_OEBRACE = RewriteRuleTokenStream(self._adaptor, "token OEBRACE")
        stream_val_range = RewriteRuleSubtreeStream(self._adaptor, "rule val_range")
        try:
            try:
                # ProtoCC.g:228:15: ( OEBRACE val_range DOT DOT val_range CEBRACE -> ^( RANGE_ OEBRACE val_range DOT DOT val_range CEBRACE ) )
                # ProtoCC.g:228:17: OEBRACE val_range DOT DOT val_range CEBRACE
                pass 
                OEBRACE49 = self.match(self.input, OEBRACE, self.FOLLOW_OEBRACE_in_range1378) 
                stream_OEBRACE.add(OEBRACE49)


                self._state.following.append(self.FOLLOW_val_range_in_range1380)
                val_range50 = self.val_range()

                self._state.following.pop()
                stream_val_range.add(val_range50.tree)


                DOT51 = self.match(self.input, DOT, self.FOLLOW_DOT_in_range1382) 
                stream_DOT.add(DOT51)


                DOT52 = self.match(self.input, DOT, self.FOLLOW_DOT_in_range1384) 
                stream_DOT.add(DOT52)


                self._state.following.append(self.FOLLOW_val_range_in_range1386)
                val_range53 = self.val_range()

                self._state.following.pop()
                stream_val_range.add(val_range53.tree)


                CEBRACE54 = self.match(self.input, CEBRACE, self.FOLLOW_CEBRACE_in_range1388) 
                stream_CEBRACE.add(CEBRACE54)


                # AST Rewrite
                # elements: OEBRACE, DOT, val_range, val_range, DOT, CEBRACE
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 228:61: -> ^( RANGE_ OEBRACE val_range DOT DOT val_range CEBRACE )
                # ProtoCC.g:228:64: ^( RANGE_ OEBRACE val_range DOT DOT val_range CEBRACE )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(RANGE_, "RANGE_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_OEBRACE.nextNode()
                )

                self._adaptor.addChild(root_1, stream_val_range.nextTree())

                self._adaptor.addChild(root_1, 
                stream_DOT.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_DOT.nextNode()
                )

                self._adaptor.addChild(root_1, stream_val_range.nextTree())

                self._adaptor.addChild(root_1, 
                stream_CEBRACE.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "range"


    class val_range_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "val_range"
    # ProtoCC.g:229:9: val_range : ( INT | ID );
    def val_range(self, ):
        retval = self.val_range_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set55 = None

        set55_tree = None

        try:
            try:
                # ProtoCC.g:229:19: ( INT | ID )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set55 = self.input.LT(1)

                if self.input.LA(1) in {ID, INT}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set55))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "val_range"


    class array_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "array_decl"
    # ProtoCC.g:231:5: array_decl : ARRAY range ;
    def array_decl(self, ):
        retval = self.array_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ARRAY56 = None
        range57 = None

        ARRAY56_tree = None

        try:
            try:
                # ProtoCC.g:231:16: ( ARRAY range )
                # ProtoCC.g:231:18: ARRAY range
                pass 
                root_0 = self._adaptor.nil()


                ARRAY56 = self.match(self.input, ARRAY, self.FOLLOW_ARRAY_in_array_decl1437)
                ARRAY56_tree = self._adaptor.createWithPayload(ARRAY56)
                self._adaptor.addChild(root_0, ARRAY56_tree)



                self._state.following.append(self.FOLLOW_range_in_array_decl1439)
                range57 = self.range()

                self._state.following.pop()
                self._adaptor.addChild(root_0, range57.tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "array_decl"


    class fifo_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "fifo_decl"
    # ProtoCC.g:232:5: fifo_decl : FIFO range ;
    def fifo_decl(self, ):
        retval = self.fifo_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        FIFO58 = None
        range59 = None

        FIFO58_tree = None

        try:
            try:
                # ProtoCC.g:232:14: ( FIFO range )
                # ProtoCC.g:232:16: FIFO range
                pass 
                root_0 = self._adaptor.nil()


                FIFO58 = self.match(self.input, FIFO, self.FOLLOW_FIFO_in_fifo_decl1449)
                FIFO58_tree = self._adaptor.createWithPayload(FIFO58)
                self._adaptor.addChild(root_0, FIFO58_tree)



                self._state.following.append(self.FOLLOW_range_in_fifo_decl1451)
                range59 = self.range()

                self._state.following.pop()
                self._adaptor.addChild(root_0, range59.tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "fifo_decl"


    class init_hw_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "init_hw"
    # ProtoCC.g:235:1: init_hw : ( network_block | machines | message_block );
    def init_hw(self, ):
        retval = self.init_hw_return()
        retval.start = self.input.LT(1)


        root_0 = None

        network_block60 = None
        machines61 = None
        message_block62 = None


        try:
            try:
                # ProtoCC.g:235:9: ( network_block | machines | message_block )
                alt9 = 3
                LA9 = self.input.LA(1)
                if LA9 in {NETWORK}:
                    alt9 = 1
                elif LA9 in {CACHE, DIR, MEM}:
                    alt9 = 2
                elif LA9 in {MSG}:
                    alt9 = 3
                else:
                    nvae = NoViableAltException("", 9, 0, self.input)

                    raise nvae


                if alt9 == 1:
                    # ProtoCC.g:235:11: network_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_block_in_init_hw1461)
                    network_block60 = self.network_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_block60.tree)



                elif alt9 == 2:
                    # ProtoCC.g:235:27: machines
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_machines_in_init_hw1465)
                    machines61 = self.machines()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, machines61.tree)



                elif alt9 == 3:
                    # ProtoCC.g:235:38: message_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_message_block_in_init_hw1469)
                    message_block62 = self.message_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, message_block62.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "init_hw"


    class object_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "object_block"
    # ProtoCC.g:236:5: object_block : object_expr SEMICOLON -> object_expr ;
    def object_block(self, ):
        retval = self.object_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        SEMICOLON64 = None
        object_expr63 = None

        SEMICOLON64_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_object_expr = RewriteRuleSubtreeStream(self._adaptor, "rule object_expr")
        try:
            try:
                # ProtoCC.g:236:18: ( object_expr SEMICOLON -> object_expr )
                # ProtoCC.g:236:20: object_expr SEMICOLON
                pass 
                self._state.following.append(self.FOLLOW_object_expr_in_object_block1480)
                object_expr63 = self.object_expr()

                self._state.following.pop()
                stream_object_expr.add(object_expr63.tree)


                SEMICOLON64 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_object_block1482) 
                stream_SEMICOLON.add(SEMICOLON64)


                # AST Rewrite
                # elements: object_expr
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 236:42: -> object_expr
                self._adaptor.addChild(root_0, stream_object_expr.nextTree())




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "object_block"


    class object_expr_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "object_expr"
    # ProtoCC.g:237:5: object_expr : ( object_id | object_func );
    def object_expr(self, ):
        retval = self.object_expr_return()
        retval.start = self.input.LT(1)


        root_0 = None

        object_id65 = None
        object_func66 = None


        try:
            try:
                # ProtoCC.g:237:17: ( object_id | object_func )
                alt10 = 2
                LA10_0 = self.input.LA(1)

                if (LA10_0 == ID) :
                    LA10_1 = self.input.LA(2)

                    if (LA10_1 == DOT) :
                        alt10 = 2
                    elif ((111 <= LA10_1 <= 117) or LA10_1 in {BOOL, CBRACE, COMMA, ID, INT, MINUS, MULT, NID, OCBRACE, PLUS, SEMICOLON, 149}) :
                        alt10 = 1
                    else:
                        nvae = NoViableAltException("", 10, 1, self.input)

                        raise nvae


                else:
                    nvae = NoViableAltException("", 10, 0, self.input)

                    raise nvae


                if alt10 == 1:
                    # ProtoCC.g:237:19: object_id
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_id_in_object_expr1497)
                    object_id65 = self.object_id()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_id65.tree)



                elif alt10 == 2:
                    # ProtoCC.g:237:31: object_func
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_func_in_object_expr1501)
                    object_func66 = self.object_func()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_func66.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "object_expr"


    class object_id_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "object_id"
    # ProtoCC.g:238:5: object_id : ID -> ^( ID ) ;
    def object_id(self, ):
        retval = self.object_id_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID67 = None

        ID67_tree = None
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")

        try:
            try:
                # ProtoCC.g:238:14: ( ID -> ^( ID ) )
                # ProtoCC.g:238:17: ID
                pass 
                ID67 = self.match(self.input, ID, self.FOLLOW_ID_in_object_id1512) 
                stream_ID.add(ID67)


                # AST Rewrite
                # elements: ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 238:20: -> ^( ID )
                # ProtoCC.g:238:23: ^( ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                stream_ID.nextNode()
                , root_1)

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "object_id"


    class object_func_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "object_func"
    # ProtoCC.g:239:5: object_func : ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* -> ^( ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* ) ;
    def object_func(self, ):
        retval = self.object_func_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID68 = None
        DOT69 = None
        OBRACE71 = None
        COMMA73 = None
        CBRACE75 = None
        object_idres70 = None
        object_expr72 = None
        object_expr74 = None

        ID68_tree = None
        DOT69_tree = None
        OBRACE71_tree = None
        COMMA73_tree = None
        CBRACE75_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_object_idres = RewriteRuleSubtreeStream(self._adaptor, "rule object_idres")
        stream_object_expr = RewriteRuleSubtreeStream(self._adaptor, "rule object_expr")
        try:
            try:
                # ProtoCC.g:239:17: ( ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* -> ^( ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* ) )
                # ProtoCC.g:239:19: ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )*
                pass 
                ID68 = self.match(self.input, ID, self.FOLLOW_ID_in_object_func1529) 
                stream_ID.add(ID68)


                DOT69 = self.match(self.input, DOT, self.FOLLOW_DOT_in_object_func1531) 
                stream_DOT.add(DOT69)


                self._state.following.append(self.FOLLOW_object_idres_in_object_func1533)
                object_idres70 = self.object_idres()

                self._state.following.pop()
                stream_object_idres.add(object_idres70.tree)


                # ProtoCC.g:239:39: ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )*
                while True: #loop13
                    alt13 = 2
                    LA13_0 = self.input.LA(1)

                    if (LA13_0 == OBRACE) :
                        alt13 = 1


                    if alt13 == 1:
                        # ProtoCC.g:239:40: OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE
                        pass 
                        OBRACE71 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_object_func1536) 
                        stream_OBRACE.add(OBRACE71)


                        # ProtoCC.g:239:47: ( object_expr )*
                        while True: #loop11
                            alt11 = 2
                            LA11_0 = self.input.LA(1)

                            if (LA11_0 == ID) :
                                alt11 = 1


                            if alt11 == 1:
                                # ProtoCC.g:239:47: object_expr
                                pass 
                                self._state.following.append(self.FOLLOW_object_expr_in_object_func1538)
                                object_expr72 = self.object_expr()

                                self._state.following.pop()
                                stream_object_expr.add(object_expr72.tree)



                            else:
                                break #loop11


                        # ProtoCC.g:239:60: ( COMMA object_expr )*
                        while True: #loop12
                            alt12 = 2
                            LA12_0 = self.input.LA(1)

                            if (LA12_0 == COMMA) :
                                alt12 = 1


                            if alt12 == 1:
                                # ProtoCC.g:239:61: COMMA object_expr
                                pass 
                                COMMA73 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_object_func1542) 
                                stream_COMMA.add(COMMA73)


                                self._state.following.append(self.FOLLOW_object_expr_in_object_func1544)
                                object_expr74 = self.object_expr()

                                self._state.following.pop()
                                stream_object_expr.add(object_expr74.tree)



                            else:
                                break #loop12


                        CBRACE75 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_object_func1548) 
                        stream_CBRACE.add(CBRACE75)



                    else:
                        break #loop13


                # AST Rewrite
                # elements: ID, object_expr, object_expr, DOT, OBRACE, COMMA, object_idres, CBRACE
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 239:90: -> ^( ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* )
                # ProtoCC.g:240:9: ^( ID DOT object_idres ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                stream_ID.nextNode()
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_DOT.nextNode()
                )

                self._adaptor.addChild(root_1, stream_object_idres.nextTree())

                # ProtoCC.g:240:31: ( OBRACE ( object_expr )* ( COMMA object_expr )* CBRACE )*
                while stream_OBRACE.hasNext() or stream_CBRACE.hasNext():
                    self._adaptor.addChild(root_1, 
                    stream_OBRACE.nextNode()
                    )

                    # ProtoCC.g:240:39: ( object_expr )*
                    while stream_object_expr.hasNext():
                        self._adaptor.addChild(root_1, stream_object_expr.nextTree())


                    stream_object_expr.reset();

                    # ProtoCC.g:240:52: ( COMMA object_expr )*
                    while stream_object_expr.hasNext() or stream_COMMA.hasNext():
                        self._adaptor.addChild(root_1, 
                        stream_COMMA.nextNode()
                        )

                        self._adaptor.addChild(root_1, stream_object_expr.nextTree())


                    stream_object_expr.reset();
                    stream_COMMA.reset();

                    self._adaptor.addChild(root_1, 
                    stream_CBRACE.nextNode()
                    )


                stream_OBRACE.reset();
                stream_CBRACE.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "object_func"


    class object_idres_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "object_idres"
    # ProtoCC.g:241:5: object_idres : ( ID | NID );
    def object_idres(self, ):
        retval = self.object_idres_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set76 = None

        set76_tree = None

        try:
            try:
                # ProtoCC.g:241:17: ( ID | NID )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set76 = self.input.LT(1)

                if self.input.LA(1) in {ID, NID}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set76))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "object_idres"


    class machines_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "machines"
    # ProtoCC.g:244:5: machines : ( cache_block | dir_block | mem_block );
    def machines(self, ):
        retval = self.machines_return()
        retval.start = self.input.LT(1)


        root_0 = None

        cache_block77 = None
        dir_block78 = None
        mem_block79 = None


        try:
            try:
                # ProtoCC.g:244:14: ( cache_block | dir_block | mem_block )
                alt14 = 3
                LA14 = self.input.LA(1)
                if LA14 in {CACHE}:
                    alt14 = 1
                elif LA14 in {DIR}:
                    alt14 = 2
                elif LA14 in {MEM}:
                    alt14 = 3
                else:
                    nvae = NoViableAltException("", 14, 0, self.input)

                    raise nvae


                if alt14 == 1:
                    # ProtoCC.g:244:16: cache_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_cache_block_in_machines1617)
                    cache_block77 = self.cache_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, cache_block77.tree)



                elif alt14 == 2:
                    # ProtoCC.g:244:30: dir_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_dir_block_in_machines1621)
                    dir_block78 = self.dir_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, dir_block78.tree)



                elif alt14 == 3:
                    # ProtoCC.g:244:42: mem_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_mem_block_in_machines1625)
                    mem_block79 = self.mem_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, mem_block79.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "machines"


    class cache_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cache_block"
    # ProtoCC.g:245:9: cache_block : CACHE OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( CACHE_ ID ( objset_decl )* ( declarations )* ) ;
    def cache_block(self, ):
        retval = self.cache_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        CACHE80 = None
        OCBRACE81 = None
        CCBRACE83 = None
        ID85 = None
        SEMICOLON86 = None
        declarations82 = None
        objset_decl84 = None

        CACHE80_tree = None
        OCBRACE81_tree = None
        CCBRACE83_tree = None
        ID85_tree = None
        SEMICOLON86_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CACHE = RewriteRuleTokenStream(self._adaptor, "token CACHE")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_objset_decl = RewriteRuleSubtreeStream(self._adaptor, "rule objset_decl")
        stream_declarations = RewriteRuleSubtreeStream(self._adaptor, "rule declarations")
        try:
            try:
                # ProtoCC.g:245:21: ( CACHE OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( CACHE_ ID ( objset_decl )* ( declarations )* ) )
                # ProtoCC.g:245:23: CACHE OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON
                pass 
                CACHE80 = self.match(self.input, CACHE, self.FOLLOW_CACHE_in_cache_block1640) 
                stream_CACHE.add(CACHE80)


                OCBRACE81 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_cache_block1642) 
                stream_OCBRACE.add(OCBRACE81)


                # ProtoCC.g:245:37: ( declarations )*
                while True: #loop15
                    alt15 = 2
                    LA15_0 = self.input.LA(1)

                    if (LA15_0 in {BOOLID, DATA, INTID, NID, SET, STATE}) :
                        alt15 = 1


                    if alt15 == 1:
                        # ProtoCC.g:245:37: declarations
                        pass 
                        self._state.following.append(self.FOLLOW_declarations_in_cache_block1644)
                        declarations82 = self.declarations()

                        self._state.following.pop()
                        stream_declarations.add(declarations82.tree)



                    else:
                        break #loop15


                CCBRACE83 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_cache_block1647) 
                stream_CCBRACE.add(CCBRACE83)


                # ProtoCC.g:245:59: ( objset_decl )*
                while True: #loop16
                    alt16 = 2
                    LA16_0 = self.input.LA(1)

                    if (LA16_0 == SET) :
                        alt16 = 1


                    if alt16 == 1:
                        # ProtoCC.g:245:59: objset_decl
                        pass 
                        self._state.following.append(self.FOLLOW_objset_decl_in_cache_block1649)
                        objset_decl84 = self.objset_decl()

                        self._state.following.pop()
                        stream_objset_decl.add(objset_decl84.tree)



                    else:
                        break #loop16


                ID85 = self.match(self.input, ID, self.FOLLOW_ID_in_cache_block1652) 
                stream_ID.add(ID85)


                SEMICOLON86 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_cache_block1654) 
                stream_SEMICOLON.add(SEMICOLON86)


                # AST Rewrite
                # elements: ID, objset_decl, declarations
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 245:85: -> ^( CACHE_ ID ( objset_decl )* ( declarations )* )
                # ProtoCC.g:246:13: ^( CACHE_ ID ( objset_decl )* ( declarations )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(CACHE_, "CACHE_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:246:25: ( objset_decl )*
                while stream_objset_decl.hasNext():
                    self._adaptor.addChild(root_1, stream_objset_decl.nextTree())


                stream_objset_decl.reset();

                # ProtoCC.g:246:38: ( declarations )*
                while stream_declarations.hasNext():
                    self._adaptor.addChild(root_1, stream_declarations.nextTree())


                stream_declarations.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cache_block"


    class dir_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "dir_block"
    # ProtoCC.g:247:9: dir_block : DIR OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( DIR_ ID ( objset_decl )* ( declarations )* ) ;
    def dir_block(self, ):
        retval = self.dir_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        DIR87 = None
        OCBRACE88 = None
        CCBRACE90 = None
        ID92 = None
        SEMICOLON93 = None
        declarations89 = None
        objset_decl91 = None

        DIR87_tree = None
        OCBRACE88_tree = None
        CCBRACE90_tree = None
        ID92_tree = None
        SEMICOLON93_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_DIR = RewriteRuleTokenStream(self._adaptor, "token DIR")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_objset_decl = RewriteRuleSubtreeStream(self._adaptor, "rule objset_decl")
        stream_declarations = RewriteRuleSubtreeStream(self._adaptor, "rule declarations")
        try:
            try:
                # ProtoCC.g:247:19: ( DIR OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( DIR_ ID ( objset_decl )* ( declarations )* ) )
                # ProtoCC.g:247:21: DIR OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON
                pass 
                DIR87 = self.match(self.input, DIR, self.FOLLOW_DIR_in_dir_block1695) 
                stream_DIR.add(DIR87)


                OCBRACE88 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_dir_block1697) 
                stream_OCBRACE.add(OCBRACE88)


                # ProtoCC.g:247:33: ( declarations )*
                while True: #loop17
                    alt17 = 2
                    LA17_0 = self.input.LA(1)

                    if (LA17_0 in {BOOLID, DATA, INTID, NID, SET, STATE}) :
                        alt17 = 1


                    if alt17 == 1:
                        # ProtoCC.g:247:33: declarations
                        pass 
                        self._state.following.append(self.FOLLOW_declarations_in_dir_block1699)
                        declarations89 = self.declarations()

                        self._state.following.pop()
                        stream_declarations.add(declarations89.tree)



                    else:
                        break #loop17


                CCBRACE90 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_dir_block1702) 
                stream_CCBRACE.add(CCBRACE90)


                # ProtoCC.g:247:55: ( objset_decl )*
                while True: #loop18
                    alt18 = 2
                    LA18_0 = self.input.LA(1)

                    if (LA18_0 == SET) :
                        alt18 = 1


                    if alt18 == 1:
                        # ProtoCC.g:247:55: objset_decl
                        pass 
                        self._state.following.append(self.FOLLOW_objset_decl_in_dir_block1704)
                        objset_decl91 = self.objset_decl()

                        self._state.following.pop()
                        stream_objset_decl.add(objset_decl91.tree)



                    else:
                        break #loop18


                ID92 = self.match(self.input, ID, self.FOLLOW_ID_in_dir_block1707) 
                stream_ID.add(ID92)


                SEMICOLON93 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_dir_block1709) 
                stream_SEMICOLON.add(SEMICOLON93)


                # AST Rewrite
                # elements: objset_decl, declarations, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 247:81: -> ^( DIR_ ID ( objset_decl )* ( declarations )* )
                # ProtoCC.g:248:13: ^( DIR_ ID ( objset_decl )* ( declarations )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(DIR_, "DIR_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:248:23: ( objset_decl )*
                while stream_objset_decl.hasNext():
                    self._adaptor.addChild(root_1, stream_objset_decl.nextTree())


                stream_objset_decl.reset();

                # ProtoCC.g:248:36: ( declarations )*
                while stream_declarations.hasNext():
                    self._adaptor.addChild(root_1, stream_declarations.nextTree())


                stream_declarations.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "dir_block"


    class mem_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "mem_block"
    # ProtoCC.g:249:9: mem_block : MEM OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( MEM_ ID ( objset_decl )* ( declarations )* ) ;
    def mem_block(self, ):
        retval = self.mem_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        MEM94 = None
        OCBRACE95 = None
        CCBRACE97 = None
        ID99 = None
        SEMICOLON100 = None
        declarations96 = None
        objset_decl98 = None

        MEM94_tree = None
        OCBRACE95_tree = None
        CCBRACE97_tree = None
        ID99_tree = None
        SEMICOLON100_tree = None
        stream_MEM = RewriteRuleTokenStream(self._adaptor, "token MEM")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_objset_decl = RewriteRuleSubtreeStream(self._adaptor, "rule objset_decl")
        stream_declarations = RewriteRuleSubtreeStream(self._adaptor, "rule declarations")
        try:
            try:
                # ProtoCC.g:249:19: ( MEM OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON -> ^( MEM_ ID ( objset_decl )* ( declarations )* ) )
                # ProtoCC.g:249:21: MEM OCBRACE ( declarations )* CCBRACE ( objset_decl )* ID SEMICOLON
                pass 
                MEM94 = self.match(self.input, MEM, self.FOLLOW_MEM_in_mem_block1750) 
                stream_MEM.add(MEM94)


                OCBRACE95 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_mem_block1752) 
                stream_OCBRACE.add(OCBRACE95)


                # ProtoCC.g:249:33: ( declarations )*
                while True: #loop19
                    alt19 = 2
                    LA19_0 = self.input.LA(1)

                    if (LA19_0 in {BOOLID, DATA, INTID, NID, SET, STATE}) :
                        alt19 = 1


                    if alt19 == 1:
                        # ProtoCC.g:249:33: declarations
                        pass 
                        self._state.following.append(self.FOLLOW_declarations_in_mem_block1754)
                        declarations96 = self.declarations()

                        self._state.following.pop()
                        stream_declarations.add(declarations96.tree)



                    else:
                        break #loop19


                CCBRACE97 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_mem_block1757) 
                stream_CCBRACE.add(CCBRACE97)


                # ProtoCC.g:249:55: ( objset_decl )*
                while True: #loop20
                    alt20 = 2
                    LA20_0 = self.input.LA(1)

                    if (LA20_0 == SET) :
                        alt20 = 1


                    if alt20 == 1:
                        # ProtoCC.g:249:55: objset_decl
                        pass 
                        self._state.following.append(self.FOLLOW_objset_decl_in_mem_block1759)
                        objset_decl98 = self.objset_decl()

                        self._state.following.pop()
                        stream_objset_decl.add(objset_decl98.tree)



                    else:
                        break #loop20


                ID99 = self.match(self.input, ID, self.FOLLOW_ID_in_mem_block1762) 
                stream_ID.add(ID99)


                SEMICOLON100 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_mem_block1764) 
                stream_SEMICOLON.add(SEMICOLON100)


                # AST Rewrite
                # elements: declarations, objset_decl, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 249:81: -> ^( MEM_ ID ( objset_decl )* ( declarations )* )
                # ProtoCC.g:250:13: ^( MEM_ ID ( objset_decl )* ( declarations )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(MEM_, "MEM_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:250:23: ( objset_decl )*
                while stream_objset_decl.hasNext():
                    self._adaptor.addChild(root_1, stream_objset_decl.nextTree())


                stream_objset_decl.reset();

                # ProtoCC.g:250:36: ( declarations )*
                while stream_declarations.hasNext():
                    self._adaptor.addChild(root_1, stream_declarations.nextTree())


                stream_declarations.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "mem_block"


    class objset_decl_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "objset_decl"
    # ProtoCC.g:252:9: objset_decl : SET OEBRACE val_range CEBRACE -> ^( OBJSET_ val_range ) ;
    def objset_decl(self, ):
        retval = self.objset_decl_return()
        retval.start = self.input.LT(1)


        root_0 = None

        SET101 = None
        OEBRACE102 = None
        CEBRACE104 = None
        val_range103 = None

        SET101_tree = None
        OEBRACE102_tree = None
        CEBRACE104_tree = None
        stream_SET = RewriteRuleTokenStream(self._adaptor, "token SET")
        stream_CEBRACE = RewriteRuleTokenStream(self._adaptor, "token CEBRACE")
        stream_OEBRACE = RewriteRuleTokenStream(self._adaptor, "token OEBRACE")
        stream_val_range = RewriteRuleSubtreeStream(self._adaptor, "rule val_range")
        try:
            try:
                # ProtoCC.g:252:21: ( SET OEBRACE val_range CEBRACE -> ^( OBJSET_ val_range ) )
                # ProtoCC.g:252:23: SET OEBRACE val_range CEBRACE
                pass 
                SET101 = self.match(self.input, SET, self.FOLLOW_SET_in_objset_decl1806) 
                stream_SET.add(SET101)


                OEBRACE102 = self.match(self.input, OEBRACE, self.FOLLOW_OEBRACE_in_objset_decl1808) 
                stream_OEBRACE.add(OEBRACE102)


                self._state.following.append(self.FOLLOW_val_range_in_objset_decl1810)
                val_range103 = self.val_range()

                self._state.following.pop()
                stream_val_range.add(val_range103.tree)


                CEBRACE104 = self.match(self.input, CEBRACE, self.FOLLOW_CEBRACE_in_objset_decl1812) 
                stream_CEBRACE.add(CEBRACE104)


                # AST Rewrite
                # elements: val_range
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 252:53: -> ^( OBJSET_ val_range )
                # ProtoCC.g:252:56: ^( OBJSET_ val_range )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(OBJSET_, "OBJSET_")
                , root_1)

                self._adaptor.addChild(root_1, stream_val_range.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "objset_decl"


    class network_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "network_block"
    # ProtoCC.g:255:5: network_block : NETWORK OCBRACE ( network_element )* CCBRACE SEMICOLON -> ^( NETWORK_ ( network_element )* ) ;
    def network_block(self, ):
        retval = self.network_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        NETWORK105 = None
        OCBRACE106 = None
        CCBRACE108 = None
        SEMICOLON109 = None
        network_element107 = None

        NETWORK105_tree = None
        OCBRACE106_tree = None
        CCBRACE108_tree = None
        SEMICOLON109_tree = None
        stream_NETWORK = RewriteRuleTokenStream(self._adaptor, "token NETWORK")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_network_element = RewriteRuleSubtreeStream(self._adaptor, "rule network_element")
        try:
            try:
                # ProtoCC.g:255:19: ( NETWORK OCBRACE ( network_element )* CCBRACE SEMICOLON -> ^( NETWORK_ ( network_element )* ) )
                # ProtoCC.g:255:21: NETWORK OCBRACE ( network_element )* CCBRACE SEMICOLON
                pass 
                NETWORK105 = self.match(self.input, NETWORK, self.FOLLOW_NETWORK_in_network_block1838) 
                stream_NETWORK.add(NETWORK105)


                OCBRACE106 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_network_block1840) 
                stream_OCBRACE.add(OCBRACE106)


                # ProtoCC.g:255:37: ( network_element )*
                while True: #loop21
                    alt21 = 2
                    LA21_0 = self.input.LA(1)

                    if (LA21_0 in {126, 133}) :
                        alt21 = 1


                    if alt21 == 1:
                        # ProtoCC.g:255:37: network_element
                        pass 
                        self._state.following.append(self.FOLLOW_network_element_in_network_block1842)
                        network_element107 = self.network_element()

                        self._state.following.pop()
                        stream_network_element.add(network_element107.tree)



                    else:
                        break #loop21


                CCBRACE108 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_network_block1845) 
                stream_CCBRACE.add(CCBRACE108)


                SEMICOLON109 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_network_block1847) 
                stream_SEMICOLON.add(SEMICOLON109)


                # AST Rewrite
                # elements: network_element
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 255:72: -> ^( NETWORK_ ( network_element )* )
                # ProtoCC.g:255:75: ^( NETWORK_ ( network_element )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(NETWORK_, "NETWORK_")
                , root_1)

                # ProtoCC.g:255:86: ( network_element )*
                while stream_network_element.hasNext():
                    self._adaptor.addChild(root_1, stream_network_element.nextTree())


                stream_network_element.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "network_block"


    class element_type_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "element_type"
    # ProtoCC.g:256:9: element_type : ( 'Ordered' | 'Unordered' );
    def element_type(self, ):
        retval = self.element_type_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set110 = None

        set110_tree = None

        try:
            try:
                # ProtoCC.g:256:22: ( 'Ordered' | 'Unordered' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set110 = self.input.LT(1)

                if self.input.LA(1) in {126, 133}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set110))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "element_type"


    class network_element_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "network_element"
    # ProtoCC.g:257:9: network_element : element_type ID SEMICOLON -> ^( ELEMENT_ element_type ID ) ;
    def network_element(self, ):
        retval = self.network_element_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID112 = None
        SEMICOLON113 = None
        element_type111 = None

        ID112_tree = None
        SEMICOLON113_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_element_type = RewriteRuleSubtreeStream(self._adaptor, "rule element_type")
        try:
            try:
                # ProtoCC.g:257:25: ( element_type ID SEMICOLON -> ^( ELEMENT_ element_type ID ) )
                # ProtoCC.g:257:27: element_type ID SEMICOLON
                pass 
                self._state.following.append(self.FOLLOW_element_type_in_network_element1890)
                element_type111 = self.element_type()

                self._state.following.pop()
                stream_element_type.add(element_type111.tree)


                ID112 = self.match(self.input, ID, self.FOLLOW_ID_in_network_element1892) 
                stream_ID.add(ID112)


                SEMICOLON113 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_network_element1894) 
                stream_SEMICOLON.add(SEMICOLON113)


                # AST Rewrite
                # elements: element_type, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 257:53: -> ^( ELEMENT_ element_type ID )
                # ProtoCC.g:257:56: ^( ELEMENT_ element_type ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ELEMENT_, "ELEMENT_")
                , root_1)

                self._adaptor.addChild(root_1, stream_element_type.nextTree())

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "network_element"


    class network_send_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "network_send"
    # ProtoCC.g:258:5: network_send : ID DOT send_function OBRACE ID CBRACE SEMICOLON -> ^( SEND_ ID ID ) ;
    def network_send(self, ):
        retval = self.network_send_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID114 = None
        DOT115 = None
        OBRACE117 = None
        ID118 = None
        CBRACE119 = None
        SEMICOLON120 = None
        send_function116 = None

        ID114_tree = None
        DOT115_tree = None
        OBRACE117_tree = None
        ID118_tree = None
        CBRACE119_tree = None
        SEMICOLON120_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_send_function = RewriteRuleSubtreeStream(self._adaptor, "rule send_function")
        try:
            try:
                # ProtoCC.g:258:18: ( ID DOT send_function OBRACE ID CBRACE SEMICOLON -> ^( SEND_ ID ID ) )
                # ProtoCC.g:258:20: ID DOT send_function OBRACE ID CBRACE SEMICOLON
                pass 
                ID114 = self.match(self.input, ID, self.FOLLOW_ID_in_network_send1915) 
                stream_ID.add(ID114)


                DOT115 = self.match(self.input, DOT, self.FOLLOW_DOT_in_network_send1917) 
                stream_DOT.add(DOT115)


                self._state.following.append(self.FOLLOW_send_function_in_network_send1919)
                send_function116 = self.send_function()

                self._state.following.pop()
                stream_send_function.add(send_function116.tree)


                OBRACE117 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_network_send1921) 
                stream_OBRACE.add(OBRACE117)


                ID118 = self.match(self.input, ID, self.FOLLOW_ID_in_network_send1923) 
                stream_ID.add(ID118)


                CBRACE119 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_network_send1925) 
                stream_CBRACE.add(CBRACE119)


                SEMICOLON120 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_network_send1927) 
                stream_SEMICOLON.add(SEMICOLON120)


                # AST Rewrite
                # elements: ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 258:68: -> ^( SEND_ ID ID )
                # ProtoCC.g:258:71: ^( SEND_ ID ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(SEND_, "SEND_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "network_send"


    class network_bcast_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "network_bcast"
    # ProtoCC.g:259:5: network_bcast : ID DOT bcast_function OBRACE ID CBRACE SEMICOLON -> ^( BCAST_ ID ID ) ;
    def network_bcast(self, ):
        retval = self.network_bcast_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID121 = None
        DOT122 = None
        OBRACE124 = None
        ID125 = None
        CBRACE126 = None
        SEMICOLON127 = None
        bcast_function123 = None

        ID121_tree = None
        DOT122_tree = None
        OBRACE124_tree = None
        ID125_tree = None
        CBRACE126_tree = None
        SEMICOLON127_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_bcast_function = RewriteRuleSubtreeStream(self._adaptor, "rule bcast_function")
        try:
            try:
                # ProtoCC.g:259:18: ( ID DOT bcast_function OBRACE ID CBRACE SEMICOLON -> ^( BCAST_ ID ID ) )
                # ProtoCC.g:259:20: ID DOT bcast_function OBRACE ID CBRACE SEMICOLON
                pass 
                ID121 = self.match(self.input, ID, self.FOLLOW_ID_in_network_bcast1947) 
                stream_ID.add(ID121)


                DOT122 = self.match(self.input, DOT, self.FOLLOW_DOT_in_network_bcast1949) 
                stream_DOT.add(DOT122)


                self._state.following.append(self.FOLLOW_bcast_function_in_network_bcast1951)
                bcast_function123 = self.bcast_function()

                self._state.following.pop()
                stream_bcast_function.add(bcast_function123.tree)


                OBRACE124 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_network_bcast1953) 
                stream_OBRACE.add(OBRACE124)


                ID125 = self.match(self.input, ID, self.FOLLOW_ID_in_network_bcast1955) 
                stream_ID.add(ID125)


                CBRACE126 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_network_bcast1957) 
                stream_CBRACE.add(CBRACE126)


                SEMICOLON127 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_network_bcast1959) 
                stream_SEMICOLON.add(SEMICOLON127)


                # AST Rewrite
                # elements: ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 259:69: -> ^( BCAST_ ID ID )
                # ProtoCC.g:259:72: ^( BCAST_ ID ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(BCAST_, "BCAST_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "network_bcast"


    class network_mcast_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "network_mcast"
    # ProtoCC.g:260:5: network_mcast : ID DOT mcast_function OBRACE ID COMMA ID CBRACE SEMICOLON -> ^( MCAST_ ID ID ID ) ;
    def network_mcast(self, ):
        retval = self.network_mcast_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID128 = None
        DOT129 = None
        OBRACE131 = None
        ID132 = None
        COMMA133 = None
        ID134 = None
        CBRACE135 = None
        SEMICOLON136 = None
        mcast_function130 = None

        ID128_tree = None
        DOT129_tree = None
        OBRACE131_tree = None
        ID132_tree = None
        COMMA133_tree = None
        ID134_tree = None
        CBRACE135_tree = None
        SEMICOLON136_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_mcast_function = RewriteRuleSubtreeStream(self._adaptor, "rule mcast_function")
        try:
            try:
                # ProtoCC.g:260:18: ( ID DOT mcast_function OBRACE ID COMMA ID CBRACE SEMICOLON -> ^( MCAST_ ID ID ID ) )
                # ProtoCC.g:260:20: ID DOT mcast_function OBRACE ID COMMA ID CBRACE SEMICOLON
                pass 
                ID128 = self.match(self.input, ID, self.FOLLOW_ID_in_network_mcast1979) 
                stream_ID.add(ID128)


                DOT129 = self.match(self.input, DOT, self.FOLLOW_DOT_in_network_mcast1981) 
                stream_DOT.add(DOT129)


                self._state.following.append(self.FOLLOW_mcast_function_in_network_mcast1983)
                mcast_function130 = self.mcast_function()

                self._state.following.pop()
                stream_mcast_function.add(mcast_function130.tree)


                OBRACE131 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_network_mcast1985) 
                stream_OBRACE.add(OBRACE131)


                ID132 = self.match(self.input, ID, self.FOLLOW_ID_in_network_mcast1987) 
                stream_ID.add(ID132)


                COMMA133 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_network_mcast1989) 
                stream_COMMA.add(COMMA133)


                ID134 = self.match(self.input, ID, self.FOLLOW_ID_in_network_mcast1991) 
                stream_ID.add(ID134)


                CBRACE135 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_network_mcast1993) 
                stream_CBRACE.add(CBRACE135)


                SEMICOLON136 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_network_mcast1995) 
                stream_SEMICOLON.add(SEMICOLON136)


                # AST Rewrite
                # elements: ID, ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 260:78: -> ^( MCAST_ ID ID ID )
                # ProtoCC.g:260:81: ^( MCAST_ ID ID ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(MCAST_, "MCAST_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "network_mcast"


    class message_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "message_block"
    # ProtoCC.g:263:5: message_block : MSG ID OCBRACE ( declarations )* CCBRACE SEMICOLON -> ^( MSG_ ID ( declarations )* ) ;
    def message_block(self, ):
        retval = self.message_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        MSG137 = None
        ID138 = None
        OCBRACE139 = None
        CCBRACE141 = None
        SEMICOLON142 = None
        declarations140 = None

        MSG137_tree = None
        ID138_tree = None
        OCBRACE139_tree = None
        CCBRACE141_tree = None
        SEMICOLON142_tree = None
        stream_MSG = RewriteRuleTokenStream(self._adaptor, "token MSG")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_declarations = RewriteRuleSubtreeStream(self._adaptor, "rule declarations")
        try:
            try:
                # ProtoCC.g:263:19: ( MSG ID OCBRACE ( declarations )* CCBRACE SEMICOLON -> ^( MSG_ ID ( declarations )* ) )
                # ProtoCC.g:263:21: MSG ID OCBRACE ( declarations )* CCBRACE SEMICOLON
                pass 
                MSG137 = self.match(self.input, MSG, self.FOLLOW_MSG_in_message_block2025) 
                stream_MSG.add(MSG137)


                ID138 = self.match(self.input, ID, self.FOLLOW_ID_in_message_block2027) 
                stream_ID.add(ID138)


                OCBRACE139 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_message_block2029) 
                stream_OCBRACE.add(OCBRACE139)


                # ProtoCC.g:263:36: ( declarations )*
                while True: #loop22
                    alt22 = 2
                    LA22_0 = self.input.LA(1)

                    if (LA22_0 in {BOOLID, DATA, INTID, NID, SET, STATE}) :
                        alt22 = 1


                    if alt22 == 1:
                        # ProtoCC.g:263:36: declarations
                        pass 
                        self._state.following.append(self.FOLLOW_declarations_in_message_block2031)
                        declarations140 = self.declarations()

                        self._state.following.pop()
                        stream_declarations.add(declarations140.tree)



                    else:
                        break #loop22


                CCBRACE141 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_message_block2034) 
                stream_CCBRACE.add(CCBRACE141)


                SEMICOLON142 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_message_block2036) 
                stream_SEMICOLON.add(SEMICOLON142)


                # AST Rewrite
                # elements: declarations, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 263:68: -> ^( MSG_ ID ( declarations )* )
                # ProtoCC.g:263:71: ^( MSG_ ID ( declarations )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(MSG_, "MSG_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:263:81: ( declarations )*
                while stream_declarations.hasNext():
                    self._adaptor.addChild(root_1, stream_declarations.nextTree())


                stream_declarations.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "message_block"


    class message_constr_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "message_constr"
    # ProtoCC.g:264:5: message_constr : ID OBRACE ( message_expr )* ( COMMA message_expr )* CBRACE -> ^( MSGCSTR_ ID ( message_expr )* ) ;
    def message_constr(self, ):
        retval = self.message_constr_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID143 = None
        OBRACE144 = None
        COMMA146 = None
        CBRACE148 = None
        message_expr145 = None
        message_expr147 = None

        ID143_tree = None
        OBRACE144_tree = None
        COMMA146_tree = None
        CBRACE148_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_message_expr = RewriteRuleSubtreeStream(self._adaptor, "rule message_expr")
        try:
            try:
                # ProtoCC.g:264:20: ( ID OBRACE ( message_expr )* ( COMMA message_expr )* CBRACE -> ^( MSGCSTR_ ID ( message_expr )* ) )
                # ProtoCC.g:264:22: ID OBRACE ( message_expr )* ( COMMA message_expr )* CBRACE
                pass 
                ID143 = self.match(self.input, ID, self.FOLLOW_ID_in_message_constr2058) 
                stream_ID.add(ID143)


                OBRACE144 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_message_constr2060) 
                stream_OBRACE.add(OBRACE144)


                # ProtoCC.g:264:32: ( message_expr )*
                while True: #loop23
                    alt23 = 2
                    LA23_0 = self.input.LA(1)

                    if (LA23_0 in {BOOL, ID, INT, NID}) :
                        alt23 = 1


                    if alt23 == 1:
                        # ProtoCC.g:264:32: message_expr
                        pass 
                        self._state.following.append(self.FOLLOW_message_expr_in_message_constr2062)
                        message_expr145 = self.message_expr()

                        self._state.following.pop()
                        stream_message_expr.add(message_expr145.tree)



                    else:
                        break #loop23


                # ProtoCC.g:264:46: ( COMMA message_expr )*
                while True: #loop24
                    alt24 = 2
                    LA24_0 = self.input.LA(1)

                    if (LA24_0 == COMMA) :
                        alt24 = 1


                    if alt24 == 1:
                        # ProtoCC.g:264:47: COMMA message_expr
                        pass 
                        COMMA146 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_message_constr2066) 
                        stream_COMMA.add(COMMA146)


                        self._state.following.append(self.FOLLOW_message_expr_in_message_constr2068)
                        message_expr147 = self.message_expr()

                        self._state.following.pop()
                        stream_message_expr.add(message_expr147.tree)



                    else:
                        break #loop24


                CBRACE148 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_message_constr2072) 
                stream_CBRACE.add(CBRACE148)


                # AST Rewrite
                # elements: message_expr, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 264:75: -> ^( MSGCSTR_ ID ( message_expr )* )
                # ProtoCC.g:264:78: ^( MSGCSTR_ ID ( message_expr )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(MSGCSTR_, "MSGCSTR_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:264:92: ( message_expr )*
                while stream_message_expr.hasNext():
                    self._adaptor.addChild(root_1, stream_message_expr.nextTree())


                stream_message_expr.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "message_constr"


    class message_expr_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "message_expr"
    # ProtoCC.g:265:5: message_expr : ( object_expr | set_func | INT | BOOL | NID );
    def message_expr(self, ):
        retval = self.message_expr_return()
        retval.start = self.input.LT(1)


        root_0 = None

        INT151 = None
        BOOL152 = None
        NID153 = None
        object_expr149 = None
        set_func150 = None

        INT151_tree = None
        BOOL152_tree = None
        NID153_tree = None

        try:
            try:
                # ProtoCC.g:265:18: ( object_expr | set_func | INT | BOOL | NID )
                alt25 = 5
                LA25 = self.input.LA(1)
                if LA25 in {ID}:
                    LA25_1 = self.input.LA(2)

                    if (LA25_1 == DOT) :
                        LA25_5 = self.input.LA(3)

                        if (LA25_5 in {ID, NID}) :
                            alt25 = 1
                        elif (LA25_5 in {136, 138, 140, 141, 142, 148}) :
                            alt25 = 2
                        else:
                            nvae = NoViableAltException("", 25, 5, self.input)

                            raise nvae


                    elif (LA25_1 in {BOOL, CBRACE, COMMA, ID, INT, NID}) :
                        alt25 = 1
                    else:
                        nvae = NoViableAltException("", 25, 1, self.input)

                        raise nvae


                elif LA25 in {INT}:
                    alt25 = 3
                elif LA25 in {BOOL}:
                    alt25 = 4
                elif LA25 in {NID}:
                    alt25 = 5
                else:
                    nvae = NoViableAltException("", 25, 0, self.input)

                    raise nvae


                if alt25 == 1:
                    # ProtoCC.g:265:20: object_expr
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_expr_in_message_expr2094)
                    object_expr149 = self.object_expr()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_expr149.tree)



                elif alt25 == 2:
                    # ProtoCC.g:265:34: set_func
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_func_in_message_expr2098)
                    set_func150 = self.set_func()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_func150.tree)



                elif alt25 == 3:
                    # ProtoCC.g:265:45: INT
                    pass 
                    root_0 = self._adaptor.nil()


                    INT151 = self.match(self.input, INT, self.FOLLOW_INT_in_message_expr2102)
                    INT151_tree = self._adaptor.createWithPayload(INT151)
                    self._adaptor.addChild(root_0, INT151_tree)




                elif alt25 == 4:
                    # ProtoCC.g:265:51: BOOL
                    pass 
                    root_0 = self._adaptor.nil()


                    BOOL152 = self.match(self.input, BOOL, self.FOLLOW_BOOL_in_message_expr2106)
                    BOOL152_tree = self._adaptor.createWithPayload(BOOL152)
                    self._adaptor.addChild(root_0, BOOL152_tree)




                elif alt25 == 5:
                    # ProtoCC.g:265:58: NID
                    pass 
                    root_0 = self._adaptor.nil()


                    NID153 = self.match(self.input, NID, self.FOLLOW_NID_in_message_expr2110)
                    NID153_tree = self._adaptor.createWithPayload(NID153)
                    self._adaptor.addChild(root_0, NID153_tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "message_expr"


    class set_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_block"
    # ProtoCC.g:268:5: set_block : set_func SEMICOLON -> set_func ;
    def set_block(self, ):
        retval = self.set_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        SEMICOLON155 = None
        set_func154 = None

        SEMICOLON155_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_set_func = RewriteRuleSubtreeStream(self._adaptor, "rule set_func")
        try:
            try:
                # ProtoCC.g:268:15: ( set_func SEMICOLON -> set_func )
                # ProtoCC.g:268:17: set_func SEMICOLON
                pass 
                self._state.following.append(self.FOLLOW_set_func_in_set_block2128)
                set_func154 = self.set_func()

                self._state.following.pop()
                stream_set_func.add(set_func154.tree)


                SEMICOLON155 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_set_block2130) 
                stream_SEMICOLON.add(SEMICOLON155)


                # AST Rewrite
                # elements: set_func
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 268:36: -> set_func
                self._adaptor.addChild(root_0, stream_set_func.nextTree())




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_block"


    class set_func_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_func"
    # ProtoCC.g:269:5: set_func : ID DOT set_function_types OBRACE ( set_nest )* CBRACE -> ^( SETFUNC_ ID DOT set_function_types OBRACE ( set_nest )* CBRACE ) ;
    def set_func(self, ):
        retval = self.set_func_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID156 = None
        DOT157 = None
        OBRACE159 = None
        CBRACE161 = None
        set_function_types158 = None
        set_nest160 = None

        ID156_tree = None
        DOT157_tree = None
        OBRACE159_tree = None
        CBRACE161_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_DOT = RewriteRuleTokenStream(self._adaptor, "token DOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_set_function_types = RewriteRuleSubtreeStream(self._adaptor, "rule set_function_types")
        stream_set_nest = RewriteRuleSubtreeStream(self._adaptor, "rule set_nest")
        try:
            try:
                # ProtoCC.g:269:14: ( ID DOT set_function_types OBRACE ( set_nest )* CBRACE -> ^( SETFUNC_ ID DOT set_function_types OBRACE ( set_nest )* CBRACE ) )
                # ProtoCC.g:269:16: ID DOT set_function_types OBRACE ( set_nest )* CBRACE
                pass 
                ID156 = self.match(self.input, ID, self.FOLLOW_ID_in_set_func2145) 
                stream_ID.add(ID156)


                DOT157 = self.match(self.input, DOT, self.FOLLOW_DOT_in_set_func2147) 
                stream_DOT.add(DOT157)


                self._state.following.append(self.FOLLOW_set_function_types_in_set_func2149)
                set_function_types158 = self.set_function_types()

                self._state.following.pop()
                stream_set_function_types.add(set_function_types158.tree)


                OBRACE159 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_set_func2151) 
                stream_OBRACE.add(OBRACE159)


                # ProtoCC.g:269:49: ( set_nest )*
                while True: #loop26
                    alt26 = 2
                    LA26_0 = self.input.LA(1)

                    if (LA26_0 == ID) :
                        alt26 = 1


                    if alt26 == 1:
                        # ProtoCC.g:269:49: set_nest
                        pass 
                        self._state.following.append(self.FOLLOW_set_nest_in_set_func2153)
                        set_nest160 = self.set_nest()

                        self._state.following.pop()
                        stream_set_nest.add(set_nest160.tree)



                    else:
                        break #loop26


                CBRACE161 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_set_func2156) 
                stream_CBRACE.add(CBRACE161)


                # AST Rewrite
                # elements: set_nest, OBRACE, CBRACE, ID, DOT, set_function_types
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 269:66: -> ^( SETFUNC_ ID DOT set_function_types OBRACE ( set_nest )* CBRACE )
                # ProtoCC.g:270:9: ^( SETFUNC_ ID DOT set_function_types OBRACE ( set_nest )* CBRACE )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(SETFUNC_, "SETFUNC_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, 
                stream_DOT.nextNode()
                )

                self._adaptor.addChild(root_1, stream_set_function_types.nextTree())

                self._adaptor.addChild(root_1, 
                stream_OBRACE.nextNode()
                )

                # ProtoCC.g:270:53: ( set_nest )*
                while stream_set_nest.hasNext():
                    self._adaptor.addChild(root_1, stream_set_nest.nextTree())


                stream_set_nest.reset();

                self._adaptor.addChild(root_1, 
                stream_CBRACE.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_func"


    class set_nest_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_nest"
    # ProtoCC.g:271:5: set_nest : ( set_func | object_expr );
    def set_nest(self, ):
        retval = self.set_nest_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set_func162 = None
        object_expr163 = None


        try:
            try:
                # ProtoCC.g:271:14: ( set_func | object_expr )
                alt27 = 2
                LA27_0 = self.input.LA(1)

                if (LA27_0 == ID) :
                    LA27_1 = self.input.LA(2)

                    if (LA27_1 == DOT) :
                        LA27_2 = self.input.LA(3)

                        if (LA27_2 in {136, 138, 140, 141, 142, 148}) :
                            alt27 = 1
                        elif (LA27_2 in {ID, NID}) :
                            alt27 = 2
                        else:
                            nvae = NoViableAltException("", 27, 2, self.input)

                            raise nvae


                    elif (LA27_1 in {CBRACE, ID}) :
                        alt27 = 2
                    else:
                        nvae = NoViableAltException("", 27, 1, self.input)

                        raise nvae


                else:
                    nvae = NoViableAltException("", 27, 0, self.input)

                    raise nvae


                if alt27 == 1:
                    # ProtoCC.g:271:16: set_func
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_func_in_set_nest2194)
                    set_func162 = self.set_func()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_func162.tree)



                elif alt27 == 2:
                    # ProtoCC.g:271:27: object_expr
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_expr_in_set_nest2198)
                    object_expr163 = self.object_expr()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_expr163.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_nest"


    class internal_event_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "internal_event_block"
    # ProtoCC.g:275:5: internal_event_block : internal_event_func SEMICOLON -> internal_event_func ;
    def internal_event_block(self, ):
        retval = self.internal_event_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        SEMICOLON165 = None
        internal_event_func164 = None

        SEMICOLON165_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_internal_event_func = RewriteRuleSubtreeStream(self._adaptor, "rule internal_event_func")
        try:
            try:
                # ProtoCC.g:275:25: ( internal_event_func SEMICOLON -> internal_event_func )
                # ProtoCC.g:275:27: internal_event_func SEMICOLON
                pass 
                self._state.following.append(self.FOLLOW_internal_event_func_in_internal_event_block2216)
                internal_event_func164 = self.internal_event_func()

                self._state.following.pop()
                stream_internal_event_func.add(internal_event_func164.tree)


                SEMICOLON165 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_internal_event_block2218) 
                stream_SEMICOLON.add(SEMICOLON165)


                # AST Rewrite
                # elements: internal_event_func
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 275:57: -> internal_event_func
                self._adaptor.addChild(root_0, stream_internal_event_func.nextTree())




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "internal_event_block"


    class internal_event_func_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "internal_event_func"
    # ProtoCC.g:276:5: internal_event_func : internal_event_function OBRACE ID CBRACE -> ^( EVENT_ ID ) ^( EVENT_ACK_ ID ) ;
    def internal_event_func(self, ):
        retval = self.internal_event_func_return()
        retval.start = self.input.LT(1)


        root_0 = None

        OBRACE167 = None
        ID168 = None
        CBRACE169 = None
        internal_event_function166 = None

        OBRACE167_tree = None
        ID168_tree = None
        CBRACE169_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_internal_event_function = RewriteRuleSubtreeStream(self._adaptor, "rule internal_event_function")
        try:
            try:
                # ProtoCC.g:276:24: ( internal_event_function OBRACE ID CBRACE -> ^( EVENT_ ID ) ^( EVENT_ACK_ ID ) )
                # ProtoCC.g:276:26: internal_event_function OBRACE ID CBRACE
                pass 
                self._state.following.append(self.FOLLOW_internal_event_function_in_internal_event_func2232)
                internal_event_function166 = self.internal_event_function()

                self._state.following.pop()
                stream_internal_event_function.add(internal_event_function166.tree)


                OBRACE167 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_internal_event_func2234) 
                stream_OBRACE.add(OBRACE167)


                ID168 = self.match(self.input, ID, self.FOLLOW_ID_in_internal_event_func2236) 
                stream_ID.add(ID168)


                CBRACE169 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_internal_event_func2238) 
                stream_CBRACE.add(CBRACE169)


                # AST Rewrite
                # elements: ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 276:67: -> ^( EVENT_ ID ) ^( EVENT_ACK_ ID )
                # ProtoCC.g:276:70: ^( EVENT_ ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(EVENT_, "EVENT_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)

                # ProtoCC.g:276:83: ^( EVENT_ACK_ ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(EVENT_ACK_, "EVENT_ACK_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "internal_event_func"


    class arch_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "arch_block"
    # ProtoCC.g:279:1: arch_block : ARCH ID OCBRACE arch_body CCBRACE -> ^( ARCH_ ^( MACHN_ ID ) arch_body ) ;
    def arch_block(self, ):
        retval = self.arch_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ARCH170 = None
        ID171 = None
        OCBRACE172 = None
        CCBRACE174 = None
        arch_body173 = None

        ARCH170_tree = None
        ID171_tree = None
        OCBRACE172_tree = None
        CCBRACE174_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_ARCH = RewriteRuleTokenStream(self._adaptor, "token ARCH")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_arch_body = RewriteRuleSubtreeStream(self._adaptor, "rule arch_body")
        try:
            try:
                # ProtoCC.g:279:12: ( ARCH ID OCBRACE arch_body CCBRACE -> ^( ARCH_ ^( MACHN_ ID ) arch_body ) )
                # ProtoCC.g:279:14: ARCH ID OCBRACE arch_body CCBRACE
                pass 
                ARCH170 = self.match(self.input, ARCH, self.FOLLOW_ARCH_in_arch_block2262) 
                stream_ARCH.add(ARCH170)


                ID171 = self.match(self.input, ID, self.FOLLOW_ID_in_arch_block2264) 
                stream_ID.add(ID171)


                OCBRACE172 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_arch_block2266) 
                stream_OCBRACE.add(OCBRACE172)


                self._state.following.append(self.FOLLOW_arch_body_in_arch_block2268)
                arch_body173 = self.arch_body()

                self._state.following.pop()
                stream_arch_body.add(arch_body173.tree)


                CCBRACE174 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_arch_block2270) 
                stream_CCBRACE.add(CCBRACE174)


                # AST Rewrite
                # elements: ID, arch_body
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 279:48: -> ^( ARCH_ ^( MACHN_ ID ) arch_body )
                # ProtoCC.g:279:51: ^( ARCH_ ^( MACHN_ ID ) arch_body )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ARCH_, "ARCH_")
                , root_1)

                # ProtoCC.g:279:59: ^( MACHN_ ID )
                root_2 = self._adaptor.nil()
                root_2 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(MACHN_, "MACHN_")
                , root_2)

                self._adaptor.addChild(root_2, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, root_2)

                self._adaptor.addChild(root_1, stream_arch_body.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "arch_block"


    class arch_body_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "arch_body"
    # ProtoCC.g:281:1: arch_body : ( stable_def | process_block )* ;
    def arch_body(self, ):
        retval = self.arch_body_return()
        retval.start = self.input.LT(1)


        root_0 = None

        stable_def175 = None
        process_block176 = None


        try:
            try:
                # ProtoCC.g:281:10: ( ( stable_def | process_block )* )
                # ProtoCC.g:281:12: ( stable_def | process_block )*
                pass 
                root_0 = self._adaptor.nil()


                # ProtoCC.g:281:12: ( stable_def | process_block )*
                while True: #loop28
                    alt28 = 3
                    LA28_0 = self.input.LA(1)

                    if (LA28_0 == STABLE) :
                        alt28 = 1
                    elif (LA28_0 == PROC) :
                        alt28 = 2


                    if alt28 == 1:
                        # ProtoCC.g:281:13: stable_def
                        pass 
                        self._state.following.append(self.FOLLOW_stable_def_in_arch_body2292)
                        stable_def175 = self.stable_def()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, stable_def175.tree)



                    elif alt28 == 2:
                        # ProtoCC.g:281:26: process_block
                        pass 
                        self._state.following.append(self.FOLLOW_process_block_in_arch_body2296)
                        process_block176 = self.process_block()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, process_block176.tree)



                    else:
                        break #loop28




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "arch_body"


    class stable_def_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "stable_def"
    # ProtoCC.g:283:1: stable_def : STABLE OCBRACE ID ( COMMA ID )* CCBRACE -> ^( STABLE_ ID ( ID )* ) ;
    def stable_def(self, ):
        retval = self.stable_def_return()
        retval.start = self.input.LT(1)


        root_0 = None

        STABLE177 = None
        OCBRACE178 = None
        ID179 = None
        COMMA180 = None
        ID181 = None
        CCBRACE182 = None

        STABLE177_tree = None
        OCBRACE178_tree = None
        ID179_tree = None
        COMMA180_tree = None
        ID181_tree = None
        CCBRACE182_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_STABLE = RewriteRuleTokenStream(self._adaptor, "token STABLE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")

        try:
            try:
                # ProtoCC.g:283:12: ( STABLE OCBRACE ID ( COMMA ID )* CCBRACE -> ^( STABLE_ ID ( ID )* ) )
                # ProtoCC.g:283:14: STABLE OCBRACE ID ( COMMA ID )* CCBRACE
                pass 
                STABLE177 = self.match(self.input, STABLE, self.FOLLOW_STABLE_in_stable_def2306) 
                stream_STABLE.add(STABLE177)


                OCBRACE178 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_stable_def2308) 
                stream_OCBRACE.add(OCBRACE178)


                ID179 = self.match(self.input, ID, self.FOLLOW_ID_in_stable_def2310) 
                stream_ID.add(ID179)


                # ProtoCC.g:283:32: ( COMMA ID )*
                while True: #loop29
                    alt29 = 2
                    LA29_0 = self.input.LA(1)

                    if (LA29_0 == COMMA) :
                        alt29 = 1


                    if alt29 == 1:
                        # ProtoCC.g:283:33: COMMA ID
                        pass 
                        COMMA180 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_stable_def2313) 
                        stream_COMMA.add(COMMA180)


                        ID181 = self.match(self.input, ID, self.FOLLOW_ID_in_stable_def2315) 
                        stream_ID.add(ID181)



                    else:
                        break #loop29


                CCBRACE182 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_stable_def2319) 
                stream_CCBRACE.add(CCBRACE182)


                # AST Rewrite
                # elements: ID, ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 283:52: -> ^( STABLE_ ID ( ID )* )
                # ProtoCC.g:283:55: ^( STABLE_ ID ( ID )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(STABLE_, "STABLE_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:283:68: ( ID )*
                while stream_ID.hasNext():
                    self._adaptor.addChild(root_1, 
                    stream_ID.nextNode()
                    )


                stream_ID.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "stable_def"


    class process_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_block"
    # ProtoCC.g:285:1: process_block : PROC process_trans OCBRACE ( process_expr )* CCBRACE -> ^( PROC_ process_trans ( process_expr )* ^( ENDPROC_ ) ) ;
    def process_block(self, ):
        retval = self.process_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        PROC183 = None
        OCBRACE185 = None
        CCBRACE187 = None
        process_trans184 = None
        process_expr186 = None

        PROC183_tree = None
        OCBRACE185_tree = None
        CCBRACE187_tree = None
        stream_PROC = RewriteRuleTokenStream(self._adaptor, "token PROC")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_process_trans = RewriteRuleSubtreeStream(self._adaptor, "rule process_trans")
        stream_process_expr = RewriteRuleSubtreeStream(self._adaptor, "rule process_expr")
        try:
            try:
                # ProtoCC.g:285:15: ( PROC process_trans OCBRACE ( process_expr )* CCBRACE -> ^( PROC_ process_trans ( process_expr )* ^( ENDPROC_ ) ) )
                # ProtoCC.g:285:17: PROC process_trans OCBRACE ( process_expr )* CCBRACE
                pass 
                PROC183 = self.match(self.input, PROC, self.FOLLOW_PROC_in_process_block2338) 
                stream_PROC.add(PROC183)


                self._state.following.append(self.FOLLOW_process_trans_in_process_block2340)
                process_trans184 = self.process_trans()

                self._state.following.pop()
                stream_process_trans.add(process_trans184.tree)


                OCBRACE185 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_process_block2342) 
                stream_OCBRACE.add(OCBRACE185)


                # ProtoCC.g:285:44: ( process_expr )*
                while True: #loop30
                    alt30 = 2
                    LA30_0 = self.input.LA(1)

                    if (LA30_0 in {ACCESS, AWAIT, ID, IF, STALL, STATE, UNDEF, 121}) :
                        alt30 = 1


                    if alt30 == 1:
                        # ProtoCC.g:285:44: process_expr
                        pass 
                        self._state.following.append(self.FOLLOW_process_expr_in_process_block2344)
                        process_expr186 = self.process_expr()

                        self._state.following.pop()
                        stream_process_expr.add(process_expr186.tree)



                    else:
                        break #loop30


                CCBRACE187 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_process_block2347) 
                stream_CCBRACE.add(CCBRACE187)


                # AST Rewrite
                # elements: process_expr, process_trans
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 285:66: -> ^( PROC_ process_trans ( process_expr )* ^( ENDPROC_ ) )
                # ProtoCC.g:285:69: ^( PROC_ process_trans ( process_expr )* ^( ENDPROC_ ) )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(PROC_, "PROC_")
                , root_1)

                self._adaptor.addChild(root_1, stream_process_trans.nextTree())

                # ProtoCC.g:285:91: ( process_expr )*
                while stream_process_expr.hasNext():
                    self._adaptor.addChild(root_1, stream_process_expr.nextTree())


                stream_process_expr.reset();

                # ProtoCC.g:285:105: ^( ENDPROC_ )
                root_2 = self._adaptor.nil()
                root_2 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ENDPROC_, "ENDPROC_")
                , root_2)

                self._adaptor.addChild(root_1, root_2)

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_block"


    class process_trans_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_trans"
    # ProtoCC.g:286:5: process_trans : OBRACE ID COMMA process_events ( process_finalstate )* CBRACE -> ^( TRANS_ ID process_events ( process_finalstate )* ) ;
    def process_trans(self, ):
        retval = self.process_trans_return()
        retval.start = self.input.LT(1)


        root_0 = None

        OBRACE188 = None
        ID189 = None
        COMMA190 = None
        CBRACE193 = None
        process_events191 = None
        process_finalstate192 = None

        OBRACE188_tree = None
        ID189_tree = None
        COMMA190_tree = None
        CBRACE193_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_process_events = RewriteRuleSubtreeStream(self._adaptor, "rule process_events")
        stream_process_finalstate = RewriteRuleSubtreeStream(self._adaptor, "rule process_finalstate")
        try:
            try:
                # ProtoCC.g:286:19: ( OBRACE ID COMMA process_events ( process_finalstate )* CBRACE -> ^( TRANS_ ID process_events ( process_finalstate )* ) )
                # ProtoCC.g:286:21: OBRACE ID COMMA process_events ( process_finalstate )* CBRACE
                pass 
                OBRACE188 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_process_trans2373) 
                stream_OBRACE.add(OBRACE188)


                ID189 = self.match(self.input, ID, self.FOLLOW_ID_in_process_trans2375) 
                stream_ID.add(ID189)


                COMMA190 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_process_trans2377) 
                stream_COMMA.add(COMMA190)


                self._state.following.append(self.FOLLOW_process_events_in_process_trans2379)
                process_events191 = self.process_events()

                self._state.following.pop()
                stream_process_events.add(process_events191.tree)


                # ProtoCC.g:286:52: ( process_finalstate )*
                while True: #loop31
                    alt31 = 2
                    LA31_0 = self.input.LA(1)

                    if (LA31_0 == COMMA) :
                        alt31 = 1


                    if alt31 == 1:
                        # ProtoCC.g:286:52: process_finalstate
                        pass 
                        self._state.following.append(self.FOLLOW_process_finalstate_in_process_trans2381)
                        process_finalstate192 = self.process_finalstate()

                        self._state.following.pop()
                        stream_process_finalstate.add(process_finalstate192.tree)



                    else:
                        break #loop31


                CBRACE193 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_process_trans2384) 
                stream_CBRACE.add(CBRACE193)


                # AST Rewrite
                # elements: ID, process_events, process_finalstate
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 286:79: -> ^( TRANS_ ID process_events ( process_finalstate )* )
                # ProtoCC.g:286:82: ^( TRANS_ ID process_events ( process_finalstate )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(TRANS_, "TRANS_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, stream_process_events.nextTree())

                # ProtoCC.g:286:109: ( process_finalstate )*
                while stream_process_finalstate.hasNext():
                    self._adaptor.addChild(root_1, stream_process_finalstate.nextTree())


                stream_process_finalstate.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_trans"


    class process_finalstate_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_finalstate"
    # ProtoCC.g:287:5: process_finalstate : COMMA process_finalident -> ^( process_finalident ) ;
    def process_finalstate(self, ):
        retval = self.process_finalstate_return()
        retval.start = self.input.LT(1)


        root_0 = None

        COMMA194 = None
        process_finalident195 = None

        COMMA194_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_process_finalident = RewriteRuleSubtreeStream(self._adaptor, "rule process_finalident")
        try:
            try:
                # ProtoCC.g:287:23: ( COMMA process_finalident -> ^( process_finalident ) )
                # ProtoCC.g:287:25: COMMA process_finalident
                pass 
                COMMA194 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_process_finalstate2407) 
                stream_COMMA.add(COMMA194)


                self._state.following.append(self.FOLLOW_process_finalident_in_process_finalstate2409)
                process_finalident195 = self.process_finalident()

                self._state.following.pop()
                stream_process_finalident.add(process_finalident195.tree)


                # AST Rewrite
                # elements: process_finalident
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 287:50: -> ^( process_finalident )
                # ProtoCC.g:287:53: ^( process_finalident )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(stream_process_finalident.nextNode(), root_1)

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_finalstate"


    class process_finalident_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_finalident"
    # ProtoCC.g:288:5: process_finalident : ( ID | STATE ) ;
    def process_finalident(self, ):
        retval = self.process_finalident_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set196 = None

        set196_tree = None

        try:
            try:
                # ProtoCC.g:288:23: ( ( ID | STATE ) )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set196 = self.input.LT(1)

                if self.input.LA(1) in {ID, STATE}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set196))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_finalident"


    class process_events_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_events"
    # ProtoCC.g:289:5: process_events : ( ACCESS | EVICT | ID ) ;
    def process_events(self, ):
        retval = self.process_events_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set197 = None

        set197_tree = None

        try:
            try:
                # ProtoCC.g:289:20: ( ( ACCESS | EVICT | ID ) )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set197 = self.input.LT(1)

                if self.input.LA(1) in {ACCESS, EVICT, ID}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set197))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_events"


    class process_expr_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "process_expr"
    # ProtoCC.g:290:5: process_expr : ( expressions | network_send | network_mcast | network_bcast | transaction );
    def process_expr(self, ):
        retval = self.process_expr_return()
        retval.start = self.input.LT(1)


        root_0 = None

        expressions198 = None
        network_send199 = None
        network_mcast200 = None
        network_bcast201 = None
        transaction202 = None


        try:
            try:
                # ProtoCC.g:290:17: ( expressions | network_send | network_mcast | network_bcast | transaction )
                alt32 = 5
                LA32 = self.input.LA(1)
                if LA32 in {ID}:
                    LA32_1 = self.input.LA(2)

                    if (LA32_1 == DOT) :
                        LA32 = self.input.LA(3)
                        if LA32 in {ID, NID, 136, 138, 140, 141, 142, 148}:
                            alt32 = 1
                        elif LA32 in {132, 147}:
                            alt32 = 2
                        elif LA32 in {123, 143}:
                            alt32 = 3
                        elif LA32 in {118, 137}:
                            alt32 = 4
                        else:
                            nvae = NoViableAltException("", 32, 9, self.input)

                            raise nvae


                    elif (LA32_1 in {EQUALSIGN, SEMICOLON}) :
                        alt32 = 1
                    else:
                        nvae = NoViableAltException("", 32, 1, self.input)

                        raise nvae


                elif LA32 in {ACCESS, IF, STALL, STATE, UNDEF, 121}:
                    alt32 = 1
                elif LA32 in {AWAIT}:
                    alt32 = 5
                else:
                    nvae = NoViableAltException("", 32, 0, self.input)

                    raise nvae


                if alt32 == 1:
                    # ProtoCC.g:290:19: expressions
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_expressions_in_process_expr2462)
                    expressions198 = self.expressions()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, expressions198.tree)



                elif alt32 == 2:
                    # ProtoCC.g:290:33: network_send
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_send_in_process_expr2466)
                    network_send199 = self.network_send()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_send199.tree)



                elif alt32 == 3:
                    # ProtoCC.g:290:48: network_mcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_mcast_in_process_expr2470)
                    network_mcast200 = self.network_mcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_mcast200.tree)



                elif alt32 == 4:
                    # ProtoCC.g:290:64: network_bcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_bcast_in_process_expr2474)
                    network_bcast201 = self.network_bcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_bcast201.tree)



                elif alt32 == 5:
                    # ProtoCC.g:290:79: transaction
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_transaction_in_process_expr2477)
                    transaction202 = self.transaction()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, transaction202.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "process_expr"


    class transaction_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "transaction"
    # ProtoCC.g:293:1: transaction : AWAIT OCBRACE ( trans )* CCBRACE -> ^( AWAIT_ ( trans )* ) ;
    def transaction(self, ):
        retval = self.transaction_return()
        retval.start = self.input.LT(1)


        root_0 = None

        AWAIT203 = None
        OCBRACE204 = None
        CCBRACE206 = None
        trans205 = None

        AWAIT203_tree = None
        OCBRACE204_tree = None
        CCBRACE206_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_AWAIT = RewriteRuleTokenStream(self._adaptor, "token AWAIT")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_trans = RewriteRuleSubtreeStream(self._adaptor, "rule trans")
        try:
            try:
                # ProtoCC.g:293:13: ( AWAIT OCBRACE ( trans )* CCBRACE -> ^( AWAIT_ ( trans )* ) )
                # ProtoCC.g:293:15: AWAIT OCBRACE ( trans )* CCBRACE
                pass 
                AWAIT203 = self.match(self.input, AWAIT, self.FOLLOW_AWAIT_in_transaction2487) 
                stream_AWAIT.add(AWAIT203)


                OCBRACE204 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_transaction2489) 
                stream_OCBRACE.add(OCBRACE204)


                # ProtoCC.g:293:29: ( trans )*
                while True: #loop33
                    alt33 = 2
                    LA33_0 = self.input.LA(1)

                    if (LA33_0 == WHEN) :
                        alt33 = 1


                    if alt33 == 1:
                        # ProtoCC.g:293:29: trans
                        pass 
                        self._state.following.append(self.FOLLOW_trans_in_transaction2491)
                        trans205 = self.trans()

                        self._state.following.pop()
                        stream_trans.add(trans205.tree)



                    else:
                        break #loop33


                CCBRACE206 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_transaction2494) 
                stream_CCBRACE.add(CCBRACE206)


                # AST Rewrite
                # elements: trans
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 293:44: -> ^( AWAIT_ ( trans )* )
                # ProtoCC.g:293:47: ^( AWAIT_ ( trans )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(AWAIT_, "AWAIT_")
                , root_1)

                # ProtoCC.g:293:56: ( trans )*
                while stream_trans.hasNext():
                    self._adaptor.addChild(root_1, stream_trans.nextTree())


                stream_trans.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "transaction"


    class trans_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "trans"
    # ProtoCC.g:294:5: trans : WHEN ID DDOT ( trans_body )* -> ^( WHEN_ ^( GUARD_ ID ) ( trans_body )* ENDWHEN_ ) ;
    def trans(self, ):
        retval = self.trans_return()
        retval.start = self.input.LT(1)


        root_0 = None

        WHEN207 = None
        ID208 = None
        DDOT209 = None
        trans_body210 = None

        WHEN207_tree = None
        ID208_tree = None
        DDOT209_tree = None
        stream_WHEN = RewriteRuleTokenStream(self._adaptor, "token WHEN")
        stream_DDOT = RewriteRuleTokenStream(self._adaptor, "token DDOT")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_trans_body = RewriteRuleSubtreeStream(self._adaptor, "rule trans_body")
        try:
            try:
                # ProtoCC.g:294:11: ( WHEN ID DDOT ( trans_body )* -> ^( WHEN_ ^( GUARD_ ID ) ( trans_body )* ENDWHEN_ ) )
                # ProtoCC.g:294:13: WHEN ID DDOT ( trans_body )*
                pass 
                WHEN207 = self.match(self.input, WHEN, self.FOLLOW_WHEN_in_trans2514) 
                stream_WHEN.add(WHEN207)


                ID208 = self.match(self.input, ID, self.FOLLOW_ID_in_trans2516) 
                stream_ID.add(ID208)


                DDOT209 = self.match(self.input, DDOT, self.FOLLOW_DDOT_in_trans2518) 
                stream_DDOT.add(DDOT209)


                # ProtoCC.g:294:26: ( trans_body )*
                while True: #loop34
                    alt34 = 2
                    LA34_0 = self.input.LA(1)

                    if (LA34_0 in {ACCESS, AWAIT, BREAK, ID, IF, NEXT, STALL, STATE, UNDEF, 121}) :
                        alt34 = 1


                    if alt34 == 1:
                        # ProtoCC.g:294:26: trans_body
                        pass 
                        self._state.following.append(self.FOLLOW_trans_body_in_trans2520)
                        trans_body210 = self.trans_body()

                        self._state.following.pop()
                        stream_trans_body.add(trans_body210.tree)



                    else:
                        break #loop34


                # AST Rewrite
                # elements: ID, trans_body
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 294:38: -> ^( WHEN_ ^( GUARD_ ID ) ( trans_body )* ENDWHEN_ )
                # ProtoCC.g:294:41: ^( WHEN_ ^( GUARD_ ID ) ( trans_body )* ENDWHEN_ )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(WHEN_, "WHEN_")
                , root_1)

                # ProtoCC.g:294:49: ^( GUARD_ ID )
                root_2 = self._adaptor.nil()
                root_2 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(GUARD_, "GUARD_")
                , root_2)

                self._adaptor.addChild(root_2, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_1, root_2)

                # ProtoCC.g:294:62: ( trans_body )*
                while stream_trans_body.hasNext():
                    self._adaptor.addChild(root_1, stream_trans_body.nextTree())


                stream_trans_body.reset();

                self._adaptor.addChild(root_1, 
                self._adaptor.createFromType(ENDWHEN_, "ENDWHEN_")
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "trans"


    class trans_body_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "trans_body"
    # ProtoCC.g:295:9: trans_body : ( expressions | next_trans | next_break | transaction | network_send | network_mcast | network_bcast );
    def trans_body(self, ):
        retval = self.trans_body_return()
        retval.start = self.input.LT(1)


        root_0 = None

        expressions211 = None
        next_trans212 = None
        next_break213 = None
        transaction214 = None
        network_send215 = None
        network_mcast216 = None
        network_bcast217 = None


        try:
            try:
                # ProtoCC.g:295:20: ( expressions | next_trans | next_break | transaction | network_send | network_mcast | network_bcast )
                alt35 = 7
                LA35 = self.input.LA(1)
                if LA35 in {ID}:
                    LA35_1 = self.input.LA(2)

                    if (LA35_1 == DOT) :
                        LA35 = self.input.LA(3)
                        if LA35 in {ID, NID, 136, 138, 140, 141, 142, 148}:
                            alt35 = 1
                        elif LA35 in {132, 147}:
                            alt35 = 5
                        elif LA35 in {123, 143}:
                            alt35 = 6
                        elif LA35 in {118, 137}:
                            alt35 = 7
                        else:
                            nvae = NoViableAltException("", 35, 11, self.input)

                            raise nvae


                    elif (LA35_1 in {EQUALSIGN, SEMICOLON}) :
                        alt35 = 1
                    else:
                        nvae = NoViableAltException("", 35, 1, self.input)

                        raise nvae


                elif LA35 in {ACCESS, IF, STALL, STATE, UNDEF, 121}:
                    alt35 = 1
                elif LA35 in {NEXT}:
                    alt35 = 2
                elif LA35 in {BREAK}:
                    alt35 = 3
                elif LA35 in {AWAIT}:
                    alt35 = 4
                else:
                    nvae = NoViableAltException("", 35, 0, self.input)

                    raise nvae


                if alt35 == 1:
                    # ProtoCC.g:295:22: expressions
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_expressions_in_trans_body2553)
                    expressions211 = self.expressions()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, expressions211.tree)



                elif alt35 == 2:
                    # ProtoCC.g:295:36: next_trans
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_next_trans_in_trans_body2557)
                    next_trans212 = self.next_trans()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, next_trans212.tree)



                elif alt35 == 3:
                    # ProtoCC.g:295:49: next_break
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_next_break_in_trans_body2561)
                    next_break213 = self.next_break()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, next_break213.tree)



                elif alt35 == 4:
                    # ProtoCC.g:295:62: transaction
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_transaction_in_trans_body2565)
                    transaction214 = self.transaction()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, transaction214.tree)



                elif alt35 == 5:
                    # ProtoCC.g:295:76: network_send
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_send_in_trans_body2569)
                    network_send215 = self.network_send()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_send215.tree)



                elif alt35 == 6:
                    # ProtoCC.g:295:91: network_mcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_mcast_in_trans_body2573)
                    network_mcast216 = self.network_mcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_mcast216.tree)



                elif alt35 == 7:
                    # ProtoCC.g:295:107: network_bcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_bcast_in_trans_body2577)
                    network_bcast217 = self.network_bcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_bcast217.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "trans_body"


    class next_trans_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "next_trans"
    # ProtoCC.g:296:13: next_trans : NEXT OCBRACE ( trans )* CCBRACE -> ^( NEXT_ ( trans )* ) ;
    def next_trans(self, ):
        retval = self.next_trans_return()
        retval.start = self.input.LT(1)


        root_0 = None

        NEXT218 = None
        OCBRACE219 = None
        CCBRACE221 = None
        trans220 = None

        NEXT218_tree = None
        OCBRACE219_tree = None
        CCBRACE221_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_NEXT = RewriteRuleTokenStream(self._adaptor, "token NEXT")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_trans = RewriteRuleSubtreeStream(self._adaptor, "rule trans")
        try:
            try:
                # ProtoCC.g:296:23: ( NEXT OCBRACE ( trans )* CCBRACE -> ^( NEXT_ ( trans )* ) )
                # ProtoCC.g:296:25: NEXT OCBRACE ( trans )* CCBRACE
                pass 
                NEXT218 = self.match(self.input, NEXT, self.FOLLOW_NEXT_in_next_trans2595) 
                stream_NEXT.add(NEXT218)


                OCBRACE219 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_next_trans2597) 
                stream_OCBRACE.add(OCBRACE219)


                # ProtoCC.g:296:38: ( trans )*
                while True: #loop36
                    alt36 = 2
                    LA36_0 = self.input.LA(1)

                    if (LA36_0 == WHEN) :
                        alt36 = 1


                    if alt36 == 1:
                        # ProtoCC.g:296:38: trans
                        pass 
                        self._state.following.append(self.FOLLOW_trans_in_next_trans2599)
                        trans220 = self.trans()

                        self._state.following.pop()
                        stream_trans.add(trans220.tree)



                    else:
                        break #loop36


                CCBRACE221 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_next_trans2602) 
                stream_CCBRACE.add(CCBRACE221)


                # AST Rewrite
                # elements: trans
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 296:53: -> ^( NEXT_ ( trans )* )
                # ProtoCC.g:296:56: ^( NEXT_ ( trans )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(NEXT_, "NEXT_")
                , root_1)

                # ProtoCC.g:296:64: ( trans )*
                while stream_trans.hasNext():
                    self._adaptor.addChild(root_1, stream_trans.nextTree())


                stream_trans.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "next_trans"


    class next_break_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "next_break"
    # ProtoCC.g:298:5: next_break : BREAK SEMICOLON -> ^( BREAK_ ) ;
    def next_break(self, ):
        retval = self.next_break_return()
        retval.start = self.input.LT(1)


        root_0 = None

        BREAK222 = None
        SEMICOLON223 = None

        BREAK222_tree = None
        SEMICOLON223_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_BREAK = RewriteRuleTokenStream(self._adaptor, "token BREAK")

        try:
            try:
                # ProtoCC.g:298:16: ( BREAK SEMICOLON -> ^( BREAK_ ) )
                # ProtoCC.g:298:18: BREAK SEMICOLON
                pass 
                BREAK222 = self.match(self.input, BREAK, self.FOLLOW_BREAK_in_next_break2623) 
                stream_BREAK.add(BREAK222)


                SEMICOLON223 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_next_break2625) 
                stream_SEMICOLON.add(SEMICOLON223)


                # AST Rewrite
                # elements: 
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 298:34: -> ^( BREAK_ )
                # ProtoCC.g:298:37: ^( BREAK_ )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(BREAK_, "BREAK_")
                , root_1)

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "next_break"


    class expressions_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "expressions"
    # ProtoCC.g:301:1: expressions : ( assignment | conditional | object_block | set_block | internal_event_block | msg_stall | set_access | undefine );
    def expressions(self, ):
        retval = self.expressions_return()
        retval.start = self.input.LT(1)


        root_0 = None

        assignment224 = None
        conditional225 = None
        object_block226 = None
        set_block227 = None
        internal_event_block228 = None
        msg_stall229 = None
        set_access230 = None
        undefine231 = None


        try:
            try:
                # ProtoCC.g:301:13: ( assignment | conditional | object_block | set_block | internal_event_block | msg_stall | set_access | undefine )
                alt37 = 8
                LA37 = self.input.LA(1)
                if LA37 in {ID}:
                    LA37 = self.input.LA(2)
                    if LA37 in {DOT}:
                        LA37_8 = self.input.LA(3)

                        if (LA37_8 in {ID, NID}) :
                            alt37 = 3
                        elif (LA37_8 in {136, 138, 140, 141, 142, 148}) :
                            alt37 = 4
                        else:
                            nvae = NoViableAltException("", 37, 8, self.input)

                            raise nvae


                    elif LA37 in {EQUALSIGN}:
                        alt37 = 1
                    elif LA37 in {SEMICOLON}:
                        alt37 = 3
                    else:
                        nvae = NoViableAltException("", 37, 1, self.input)

                        raise nvae


                elif LA37 in {IF}:
                    alt37 = 2
                elif LA37 in {STATE}:
                    alt37 = 1
                elif LA37 in {121}:
                    alt37 = 5
                elif LA37 in {STALL}:
                    alt37 = 6
                elif LA37 in {ACCESS}:
                    alt37 = 7
                elif LA37 in {UNDEF}:
                    alt37 = 8
                else:
                    nvae = NoViableAltException("", 37, 0, self.input)

                    raise nvae


                if alt37 == 1:
                    # ProtoCC.g:301:15: assignment
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_assignment_in_expressions2641)
                    assignment224 = self.assignment()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, assignment224.tree)



                elif alt37 == 2:
                    # ProtoCC.g:301:28: conditional
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_conditional_in_expressions2645)
                    conditional225 = self.conditional()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, conditional225.tree)



                elif alt37 == 3:
                    # ProtoCC.g:301:42: object_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_block_in_expressions2649)
                    object_block226 = self.object_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_block226.tree)



                elif alt37 == 4:
                    # ProtoCC.g:301:57: set_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_block_in_expressions2653)
                    set_block227 = self.set_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_block227.tree)



                elif alt37 == 5:
                    # ProtoCC.g:301:69: internal_event_block
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_internal_event_block_in_expressions2657)
                    internal_event_block228 = self.internal_event_block()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, internal_event_block228.tree)



                elif alt37 == 6:
                    # ProtoCC.g:301:92: msg_stall
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_msg_stall_in_expressions2661)
                    msg_stall229 = self.msg_stall()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, msg_stall229.tree)



                elif alt37 == 7:
                    # ProtoCC.g:301:104: set_access
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_access_in_expressions2665)
                    set_access230 = self.set_access()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_access230.tree)



                elif alt37 == 8:
                    # ProtoCC.g:301:117: undefine
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_undefine_in_expressions2669)
                    undefine231 = self.undefine()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, undefine231.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "expressions"


    class assignment_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "assignment"
    # ProtoCC.g:302:1: assignment : process_finalident EQUALSIGN assign_types SEMICOLON -> ^( ASSIGN_ process_finalident EQUALSIGN assign_types ) ;
    def assignment(self, ):
        retval = self.assignment_return()
        retval.start = self.input.LT(1)


        root_0 = None

        EQUALSIGN233 = None
        SEMICOLON235 = None
        process_finalident232 = None
        assign_types234 = None

        EQUALSIGN233_tree = None
        SEMICOLON235_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_assign_types = RewriteRuleSubtreeStream(self._adaptor, "rule assign_types")
        stream_process_finalident = RewriteRuleSubtreeStream(self._adaptor, "rule process_finalident")
        try:
            try:
                # ProtoCC.g:302:12: ( process_finalident EQUALSIGN assign_types SEMICOLON -> ^( ASSIGN_ process_finalident EQUALSIGN assign_types ) )
                # ProtoCC.g:302:14: process_finalident EQUALSIGN assign_types SEMICOLON
                pass 
                self._state.following.append(self.FOLLOW_process_finalident_in_assignment2676)
                process_finalident232 = self.process_finalident()

                self._state.following.pop()
                stream_process_finalident.add(process_finalident232.tree)


                EQUALSIGN233 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_assignment2678) 
                stream_EQUALSIGN.add(EQUALSIGN233)


                self._state.following.append(self.FOLLOW_assign_types_in_assignment2680)
                assign_types234 = self.assign_types()

                self._state.following.pop()
                stream_assign_types.add(assign_types234.tree)


                SEMICOLON235 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_assignment2682) 
                stream_SEMICOLON.add(SEMICOLON235)


                # AST Rewrite
                # elements: process_finalident, assign_types, EQUALSIGN
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 302:65: -> ^( ASSIGN_ process_finalident EQUALSIGN assign_types )
                # ProtoCC.g:302:68: ^( ASSIGN_ process_finalident EQUALSIGN assign_types )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ASSIGN_, "ASSIGN_")
                , root_1)

                self._adaptor.addChild(root_1, stream_process_finalident.nextTree())

                self._adaptor.addChild(root_1, 
                stream_EQUALSIGN.nextNode()
                )

                self._adaptor.addChild(root_1, stream_assign_types.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "assignment"


    class assign_types_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "assign_types"
    # ProtoCC.g:303:5: assign_types : ( object_expr | message_constr | math_op | set_func | INT | BOOL | NID );
    def assign_types(self, ):
        retval = self.assign_types_return()
        retval.start = self.input.LT(1)


        root_0 = None

        INT240 = None
        BOOL241 = None
        NID242 = None
        object_expr236 = None
        message_constr237 = None
        math_op238 = None
        set_func239 = None

        INT240_tree = None
        BOOL241_tree = None
        NID242_tree = None

        try:
            try:
                # ProtoCC.g:303:18: ( object_expr | message_constr | math_op | set_func | INT | BOOL | NID )
                alt38 = 7
                LA38 = self.input.LA(1)
                if LA38 in {ID}:
                    LA38 = self.input.LA(2)
                    if LA38 in {DOT}:
                        LA38_5 = self.input.LA(3)

                        if (LA38_5 in {ID, NID}) :
                            alt38 = 1
                        elif (LA38_5 in {136, 138, 140, 141, 142, 148}) :
                            alt38 = 4
                        else:
                            nvae = NoViableAltException("", 38, 5, self.input)

                            raise nvae


                    elif LA38 in {OBRACE}:
                        alt38 = 2
                    elif LA38 in {SEMICOLON}:
                        alt38 = 1
                    elif LA38 in {MINUS, PLUS}:
                        alt38 = 3
                    else:
                        nvae = NoViableAltException("", 38, 1, self.input)

                        raise nvae


                elif LA38 in {INT}:
                    LA38_2 = self.input.LA(2)

                    if (LA38_2 in {MINUS, PLUS}) :
                        alt38 = 3
                    elif (LA38_2 == SEMICOLON) :
                        alt38 = 5
                    else:
                        nvae = NoViableAltException("", 38, 2, self.input)

                        raise nvae


                elif LA38 in {BOOL}:
                    alt38 = 6
                elif LA38 in {NID}:
                    alt38 = 7
                else:
                    nvae = NoViableAltException("", 38, 0, self.input)

                    raise nvae


                if alt38 == 1:
                    # ProtoCC.g:303:20: object_expr
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_expr_in_assign_types2704)
                    object_expr236 = self.object_expr()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_expr236.tree)



                elif alt38 == 2:
                    # ProtoCC.g:303:34: message_constr
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_message_constr_in_assign_types2708)
                    message_constr237 = self.message_constr()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, message_constr237.tree)



                elif alt38 == 3:
                    # ProtoCC.g:303:51: math_op
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_math_op_in_assign_types2712)
                    math_op238 = self.math_op()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, math_op238.tree)



                elif alt38 == 4:
                    # ProtoCC.g:303:61: set_func
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_func_in_assign_types2716)
                    set_func239 = self.set_func()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_func239.tree)



                elif alt38 == 5:
                    # ProtoCC.g:303:72: INT
                    pass 
                    root_0 = self._adaptor.nil()


                    INT240 = self.match(self.input, INT, self.FOLLOW_INT_in_assign_types2720)
                    INT240_tree = self._adaptor.createWithPayload(INT240)
                    self._adaptor.addChild(root_0, INT240_tree)




                elif alt38 == 6:
                    # ProtoCC.g:303:78: BOOL
                    pass 
                    root_0 = self._adaptor.nil()


                    BOOL241 = self.match(self.input, BOOL, self.FOLLOW_BOOL_in_assign_types2724)
                    BOOL241_tree = self._adaptor.createWithPayload(BOOL241)
                    self._adaptor.addChild(root_0, BOOL241_tree)




                elif alt38 == 7:
                    # ProtoCC.g:303:85: NID
                    pass 
                    root_0 = self._adaptor.nil()


                    NID242 = self.match(self.input, NID, self.FOLLOW_NID_in_assign_types2728)
                    NID242_tree = self._adaptor.createWithPayload(NID242)
                    self._adaptor.addChild(root_0, NID242_tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "assign_types"


    class math_op_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "math_op"
    # ProtoCC.g:304:5: math_op : val_range ( PLUS | MINUS ) val_range ;
    def math_op(self, ):
        retval = self.math_op_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set244 = None
        val_range243 = None
        val_range245 = None

        set244_tree = None

        try:
            try:
                # ProtoCC.g:304:13: ( val_range ( PLUS | MINUS ) val_range )
                # ProtoCC.g:304:15: val_range ( PLUS | MINUS ) val_range
                pass 
                root_0 = self._adaptor.nil()


                self._state.following.append(self.FOLLOW_val_range_in_math_op2739)
                val_range243 = self.val_range()

                self._state.following.pop()
                self._adaptor.addChild(root_0, val_range243.tree)


                set244 = self.input.LT(1)

                if self.input.LA(1) in {MINUS, PLUS}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set244))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse



                self._state.following.append(self.FOLLOW_val_range_in_math_op2749)
                val_range245 = self.val_range()

                self._state.following.pop()
                self._adaptor.addChild(root_0, val_range245.tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "math_op"


    class msg_stall_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "msg_stall"
    # ProtoCC.g:305:1: msg_stall : STALL SEMICOLON -> ^( STALL_ ) ;
    def msg_stall(self, ):
        retval = self.msg_stall_return()
        retval.start = self.input.LT(1)


        root_0 = None

        STALL246 = None
        SEMICOLON247 = None

        STALL246_tree = None
        SEMICOLON247_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_STALL = RewriteRuleTokenStream(self._adaptor, "token STALL")

        try:
            try:
                # ProtoCC.g:305:10: ( STALL SEMICOLON -> ^( STALL_ ) )
                # ProtoCC.g:305:12: STALL SEMICOLON
                pass 
                STALL246 = self.match(self.input, STALL, self.FOLLOW_STALL_in_msg_stall2755) 
                stream_STALL.add(STALL246)


                SEMICOLON247 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_msg_stall2757) 
                stream_SEMICOLON.add(SEMICOLON247)


                # AST Rewrite
                # elements: 
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 305:28: -> ^( STALL_ )
                # ProtoCC.g:305:31: ^( STALL_ )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(STALL_, "STALL_")
                , root_1)

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "msg_stall"


    class set_access_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "set_access"
    # ProtoCC.g:306:1: set_access : ACCESS SEMICOLON -> ^( ACCESS_ ACCESS ) ;
    def set_access(self, ):
        retval = self.set_access_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ACCESS248 = None
        SEMICOLON249 = None

        ACCESS248_tree = None
        SEMICOLON249_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ACCESS = RewriteRuleTokenStream(self._adaptor, "token ACCESS")

        try:
            try:
                # ProtoCC.g:306:11: ( ACCESS SEMICOLON -> ^( ACCESS_ ACCESS ) )
                # ProtoCC.g:306:13: ACCESS SEMICOLON
                pass 
                ACCESS248 = self.match(self.input, ACCESS, self.FOLLOW_ACCESS_in_set_access2769) 
                stream_ACCESS.add(ACCESS248)


                SEMICOLON249 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_set_access2771) 
                stream_SEMICOLON.add(SEMICOLON249)


                # AST Rewrite
                # elements: ACCESS
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 306:30: -> ^( ACCESS_ ACCESS )
                # ProtoCC.g:306:33: ^( ACCESS_ ACCESS )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(ACCESS_, "ACCESS_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ACCESS.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "set_access"


    class undefine_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "undefine"
    # ProtoCC.g:307:1: undefine : UNDEF ID SEMICOLON -> ^( UNDEF_ ID ) ;
    def undefine(self, ):
        retval = self.undefine_return()
        retval.start = self.input.LT(1)


        root_0 = None

        UNDEF250 = None
        ID251 = None
        SEMICOLON252 = None

        UNDEF250_tree = None
        ID251_tree = None
        SEMICOLON252_tree = None
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_UNDEF = RewriteRuleTokenStream(self._adaptor, "token UNDEF")

        try:
            try:
                # ProtoCC.g:307:9: ( UNDEF ID SEMICOLON -> ^( UNDEF_ ID ) )
                # ProtoCC.g:307:11: UNDEF ID SEMICOLON
                pass 
                UNDEF250 = self.match(self.input, UNDEF, self.FOLLOW_UNDEF_in_undefine2785) 
                stream_UNDEF.add(UNDEF250)


                ID251 = self.match(self.input, ID, self.FOLLOW_ID_in_undefine2787) 
                stream_ID.add(ID251)


                SEMICOLON252 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_undefine2789) 
                stream_SEMICOLON.add(SEMICOLON252)


                # AST Rewrite
                # elements: ID
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 307:30: -> ^( UNDEF_ ID )
                # ProtoCC.g:307:33: ^( UNDEF_ ID )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(UNDEF_, "UNDEF_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "undefine"


    class conditional_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "conditional"
    # ProtoCC.g:310:1: conditional : ( if_stmt | ifnot_stmt );
    def conditional(self, ):
        retval = self.conditional_return()
        retval.start = self.input.LT(1)


        root_0 = None

        if_stmt253 = None
        ifnot_stmt254 = None


        try:
            try:
                # ProtoCC.g:310:12: ( if_stmt | ifnot_stmt )
                alt39 = 2
                LA39_0 = self.input.LA(1)

                if (LA39_0 == IF) :
                    LA39_1 = self.input.LA(2)

                    if (LA39_1 == NEG) :
                        alt39 = 2
                    elif (LA39_1 in {BOOL, ID, INT, NID, OBRACE}) :
                        alt39 = 1
                    else:
                        nvae = NoViableAltException("", 39, 1, self.input)

                        raise nvae


                else:
                    nvae = NoViableAltException("", 39, 0, self.input)

                    raise nvae


                if alt39 == 1:
                    # ProtoCC.g:310:14: if_stmt
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_if_stmt_in_conditional2806)
                    if_stmt253 = self.if_stmt()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, if_stmt253.tree)



                elif alt39 == 2:
                    # ProtoCC.g:310:24: ifnot_stmt
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_ifnot_stmt_in_conditional2810)
                    ifnot_stmt254 = self.ifnot_stmt()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, ifnot_stmt254.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "conditional"


    class if_stmt_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "if_stmt"
    # ProtoCC.g:311:5: if_stmt : IF cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )* -> {t_else}? ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ( else_expression )* ENDIF_ ) ) -> ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ENDIF_ ) ) ;
    def if_stmt(self, ):
        retval = self.if_stmt_return()
        retval.start = self.input.LT(1)


        root_0 = None

        IF255 = None
        OCBRACE257 = None
        CCBRACE259 = None
        ELSE260 = None
        OCBRACE261 = None
        CCBRACE263 = None
        cond_comb256 = None
        if_expression258 = None
        else_expression262 = None

        IF255_tree = None
        OCBRACE257_tree = None
        CCBRACE259_tree = None
        ELSE260_tree = None
        OCBRACE261_tree = None
        CCBRACE263_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_ELSE = RewriteRuleTokenStream(self._adaptor, "token ELSE")
        stream_IF = RewriteRuleTokenStream(self._adaptor, "token IF")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_else_expression = RewriteRuleSubtreeStream(self._adaptor, "rule else_expression")
        stream_if_expression = RewriteRuleSubtreeStream(self._adaptor, "rule if_expression")
        stream_cond_comb = RewriteRuleSubtreeStream(self._adaptor, "rule cond_comb")
        t_else = 0
        try:
            try:
                # ProtoCC.g:312:5: ( IF cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )* -> {t_else}? ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ( else_expression )* ENDIF_ ) ) -> ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ENDIF_ ) ) )
                # ProtoCC.g:312:7: IF cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )*
                pass 
                IF255 = self.match(self.input, IF, self.FOLLOW_IF_in_if_stmt2829) 
                stream_IF.add(IF255)


                self._state.following.append(self.FOLLOW_cond_comb_in_if_stmt2831)
                cond_comb256 = self.cond_comb()

                self._state.following.pop()
                stream_cond_comb.add(cond_comb256.tree)


                OCBRACE257 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_if_stmt2833) 
                stream_OCBRACE.add(OCBRACE257)


                self._state.following.append(self.FOLLOW_if_expression_in_if_stmt2835)
                if_expression258 = self.if_expression()

                self._state.following.pop()
                stream_if_expression.add(if_expression258.tree)


                CCBRACE259 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_if_stmt2837) 
                stream_CCBRACE.add(CCBRACE259)


                # ProtoCC.g:313:5: ( ELSE OCBRACE else_expression CCBRACE )*
                while True: #loop40
                    alt40 = 2
                    LA40_0 = self.input.LA(1)

                    if (LA40_0 == ELSE) :
                        alt40 = 1


                    if alt40 == 1:
                        # ProtoCC.g:313:6: ELSE OCBRACE else_expression CCBRACE
                        pass 
                        ELSE260 = self.match(self.input, ELSE, self.FOLLOW_ELSE_in_if_stmt2844) 
                        stream_ELSE.add(ELSE260)


                        #action start
                        t_else=1
                        #action end


                        OCBRACE261 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_if_stmt2848) 
                        stream_OCBRACE.add(OCBRACE261)


                        self._state.following.append(self.FOLLOW_else_expression_in_if_stmt2850)
                        else_expression262 = self.else_expression()

                        self._state.following.pop()
                        stream_else_expression.add(else_expression262.tree)


                        CCBRACE263 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_if_stmt2852) 
                        stream_CCBRACE.add(CCBRACE263)



                    else:
                        break #loop40


                # AST Rewrite
                # elements: cond_comb, cond_comb, if_expression, cond_comb, else_expression, if_expression, cond_comb
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                if t_else:
                    # 314:5: -> {t_else}? ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ( else_expression )* ENDIF_ ) )
                    # ProtoCC.g:314:18: ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ( else_expression )* ENDIF_ ) )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IFELSE_, "IFELSE_")
                    , root_1)

                    # ProtoCC.g:314:28: ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:314:34: ^( COND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(COND_, "COND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:314:53: ( if_expression )*
                    while stream_if_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_if_expression.nextTree())


                    stream_if_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    # ProtoCC.g:314:76: ^( IF_ ^( NCOND_ cond_comb ) ( else_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:314:82: ^( NCOND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(NCOND_, "NCOND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:314:102: ( else_expression )*
                    while stream_else_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_else_expression.nextTree())


                    stream_else_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    self._adaptor.addChild(root_0, root_1)



                else: 
                    # 315:5: -> ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ENDIF_ ) )
                    # ProtoCC.g:315:8: ^( IFELSE_ ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( NCOND_ cond_comb ) ENDIF_ ) )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IFELSE_, "IFELSE_")
                    , root_1)

                    # ProtoCC.g:315:18: ^( IF_ ^( COND_ cond_comb ) ( if_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:315:24: ^( COND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(COND_, "COND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:315:43: ( if_expression )*
                    while stream_if_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_if_expression.nextTree())


                    stream_if_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    # ProtoCC.g:315:66: ^( IF_ ^( NCOND_ cond_comb ) ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:315:72: ^( NCOND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(NCOND_, "NCOND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    self._adaptor.addChild(root_0, root_1)



                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "if_stmt"


    class ifnot_stmt_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "ifnot_stmt"
    # ProtoCC.g:318:5: ifnot_stmt : IF NEG cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )* -> {t_else}? ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ( else_expression )* ENDIF_ ) ) -> ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ENDIF_ ) ) ;
    def ifnot_stmt(self, ):
        retval = self.ifnot_stmt_return()
        retval.start = self.input.LT(1)


        root_0 = None

        IF264 = None
        NEG265 = None
        OCBRACE267 = None
        CCBRACE269 = None
        ELSE270 = None
        OCBRACE271 = None
        CCBRACE273 = None
        cond_comb266 = None
        if_expression268 = None
        else_expression272 = None

        IF264_tree = None
        NEG265_tree = None
        OCBRACE267_tree = None
        CCBRACE269_tree = None
        ELSE270_tree = None
        OCBRACE271_tree = None
        CCBRACE273_tree = None
        stream_NEG = RewriteRuleTokenStream(self._adaptor, "token NEG")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_ELSE = RewriteRuleTokenStream(self._adaptor, "token ELSE")
        stream_IF = RewriteRuleTokenStream(self._adaptor, "token IF")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_else_expression = RewriteRuleSubtreeStream(self._adaptor, "rule else_expression")
        stream_if_expression = RewriteRuleSubtreeStream(self._adaptor, "rule if_expression")
        stream_cond_comb = RewriteRuleSubtreeStream(self._adaptor, "rule cond_comb")
        t_else = 0
        try:
            try:
                # ProtoCC.g:319:5: ( IF NEG cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )* -> {t_else}? ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ( else_expression )* ENDIF_ ) ) -> ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ENDIF_ ) ) )
                # ProtoCC.g:319:7: IF NEG cond_comb OCBRACE if_expression CCBRACE ( ELSE OCBRACE else_expression CCBRACE )*
                pass 
                IF264 = self.match(self.input, IF, self.FOLLOW_IF_in_ifnot_stmt2958) 
                stream_IF.add(IF264)


                NEG265 = self.match(self.input, NEG, self.FOLLOW_NEG_in_ifnot_stmt2960) 
                stream_NEG.add(NEG265)


                self._state.following.append(self.FOLLOW_cond_comb_in_ifnot_stmt2962)
                cond_comb266 = self.cond_comb()

                self._state.following.pop()
                stream_cond_comb.add(cond_comb266.tree)


                OCBRACE267 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_ifnot_stmt2964) 
                stream_OCBRACE.add(OCBRACE267)


                self._state.following.append(self.FOLLOW_if_expression_in_ifnot_stmt2966)
                if_expression268 = self.if_expression()

                self._state.following.pop()
                stream_if_expression.add(if_expression268.tree)


                CCBRACE269 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_ifnot_stmt2968) 
                stream_CCBRACE.add(CCBRACE269)


                # ProtoCC.g:320:5: ( ELSE OCBRACE else_expression CCBRACE )*
                while True: #loop41
                    alt41 = 2
                    LA41_0 = self.input.LA(1)

                    if (LA41_0 == ELSE) :
                        alt41 = 1


                    if alt41 == 1:
                        # ProtoCC.g:320:6: ELSE OCBRACE else_expression CCBRACE
                        pass 
                        ELSE270 = self.match(self.input, ELSE, self.FOLLOW_ELSE_in_ifnot_stmt2975) 
                        stream_ELSE.add(ELSE270)


                        #action start
                        t_else=1
                        #action end


                        OCBRACE271 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_ifnot_stmt2979) 
                        stream_OCBRACE.add(OCBRACE271)


                        self._state.following.append(self.FOLLOW_else_expression_in_ifnot_stmt2981)
                        else_expression272 = self.else_expression()

                        self._state.following.pop()
                        stream_else_expression.add(else_expression272.tree)


                        CCBRACE273 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_ifnot_stmt2983) 
                        stream_CCBRACE.add(CCBRACE273)



                    else:
                        break #loop41


                # AST Rewrite
                # elements: cond_comb, if_expression, if_expression, cond_comb, else_expression, cond_comb, cond_comb
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                if t_else:
                    # 321:5: -> {t_else}? ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ( else_expression )* ENDIF_ ) )
                    # ProtoCC.g:321:18: ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ( else_expression )* ENDIF_ ) )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IFELSE_, "IFELSE_")
                    , root_1)

                    # ProtoCC.g:321:28: ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:321:34: ^( NCOND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(NCOND_, "NCOND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:321:54: ( if_expression )*
                    while stream_if_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_if_expression.nextTree())


                    stream_if_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    # ProtoCC.g:321:77: ^( IF_ ^( COND_ cond_comb ) ( else_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:321:83: ^( COND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(COND_, "COND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:321:102: ( else_expression )*
                    while stream_else_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_else_expression.nextTree())


                    stream_else_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    self._adaptor.addChild(root_0, root_1)



                else: 
                    # 322:5: -> ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ENDIF_ ) )
                    # ProtoCC.g:322:8: ^( IFELSE_ ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ ) ^( IF_ ^( COND_ cond_comb ) ENDIF_ ) )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IFELSE_, "IFELSE_")
                    , root_1)

                    # ProtoCC.g:322:18: ^( IF_ ^( NCOND_ cond_comb ) ( if_expression )* ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:322:24: ^( NCOND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(NCOND_, "NCOND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    # ProtoCC.g:322:44: ( if_expression )*
                    while stream_if_expression.hasNext():
                        self._adaptor.addChild(root_2, stream_if_expression.nextTree())


                    stream_if_expression.reset();

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    # ProtoCC.g:322:67: ^( IF_ ^( COND_ cond_comb ) ENDIF_ )
                    root_2 = self._adaptor.nil()
                    root_2 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(IF_, "IF_")
                    , root_2)

                    # ProtoCC.g:322:73: ^( COND_ cond_comb )
                    root_3 = self._adaptor.nil()
                    root_3 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(COND_, "COND_")
                    , root_3)

                    self._adaptor.addChild(root_3, stream_cond_comb.nextTree())

                    self._adaptor.addChild(root_2, root_3)

                    self._adaptor.addChild(root_2, 
                    self._adaptor.createFromType(ENDIF_, "ENDIF_")
                    )

                    self._adaptor.addChild(root_1, root_2)

                    self._adaptor.addChild(root_0, root_1)



                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "ifnot_stmt"


    class if_expression_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "if_expression"
    # ProtoCC.g:325:9: if_expression : ( exprwbreak )* ;
    def if_expression(self, ):
        retval = self.if_expression_return()
        retval.start = self.input.LT(1)


        root_0 = None

        exprwbreak274 = None


        try:
            try:
                # ProtoCC.g:325:22: ( ( exprwbreak )* )
                # ProtoCC.g:325:24: ( exprwbreak )*
                pass 
                root_0 = self._adaptor.nil()


                # ProtoCC.g:325:24: ( exprwbreak )*
                while True: #loop42
                    alt42 = 2
                    LA42_0 = self.input.LA(1)

                    if (LA42_0 in {ACCESS, AWAIT, BREAK, ID, IF, STALL, STATE, UNDEF, 121}) :
                        alt42 = 1


                    if alt42 == 1:
                        # ProtoCC.g:325:24: exprwbreak
                        pass 
                        self._state.following.append(self.FOLLOW_exprwbreak_in_if_expression3084)
                        exprwbreak274 = self.exprwbreak()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, exprwbreak274.tree)



                    else:
                        break #loop42




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "if_expression"


    class else_expression_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "else_expression"
    # ProtoCC.g:326:9: else_expression : ( exprwbreak )* ;
    def else_expression(self, ):
        retval = self.else_expression_return()
        retval.start = self.input.LT(1)


        root_0 = None

        exprwbreak275 = None


        try:
            try:
                # ProtoCC.g:326:24: ( ( exprwbreak )* )
                # ProtoCC.g:326:26: ( exprwbreak )*
                pass 
                root_0 = self._adaptor.nil()


                # ProtoCC.g:326:26: ( exprwbreak )*
                while True: #loop43
                    alt43 = 2
                    LA43_0 = self.input.LA(1)

                    if (LA43_0 in {ACCESS, AWAIT, BREAK, ID, IF, STALL, STATE, UNDEF, 121}) :
                        alt43 = 1


                    if alt43 == 1:
                        # ProtoCC.g:326:26: exprwbreak
                        pass 
                        self._state.following.append(self.FOLLOW_exprwbreak_in_else_expression3099)
                        exprwbreak275 = self.exprwbreak()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, exprwbreak275.tree)



                    else:
                        break #loop43




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "else_expression"


    class exprwbreak_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "exprwbreak"
    # ProtoCC.g:327:9: exprwbreak : ( expressions | network_send | network_mcast | network_bcast | transaction | next_break );
    def exprwbreak(self, ):
        retval = self.exprwbreak_return()
        retval.start = self.input.LT(1)


        root_0 = None

        expressions276 = None
        network_send277 = None
        network_mcast278 = None
        network_bcast279 = None
        transaction280 = None
        next_break281 = None


        try:
            try:
                # ProtoCC.g:327:19: ( expressions | network_send | network_mcast | network_bcast | transaction | next_break )
                alt44 = 6
                LA44 = self.input.LA(1)
                if LA44 in {ID}:
                    LA44_1 = self.input.LA(2)

                    if (LA44_1 == DOT) :
                        LA44 = self.input.LA(3)
                        if LA44 in {ID, NID, 136, 138, 140, 141, 142, 148}:
                            alt44 = 1
                        elif LA44 in {132, 147}:
                            alt44 = 2
                        elif LA44 in {123, 143}:
                            alt44 = 3
                        elif LA44 in {118, 137}:
                            alt44 = 4
                        else:
                            nvae = NoViableAltException("", 44, 10, self.input)

                            raise nvae


                    elif (LA44_1 in {EQUALSIGN, SEMICOLON}) :
                        alt44 = 1
                    else:
                        nvae = NoViableAltException("", 44, 1, self.input)

                        raise nvae


                elif LA44 in {ACCESS, IF, STALL, STATE, UNDEF, 121}:
                    alt44 = 1
                elif LA44 in {AWAIT}:
                    alt44 = 5
                elif LA44 in {BREAK}:
                    alt44 = 6
                else:
                    nvae = NoViableAltException("", 44, 0, self.input)

                    raise nvae


                if alt44 == 1:
                    # ProtoCC.g:327:21: expressions
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_expressions_in_exprwbreak3114)
                    expressions276 = self.expressions()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, expressions276.tree)



                elif alt44 == 2:
                    # ProtoCC.g:327:35: network_send
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_send_in_exprwbreak3118)
                    network_send277 = self.network_send()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_send277.tree)



                elif alt44 == 3:
                    # ProtoCC.g:327:50: network_mcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_mcast_in_exprwbreak3122)
                    network_mcast278 = self.network_mcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_mcast278.tree)



                elif alt44 == 4:
                    # ProtoCC.g:327:66: network_bcast
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_network_bcast_in_exprwbreak3126)
                    network_bcast279 = self.network_bcast()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, network_bcast279.tree)



                elif alt44 == 5:
                    # ProtoCC.g:327:82: transaction
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_transaction_in_exprwbreak3130)
                    transaction280 = self.transaction()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, transaction280.tree)



                elif alt44 == 6:
                    # ProtoCC.g:327:96: next_break
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_next_break_in_exprwbreak3134)
                    next_break281 = self.next_break()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, next_break281.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "exprwbreak"


    class cond_comb_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cond_comb"
    # ProtoCC.g:328:9: cond_comb : cond_rel ( combinatorial_operator cond_rel )* ;
    def cond_comb(self, ):
        retval = self.cond_comb_return()
        retval.start = self.input.LT(1)


        root_0 = None

        cond_rel282 = None
        combinatorial_operator283 = None
        cond_rel284 = None


        try:
            try:
                # ProtoCC.g:328:18: ( cond_rel ( combinatorial_operator cond_rel )* )
                # ProtoCC.g:328:20: cond_rel ( combinatorial_operator cond_rel )*
                pass 
                root_0 = self._adaptor.nil()


                self._state.following.append(self.FOLLOW_cond_rel_in_cond_comb3148)
                cond_rel282 = self.cond_rel()

                self._state.following.pop()
                self._adaptor.addChild(root_0, cond_rel282.tree)


                # ProtoCC.g:328:29: ( combinatorial_operator cond_rel )*
                while True: #loop45
                    alt45 = 2
                    LA45_0 = self.input.LA(1)

                    if (LA45_0 in {112, 149}) :
                        alt45 = 1


                    if alt45 == 1:
                        # ProtoCC.g:328:30: combinatorial_operator cond_rel
                        pass 
                        self._state.following.append(self.FOLLOW_combinatorial_operator_in_cond_comb3151)
                        combinatorial_operator283 = self.combinatorial_operator()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, combinatorial_operator283.tree)


                        self._state.following.append(self.FOLLOW_cond_rel_in_cond_comb3153)
                        cond_rel284 = self.cond_rel()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, cond_rel284.tree)



                    else:
                        break #loop45




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cond_comb"


    class cond_rel_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cond_rel"
    # ProtoCC.g:329:9: cond_rel : ( OBRACE )* cond_sel ( CBRACE )* -> cond_sel ;
    def cond_rel(self, ):
        retval = self.cond_rel_return()
        retval.start = self.input.LT(1)


        root_0 = None

        OBRACE285 = None
        CBRACE287 = None
        cond_sel286 = None

        OBRACE285_tree = None
        CBRACE287_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_cond_sel = RewriteRuleSubtreeStream(self._adaptor, "rule cond_sel")
        try:
            try:
                # ProtoCC.g:329:18: ( ( OBRACE )* cond_sel ( CBRACE )* -> cond_sel )
                # ProtoCC.g:329:20: ( OBRACE )* cond_sel ( CBRACE )*
                pass 
                # ProtoCC.g:329:20: ( OBRACE )*
                while True: #loop46
                    alt46 = 2
                    LA46_0 = self.input.LA(1)

                    if (LA46_0 == OBRACE) :
                        alt46 = 1


                    if alt46 == 1:
                        # ProtoCC.g:329:20: OBRACE
                        pass 
                        OBRACE285 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_cond_rel3170) 
                        stream_OBRACE.add(OBRACE285)



                    else:
                        break #loop46


                self._state.following.append(self.FOLLOW_cond_sel_in_cond_rel3173)
                cond_sel286 = self.cond_sel()

                self._state.following.pop()
                stream_cond_sel.add(cond_sel286.tree)


                # ProtoCC.g:329:37: ( CBRACE )*
                while True: #loop47
                    alt47 = 2
                    LA47_0 = self.input.LA(1)

                    if (LA47_0 == CBRACE) :
                        alt47 = 1


                    if alt47 == 1:
                        # ProtoCC.g:329:37: CBRACE
                        pass 
                        CBRACE287 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_cond_rel3175) 
                        stream_CBRACE.add(CBRACE287)



                    else:
                        break #loop47


                # AST Rewrite
                # elements: cond_sel
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 329:45: -> cond_sel
                self._adaptor.addChild(root_0, stream_cond_sel.nextTree())




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cond_rel"


    class cond_sel_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cond_sel"
    # ProtoCC.g:330:13: cond_sel : cond_type_expr ( relational_operator cond_type_expr )* ;
    def cond_sel(self, ):
        retval = self.cond_sel_return()
        retval.start = self.input.LT(1)


        root_0 = None

        cond_type_expr288 = None
        relational_operator289 = None
        cond_type_expr290 = None


        try:
            try:
                # ProtoCC.g:330:22: ( cond_type_expr ( relational_operator cond_type_expr )* )
                # ProtoCC.g:330:24: cond_type_expr ( relational_operator cond_type_expr )*
                pass 
                root_0 = self._adaptor.nil()


                self._state.following.append(self.FOLLOW_cond_type_expr_in_cond_sel3199)
                cond_type_expr288 = self.cond_type_expr()

                self._state.following.pop()
                self._adaptor.addChild(root_0, cond_type_expr288.tree)


                # ProtoCC.g:330:39: ( relational_operator cond_type_expr )*
                while True: #loop48
                    alt48 = 2
                    LA48_0 = self.input.LA(1)

                    if ((113 <= LA48_0 <= 117) or LA48_0 in {111}) :
                        alt48 = 1


                    if alt48 == 1:
                        # ProtoCC.g:330:40: relational_operator cond_type_expr
                        pass 
                        self._state.following.append(self.FOLLOW_relational_operator_in_cond_sel3202)
                        relational_operator289 = self.relational_operator()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, relational_operator289.tree)


                        self._state.following.append(self.FOLLOW_cond_type_expr_in_cond_sel3204)
                        cond_type_expr290 = self.cond_type_expr()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, cond_type_expr290.tree)



                    else:
                        break #loop48




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cond_sel"


    class cond_type_expr_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cond_type_expr"
    # ProtoCC.g:331:13: cond_type_expr : cond_types ( ( PLUS | MINUS | MULT ) cond_types )* ;
    def cond_type_expr(self, ):
        retval = self.cond_type_expr_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set292 = None
        cond_types291 = None
        cond_types293 = None

        set292_tree = None

        try:
            try:
                # ProtoCC.g:331:27: ( cond_types ( ( PLUS | MINUS | MULT ) cond_types )* )
                # ProtoCC.g:331:29: cond_types ( ( PLUS | MINUS | MULT ) cond_types )*
                pass 
                root_0 = self._adaptor.nil()


                self._state.following.append(self.FOLLOW_cond_types_in_cond_type_expr3224)
                cond_types291 = self.cond_types()

                self._state.following.pop()
                self._adaptor.addChild(root_0, cond_types291.tree)


                # ProtoCC.g:331:40: ( ( PLUS | MINUS | MULT ) cond_types )*
                while True: #loop49
                    alt49 = 2
                    LA49_0 = self.input.LA(1)

                    if (LA49_0 in {MINUS, MULT, PLUS}) :
                        alt49 = 1


                    if alt49 == 1:
                        # ProtoCC.g:331:41: ( PLUS | MINUS | MULT ) cond_types
                        pass 
                        set292 = self.input.LT(1)

                        if self.input.LA(1) in {MINUS, MULT, PLUS}:
                            self.input.consume()
                            self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set292))

                            self._state.errorRecovery = False


                        else:
                            mse = MismatchedSetException(None, self.input)
                            raise mse



                        self._state.following.append(self.FOLLOW_cond_types_in_cond_type_expr3239)
                        cond_types293 = self.cond_types()

                        self._state.following.pop()
                        self._adaptor.addChild(root_0, cond_types293.tree)



                    else:
                        break #loop49




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cond_type_expr"


    class cond_types_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "cond_types"
    # ProtoCC.g:332:13: cond_types : ( object_expr | set_func | INT | BOOL | NID );
    def cond_types(self, ):
        retval = self.cond_types_return()
        retval.start = self.input.LT(1)


        root_0 = None

        INT296 = None
        BOOL297 = None
        NID298 = None
        object_expr294 = None
        set_func295 = None

        INT296_tree = None
        BOOL297_tree = None
        NID298_tree = None

        try:
            try:
                # ProtoCC.g:332:24: ( object_expr | set_func | INT | BOOL | NID )
                alt50 = 5
                LA50 = self.input.LA(1)
                if LA50 in {ID}:
                    LA50_1 = self.input.LA(2)

                    if (LA50_1 == DOT) :
                        LA50_5 = self.input.LA(3)

                        if (LA50_5 in {ID, NID}) :
                            alt50 = 1
                        elif (LA50_5 in {136, 138, 140, 141, 142, 148}) :
                            alt50 = 2
                        else:
                            nvae = NoViableAltException("", 50, 5, self.input)

                            raise nvae


                    elif ((111 <= LA50_1 <= 117) or LA50_1 in {CBRACE, MINUS, MULT, OCBRACE, PLUS, 149}) :
                        alt50 = 1
                    else:
                        nvae = NoViableAltException("", 50, 1, self.input)

                        raise nvae


                elif LA50 in {INT}:
                    alt50 = 3
                elif LA50 in {BOOL}:
                    alt50 = 4
                elif LA50 in {NID}:
                    alt50 = 5
                else:
                    nvae = NoViableAltException("", 50, 0, self.input)

                    raise nvae


                if alt50 == 1:
                    # ProtoCC.g:332:26: object_expr
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_object_expr_in_cond_types3260)
                    object_expr294 = self.object_expr()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, object_expr294.tree)



                elif alt50 == 2:
                    # ProtoCC.g:332:40: set_func
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_set_func_in_cond_types3264)
                    set_func295 = self.set_func()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, set_func295.tree)



                elif alt50 == 3:
                    # ProtoCC.g:332:51: INT
                    pass 
                    root_0 = self._adaptor.nil()


                    INT296 = self.match(self.input, INT, self.FOLLOW_INT_in_cond_types3268)
                    INT296_tree = self._adaptor.createWithPayload(INT296)
                    self._adaptor.addChild(root_0, INT296_tree)




                elif alt50 == 4:
                    # ProtoCC.g:332:57: BOOL
                    pass 
                    root_0 = self._adaptor.nil()


                    BOOL297 = self.match(self.input, BOOL, self.FOLLOW_BOOL_in_cond_types3272)
                    BOOL297_tree = self._adaptor.createWithPayload(BOOL297)
                    self._adaptor.addChild(root_0, BOOL297_tree)




                elif alt50 == 5:
                    # ProtoCC.g:332:64: NID
                    pass 
                    root_0 = self._adaptor.nil()


                    NID298 = self.match(self.input, NID, self.FOLLOW_NID_in_cond_types3276)
                    NID298_tree = self._adaptor.createWithPayload(NID298)
                    self._adaptor.addChild(root_0, NID298_tree)




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "cond_types"


    class policy_op_type_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_op_type"
    # ProtoCC.g:336:1: policy_op_type : ( 'Rd' | 'Wr' | 'RdWr' | 'None' );
    def policy_op_type(self, ):
        retval = self.policy_op_type_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set299 = None

        set299_tree = None

        try:
            try:
                # ProtoCC.g:336:15: ( 'Rd' | 'Wr' | 'RdWr' | 'None' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set299 = self.input.LT(1)

                if self.input.LA(1) in {125, 129, 130, 134}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set299))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_op_type"


    class policy_op_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_op"
    # ProtoCC.g:337:1: policy_op : ( ( policy_op_type ( '|' policy_op_type )* ) -> ^( POLICY_OP_ ( policy_op_type )+ ) | '_' -> ^( POLICY_OP_ '_' ) );
    def policy_op(self, ):
        retval = self.policy_op_return()
        retval.start = self.input.LT(1)


        root_0 = None

        char_literal301 = None
        char_literal303 = None
        policy_op_type300 = None
        policy_op_type302 = None

        char_literal301_tree = None
        char_literal303_tree = None
        stream_135 = RewriteRuleTokenStream(self._adaptor, "token 135")
        stream_149 = RewriteRuleTokenStream(self._adaptor, "token 149")
        stream_policy_op_type = RewriteRuleSubtreeStream(self._adaptor, "rule policy_op_type")
        try:
            try:
                # ProtoCC.g:338:3: ( ( policy_op_type ( '|' policy_op_type )* ) -> ^( POLICY_OP_ ( policy_op_type )+ ) | '_' -> ^( POLICY_OP_ '_' ) )
                alt52 = 2
                LA52_0 = self.input.LA(1)

                if (LA52_0 in {125, 129, 130, 134}) :
                    alt52 = 1
                elif (LA52_0 == 135) :
                    alt52 = 2
                else:
                    nvae = NoViableAltException("", 52, 0, self.input)

                    raise nvae


                if alt52 == 1:
                    # ProtoCC.g:338:5: ( policy_op_type ( '|' policy_op_type )* )
                    pass 
                    # ProtoCC.g:338:5: ( policy_op_type ( '|' policy_op_type )* )
                    # ProtoCC.g:338:6: policy_op_type ( '|' policy_op_type )*
                    pass 
                    self._state.following.append(self.FOLLOW_policy_op_type_in_policy_op3308)
                    policy_op_type300 = self.policy_op_type()

                    self._state.following.pop()
                    stream_policy_op_type.add(policy_op_type300.tree)


                    # ProtoCC.g:338:21: ( '|' policy_op_type )*
                    while True: #loop51
                        alt51 = 2
                        LA51_0 = self.input.LA(1)

                        if (LA51_0 == 149) :
                            alt51 = 1


                        if alt51 == 1:
                            # ProtoCC.g:338:22: '|' policy_op_type
                            pass 
                            char_literal301 = self.match(self.input, 149, self.FOLLOW_149_in_policy_op3311) 
                            stream_149.add(char_literal301)


                            self._state.following.append(self.FOLLOW_policy_op_type_in_policy_op3313)
                            policy_op_type302 = self.policy_op_type()

                            self._state.following.pop()
                            stream_policy_op_type.add(policy_op_type302.tree)



                        else:
                            break #loop51





                    # AST Rewrite
                    # elements: policy_op_type
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 338:44: -> ^( POLICY_OP_ ( policy_op_type )+ )
                    # ProtoCC.g:338:47: ^( POLICY_OP_ ( policy_op_type )+ )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_OP_, "POLICY_OP_")
                    , root_1)

                    # ProtoCC.g:338:60: ( policy_op_type )+
                    if not (stream_policy_op_type.hasNext()):
                        raise RewriteEarlyExitException()

                    while stream_policy_op_type.hasNext():
                        self._adaptor.addChild(root_1, stream_policy_op_type.nextTree())


                    stream_policy_op_type.reset()

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                elif alt52 == 2:
                    # ProtoCC.g:339:4: '_'
                    pass 
                    char_literal303 = self.match(self.input, 135, self.FOLLOW_135_in_policy_op3330) 
                    stream_135.add(char_literal303)


                    # AST Rewrite
                    # elements: 135
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 339:43: -> ^( POLICY_OP_ '_' )
                    # ProtoCC.g:339:46: ^( POLICY_OP_ '_' )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_OP_, "POLICY_OP_")
                    , root_1)

                    self._adaptor.addChild(root_1, 
                    stream_135.nextNode()
                    )

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_op"


    class policy_data_type_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_data_type"
    # ProtoCC.g:342:1: policy_data_type : ( 'Dirty' | 'Clean' | 'P' | 'NP' | 'None' );
    def policy_data_type(self, ):
        retval = self.policy_data_type_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set304 = None

        set304_tree = None

        try:
            try:
                # ProtoCC.g:342:17: ( 'Dirty' | 'Clean' | 'P' | 'NP' | 'None' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set304 = self.input.LT(1)

                if self.input.LA(1) in {119, 120, 124, 125, 127}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set304))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_data_type"


    class policy_data_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_data"
    # ProtoCC.g:343:1: policy_data : ( ( policy_data_type ( '|' policy_data_type )* ) -> ^( POLICY_DATA_ ( policy_data_type )+ ) | '_' -> ^( POLICY_DATA_ '_' ) );
    def policy_data(self, ):
        retval = self.policy_data_return()
        retval.start = self.input.LT(1)


        root_0 = None

        char_literal306 = None
        char_literal308 = None
        policy_data_type305 = None
        policy_data_type307 = None

        char_literal306_tree = None
        char_literal308_tree = None
        stream_135 = RewriteRuleTokenStream(self._adaptor, "token 135")
        stream_149 = RewriteRuleTokenStream(self._adaptor, "token 149")
        stream_policy_data_type = RewriteRuleSubtreeStream(self._adaptor, "rule policy_data_type")
        try:
            try:
                # ProtoCC.g:344:3: ( ( policy_data_type ( '|' policy_data_type )* ) -> ^( POLICY_DATA_ ( policy_data_type )+ ) | '_' -> ^( POLICY_DATA_ '_' ) )
                alt54 = 2
                LA54_0 = self.input.LA(1)

                if (LA54_0 in {119, 120, 124, 125, 127}) :
                    alt54 = 1
                elif (LA54_0 == 135) :
                    alt54 = 2
                else:
                    nvae = NoViableAltException("", 54, 0, self.input)

                    raise nvae


                if alt54 == 1:
                    # ProtoCC.g:344:5: ( policy_data_type ( '|' policy_data_type )* )
                    pass 
                    # ProtoCC.g:344:5: ( policy_data_type ( '|' policy_data_type )* )
                    # ProtoCC.g:344:6: policy_data_type ( '|' policy_data_type )*
                    pass 
                    self._state.following.append(self.FOLLOW_policy_data_type_in_policy_data3408)
                    policy_data_type305 = self.policy_data_type()

                    self._state.following.pop()
                    stream_policy_data_type.add(policy_data_type305.tree)


                    # ProtoCC.g:344:23: ( '|' policy_data_type )*
                    while True: #loop53
                        alt53 = 2
                        LA53_0 = self.input.LA(1)

                        if (LA53_0 == 149) :
                            alt53 = 1


                        if alt53 == 1:
                            # ProtoCC.g:344:24: '|' policy_data_type
                            pass 
                            char_literal306 = self.match(self.input, 149, self.FOLLOW_149_in_policy_data3411) 
                            stream_149.add(char_literal306)


                            self._state.following.append(self.FOLLOW_policy_data_type_in_policy_data3413)
                            policy_data_type307 = self.policy_data_type()

                            self._state.following.pop()
                            stream_policy_data_type.add(policy_data_type307.tree)



                        else:
                            break #loop53





                    # AST Rewrite
                    # elements: policy_data_type
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 344:48: -> ^( POLICY_DATA_ ( policy_data_type )+ )
                    # ProtoCC.g:344:51: ^( POLICY_DATA_ ( policy_data_type )+ )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_DATA_, "POLICY_DATA_")
                    , root_1)

                    # ProtoCC.g:344:66: ( policy_data_type )+
                    if not (stream_policy_data_type.hasNext()):
                        raise RewriteEarlyExitException()

                    while stream_policy_data_type.hasNext():
                        self._adaptor.addChild(root_1, stream_policy_data_type.nextTree())


                    stream_policy_data_type.reset()

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                elif alt54 == 2:
                    # ProtoCC.g:345:4: '_'
                    pass 
                    char_literal308 = self.match(self.input, 135, self.FOLLOW_135_in_policy_data3430) 
                    stream_135.add(char_literal308)


                    # AST Rewrite
                    # elements: 135
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 345:47: -> ^( POLICY_DATA_ '_' )
                    # ProtoCC.g:345:50: ^( POLICY_DATA_ '_' )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_DATA_, "POLICY_DATA_")
                    , root_1)

                    self._adaptor.addChild(root_1, 
                    stream_135.nextNode()
                    )

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_data"


    class policy_coh_type_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_coh_type"
    # ProtoCC.g:348:1: policy_coh_type : ( 'coh' | 'nco' );
    def policy_coh_type(self, ):
        retval = self.policy_coh_type_return()
        retval.start = self.input.LT(1)


        root_0 = None

        set309 = None

        set309_tree = None

        try:
            try:
                # ProtoCC.g:348:16: ( 'coh' | 'nco' )
                # ProtoCC.g:
                pass 
                root_0 = self._adaptor.nil()


                set309 = self.input.LT(1)

                if self.input.LA(1) in {139, 144}:
                    self.input.consume()
                    self._adaptor.addChild(root_0, self._adaptor.createWithPayload(set309))

                    self._state.errorRecovery = False


                else:
                    mse = MismatchedSetException(None, self.input)
                    raise mse





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_coh_type"


    class policy_coh_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_coh"
    # ProtoCC.g:349:1: policy_coh : ( ( policy_coh_type ( '|' policy_coh_type )* ) -> ^( POLICY_COH_ ( policy_coh_type )+ ) | '_' -> ^( POLICY_COH_ '_' ) );
    def policy_coh(self, ):
        retval = self.policy_coh_return()
        retval.start = self.input.LT(1)


        root_0 = None

        char_literal311 = None
        char_literal313 = None
        policy_coh_type310 = None
        policy_coh_type312 = None

        char_literal311_tree = None
        char_literal313_tree = None
        stream_135 = RewriteRuleTokenStream(self._adaptor, "token 135")
        stream_149 = RewriteRuleTokenStream(self._adaptor, "token 149")
        stream_policy_coh_type = RewriteRuleSubtreeStream(self._adaptor, "rule policy_coh_type")
        try:
            try:
                # ProtoCC.g:350:3: ( ( policy_coh_type ( '|' policy_coh_type )* ) -> ^( POLICY_COH_ ( policy_coh_type )+ ) | '_' -> ^( POLICY_COH_ '_' ) )
                alt56 = 2
                LA56_0 = self.input.LA(1)

                if (LA56_0 in {139, 144}) :
                    alt56 = 1
                elif (LA56_0 == 135) :
                    alt56 = 2
                else:
                    nvae = NoViableAltException("", 56, 0, self.input)

                    raise nvae


                if alt56 == 1:
                    # ProtoCC.g:350:5: ( policy_coh_type ( '|' policy_coh_type )* )
                    pass 
                    # ProtoCC.g:350:5: ( policy_coh_type ( '|' policy_coh_type )* )
                    # ProtoCC.g:350:6: policy_coh_type ( '|' policy_coh_type )*
                    pass 
                    self._state.following.append(self.FOLLOW_policy_coh_type_in_policy_coh3500)
                    policy_coh_type310 = self.policy_coh_type()

                    self._state.following.pop()
                    stream_policy_coh_type.add(policy_coh_type310.tree)


                    # ProtoCC.g:350:22: ( '|' policy_coh_type )*
                    while True: #loop55
                        alt55 = 2
                        LA55_0 = self.input.LA(1)

                        if (LA55_0 == 149) :
                            alt55 = 1


                        if alt55 == 1:
                            # ProtoCC.g:350:23: '|' policy_coh_type
                            pass 
                            char_literal311 = self.match(self.input, 149, self.FOLLOW_149_in_policy_coh3503) 
                            stream_149.add(char_literal311)


                            self._state.following.append(self.FOLLOW_policy_coh_type_in_policy_coh3505)
                            policy_coh_type312 = self.policy_coh_type()

                            self._state.following.pop()
                            stream_policy_coh_type.add(policy_coh_type312.tree)



                        else:
                            break #loop55





                    # AST Rewrite
                    # elements: policy_coh_type
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 350:46: -> ^( POLICY_COH_ ( policy_coh_type )+ )
                    # ProtoCC.g:350:49: ^( POLICY_COH_ ( policy_coh_type )+ )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_COH_, "POLICY_COH_")
                    , root_1)

                    # ProtoCC.g:350:63: ( policy_coh_type )+
                    if not (stream_policy_coh_type.hasNext()):
                        raise RewriteEarlyExitException()

                    while stream_policy_coh_type.hasNext():
                        self._adaptor.addChild(root_1, stream_policy_coh_type.nextTree())


                    stream_policy_coh_type.reset()

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                elif alt56 == 2:
                    # ProtoCC.g:351:4: '_'
                    pass 
                    char_literal313 = self.match(self.input, 135, self.FOLLOW_135_in_policy_coh3522) 
                    stream_135.add(char_literal313)


                    # AST Rewrite
                    # elements: 135
                    # token labels: 
                    # rule labels: retval
                    # token list labels: 
                    # rule list labels: 
                    # wildcard labels: 
                    retval.tree = root_0
                    if retval is not None:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                    else:
                        stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                    root_0 = self._adaptor.nil()
                    # 351:45: -> ^( POLICY_COH_ '_' )
                    # ProtoCC.g:351:48: ^( POLICY_COH_ '_' )
                    root_1 = self._adaptor.nil()
                    root_1 = self._adaptor.becomeRoot(
                    self._adaptor.createFromType(POLICY_COH_, "POLICY_COH_")
                    , root_1)

                    self._adaptor.addChild(root_1, 
                    stream_135.nextNode()
                    )

                    self._adaptor.addChild(root_0, root_1)




                    retval.tree = root_0




                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_coh"


    class label_state_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "label_state"
    # ProtoCC.g:355:1: label_state :{...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE -> ^( LABEL_STATE_ policy_op policy_data policy_coh ) ;
    def label_state(self, ):
        retval = self.label_state_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID314 = None
        OBRACE315 = None
        COMMA317 = None
        COMMA319 = None
        CBRACE321 = None
        policy_op316 = None
        policy_data318 = None
        policy_coh320 = None

        ID314_tree = None
        OBRACE315_tree = None
        COMMA317_tree = None
        COMMA319_tree = None
        CBRACE321_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_policy_op = RewriteRuleSubtreeStream(self._adaptor, "rule policy_op")
        stream_policy_data = RewriteRuleSubtreeStream(self._adaptor, "rule policy_data")
        stream_policy_coh = RewriteRuleSubtreeStream(self._adaptor, "rule policy_coh")
        try:
            try:
                # ProtoCC.g:355:12: ({...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE -> ^( LABEL_STATE_ policy_op policy_data policy_coh ) )
                # ProtoCC.g:355:14: {...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE
                pass 
                if not ((self.input.LT(1).text == 'S')):
                    raise FailedPredicateException(self.input, "label_state", "self.input.LT(1).text == 'S'")


                ID314 = self.match(self.input, ID, self.FOLLOW_ID_in_label_state3579) 
                stream_ID.add(ID314)


                OBRACE315 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_label_state3581) 
                stream_OBRACE.add(OBRACE315)


                self._state.following.append(self.FOLLOW_policy_op_in_label_state3583)
                policy_op316 = self.policy_op()

                self._state.following.pop()
                stream_policy_op.add(policy_op316.tree)


                COMMA317 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_label_state3585) 
                stream_COMMA.add(COMMA317)


                self._state.following.append(self.FOLLOW_policy_data_in_label_state3587)
                policy_data318 = self.policy_data()

                self._state.following.pop()
                stream_policy_data.add(policy_data318.tree)


                COMMA319 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_label_state3589) 
                stream_COMMA.add(COMMA319)


                self._state.following.append(self.FOLLOW_policy_coh_in_label_state3591)
                policy_coh320 = self.policy_coh()

                self._state.following.pop()
                stream_policy_coh.add(policy_coh320.tree)


                CBRACE321 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_label_state3593) 
                stream_CBRACE.add(CBRACE321)


                # AST Rewrite
                # elements: policy_op, policy_data, policy_coh
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 356:4: -> ^( LABEL_STATE_ policy_op policy_data policy_coh )
                # ProtoCC.g:356:7: ^( LABEL_STATE_ policy_op policy_data policy_coh )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(LABEL_STATE_, "LABEL_STATE_")
                , root_1)

                self._adaptor.addChild(root_1, stream_policy_op.nextTree())

                self._adaptor.addChild(root_1, stream_policy_data.nextTree())

                self._adaptor.addChild(root_1, stream_policy_coh.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "label_state"


    class label_message_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "label_message"
    # ProtoCC.g:358:1: label_message :{...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE -> ^( LABEL_MESSAGE_ policy_op policy_data policy_coh ) ;
    def label_message(self, ):
        retval = self.label_message_return()
        retval.start = self.input.LT(1)


        root_0 = None

        ID322 = None
        OBRACE323 = None
        COMMA325 = None
        COMMA327 = None
        CBRACE329 = None
        policy_op324 = None
        policy_data326 = None
        policy_coh328 = None

        ID322_tree = None
        OBRACE323_tree = None
        COMMA325_tree = None
        COMMA327_tree = None
        CBRACE329_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_policy_op = RewriteRuleSubtreeStream(self._adaptor, "rule policy_op")
        stream_policy_data = RewriteRuleSubtreeStream(self._adaptor, "rule policy_data")
        stream_policy_coh = RewriteRuleSubtreeStream(self._adaptor, "rule policy_coh")
        try:
            try:
                # ProtoCC.g:358:14: ({...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE -> ^( LABEL_MESSAGE_ policy_op policy_data policy_coh ) )
                # ProtoCC.g:358:15: {...}? ID OBRACE policy_op COMMA policy_data COMMA policy_coh CBRACE
                pass 
                if not ((self.input.LT(1).text == 'M')):
                    raise FailedPredicateException(self.input, "label_message", "self.input.LT(1).text == 'M'")


                ID322 = self.match(self.input, ID, self.FOLLOW_ID_in_label_message3617) 
                stream_ID.add(ID322)


                OBRACE323 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_label_message3619) 
                stream_OBRACE.add(OBRACE323)


                self._state.following.append(self.FOLLOW_policy_op_in_label_message3621)
                policy_op324 = self.policy_op()

                self._state.following.pop()
                stream_policy_op.add(policy_op324.tree)


                COMMA325 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_label_message3623) 
                stream_COMMA.add(COMMA325)


                self._state.following.append(self.FOLLOW_policy_data_in_label_message3625)
                policy_data326 = self.policy_data()

                self._state.following.pop()
                stream_policy_data.add(policy_data326.tree)


                COMMA327 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_label_message3627) 
                stream_COMMA.add(COMMA327)


                self._state.following.append(self.FOLLOW_policy_coh_in_label_message3629)
                policy_coh328 = self.policy_coh()

                self._state.following.pop()
                stream_policy_coh.add(policy_coh328.tree)


                CBRACE329 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_label_message3631) 
                stream_CBRACE.add(CBRACE329)


                # AST Rewrite
                # elements: policy_data, policy_op, policy_coh
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 359:3: -> ^( LABEL_MESSAGE_ policy_op policy_data policy_coh )
                # ProtoCC.g:359:6: ^( LABEL_MESSAGE_ policy_op policy_data policy_coh )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(LABEL_MESSAGE_, "LABEL_MESSAGE_")
                , root_1)

                self._adaptor.addChild(root_1, stream_policy_op.nextTree())

                self._adaptor.addChild(root_1, stream_policy_data.nextTree())

                self._adaptor.addChild(root_1, stream_policy_coh.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "label_message"


    class data_rule_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "data_rule"
    # ProtoCC.g:362:1: data_rule : 'Data' OBRACE label_state CBRACE SEMICOLON -> ^( DATA_RULE_ label_state ) ;
    def data_rule(self, ):
        retval = self.data_rule_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal330 = None
        OBRACE331 = None
        CBRACE333 = None
        SEMICOLON334 = None
        label_state332 = None

        string_literal330_tree = None
        OBRACE331_tree = None
        CBRACE333_tree = None
        SEMICOLON334_tree = None
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_DATA = RewriteRuleTokenStream(self._adaptor, "token DATA")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_label_state = RewriteRuleSubtreeStream(self._adaptor, "rule label_state")
        try:
            try:
                # ProtoCC.g:362:10: ( 'Data' OBRACE label_state CBRACE SEMICOLON -> ^( DATA_RULE_ label_state ) )
                # ProtoCC.g:362:12: 'Data' OBRACE label_state CBRACE SEMICOLON
                pass 
                string_literal330 = self.match(self.input, DATA, self.FOLLOW_DATA_in_data_rule3655) 
                stream_DATA.add(string_literal330)


                OBRACE331 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_data_rule3657) 
                stream_OBRACE.add(OBRACE331)


                self._state.following.append(self.FOLLOW_label_state_in_data_rule3659)
                label_state332 = self.label_state()

                self._state.following.pop()
                stream_label_state.add(label_state332.tree)


                CBRACE333 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_data_rule3661) 
                stream_CBRACE.add(CBRACE333)


                SEMICOLON334 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_data_rule3663) 
                stream_SEMICOLON.add(SEMICOLON334)


                # AST Rewrite
                # elements: label_state
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 363:3: -> ^( DATA_RULE_ label_state )
                # ProtoCC.g:363:6: ^( DATA_RULE_ label_state )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(DATA_RULE_, "DATA_RULE_")
                , root_1)

                self._adaptor.addChild(root_1, stream_label_state.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "data_rule"


    class local_rule_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "local_rule"
    # ProtoCC.g:365:1: local_rule : 'Local' OBRACE label_state COMMA label_message COMMA label_state CBRACE SEMICOLON -> ^( LOCAL_RULE_ label_state label_message label_state ) ;
    def local_rule(self, ):
        retval = self.local_rule_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal335 = None
        OBRACE336 = None
        COMMA338 = None
        COMMA340 = None
        CBRACE342 = None
        SEMICOLON343 = None
        label_state337 = None
        label_message339 = None
        label_state341 = None

        string_literal335_tree = None
        OBRACE336_tree = None
        COMMA338_tree = None
        COMMA340_tree = None
        CBRACE342_tree = None
        SEMICOLON343_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_122 = RewriteRuleTokenStream(self._adaptor, "token 122")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_label_state = RewriteRuleSubtreeStream(self._adaptor, "rule label_state")
        stream_label_message = RewriteRuleSubtreeStream(self._adaptor, "rule label_message")
        try:
            try:
                # ProtoCC.g:365:11: ( 'Local' OBRACE label_state COMMA label_message COMMA label_state CBRACE SEMICOLON -> ^( LOCAL_RULE_ label_state label_message label_state ) )
                # ProtoCC.g:365:13: 'Local' OBRACE label_state COMMA label_message COMMA label_state CBRACE SEMICOLON
                pass 
                string_literal335 = self.match(self.input, 122, self.FOLLOW_122_in_local_rule3680) 
                stream_122.add(string_literal335)


                OBRACE336 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_local_rule3682) 
                stream_OBRACE.add(OBRACE336)


                self._state.following.append(self.FOLLOW_label_state_in_local_rule3684)
                label_state337 = self.label_state()

                self._state.following.pop()
                stream_label_state.add(label_state337.tree)


                COMMA338 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_local_rule3686) 
                stream_COMMA.add(COMMA338)


                self._state.following.append(self.FOLLOW_label_message_in_local_rule3688)
                label_message339 = self.label_message()

                self._state.following.pop()
                stream_label_message.add(label_message339.tree)


                COMMA340 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_local_rule3690) 
                stream_COMMA.add(COMMA340)


                self._state.following.append(self.FOLLOW_label_state_in_local_rule3692)
                label_state341 = self.label_state()

                self._state.following.pop()
                stream_label_state.add(label_state341.tree)


                CBRACE342 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_local_rule3694) 
                stream_CBRACE.add(CBRACE342)


                SEMICOLON343 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_local_rule3696) 
                stream_SEMICOLON.add(SEMICOLON343)


                # AST Rewrite
                # elements: label_message, label_state, label_state
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 366:2: -> ^( LOCAL_RULE_ label_state label_message label_state )
                # ProtoCC.g:366:5: ^( LOCAL_RULE_ label_state label_message label_state )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(LOCAL_RULE_, "LOCAL_RULE_")
                , root_1)

                self._adaptor.addChild(root_1, stream_label_state.nextTree())

                self._adaptor.addChild(root_1, stream_label_message.nextTree())

                self._adaptor.addChild(root_1, stream_label_state.nextTree())

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "local_rule"


    class rule_post_action_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "rule_post_action"
    # ProtoCC.g:368:1: rule_post_action : 'post' EQUALSIGN OCBRACE ( expressions )* CCBRACE -> ^( POLICY_POST_ACTION_ ( expressions )* ) ;
    def rule_post_action(self, ):
        retval = self.rule_post_action_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal344 = None
        EQUALSIGN345 = None
        OCBRACE346 = None
        CCBRACE348 = None
        expressions347 = None

        string_literal344_tree = None
        EQUALSIGN345_tree = None
        OCBRACE346_tree = None
        CCBRACE348_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_145 = RewriteRuleTokenStream(self._adaptor, "token 145")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_expressions = RewriteRuleSubtreeStream(self._adaptor, "rule expressions")
        try:
            try:
                # ProtoCC.g:368:17: ( 'post' EQUALSIGN OCBRACE ( expressions )* CCBRACE -> ^( POLICY_POST_ACTION_ ( expressions )* ) )
                # ProtoCC.g:368:19: 'post' EQUALSIGN OCBRACE ( expressions )* CCBRACE
                pass 
                string_literal344 = self.match(self.input, 145, self.FOLLOW_145_in_rule_post_action3716) 
                stream_145.add(string_literal344)


                EQUALSIGN345 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_rule_post_action3718) 
                stream_EQUALSIGN.add(EQUALSIGN345)


                OCBRACE346 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_rule_post_action3720) 
                stream_OCBRACE.add(OCBRACE346)


                # ProtoCC.g:368:44: ( expressions )*
                while True: #loop57
                    alt57 = 2
                    LA57_0 = self.input.LA(1)

                    if (LA57_0 in {ACCESS, ID, IF, STALL, STATE, UNDEF, 121}) :
                        alt57 = 1


                    if alt57 == 1:
                        # ProtoCC.g:368:44: expressions
                        pass 
                        self._state.following.append(self.FOLLOW_expressions_in_rule_post_action3722)
                        expressions347 = self.expressions()

                        self._state.following.pop()
                        stream_expressions.add(expressions347.tree)



                    else:
                        break #loop57


                CCBRACE348 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_rule_post_action3725) 
                stream_CCBRACE.add(CCBRACE348)


                # AST Rewrite
                # elements: expressions
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 368:65: -> ^( POLICY_POST_ACTION_ ( expressions )* )
                # ProtoCC.g:368:68: ^( POLICY_POST_ACTION_ ( expressions )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(POLICY_POST_ACTION_, "POLICY_POST_ACTION_")
                , root_1)

                # ProtoCC.g:368:90: ( expressions )*
                while stream_expressions.hasNext():
                    self._adaptor.addChild(root_1, stream_expressions.nextTree())


                stream_expressions.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "rule_post_action"


    class rule_pre_action_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "rule_pre_action"
    # ProtoCC.g:369:1: rule_pre_action : 'pre' EQUALSIGN OCBRACE ( expressions )* CCBRACE -> ^( POLICY_PRE_ACTION_ ( expressions )* ) ;
    def rule_pre_action(self, ):
        retval = self.rule_pre_action_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal349 = None
        EQUALSIGN350 = None
        OCBRACE351 = None
        CCBRACE353 = None
        expressions352 = None

        string_literal349_tree = None
        EQUALSIGN350_tree = None
        OCBRACE351_tree = None
        CCBRACE353_tree = None
        stream_EQUALSIGN = RewriteRuleTokenStream(self._adaptor, "token EQUALSIGN")
        stream_146 = RewriteRuleTokenStream(self._adaptor, "token 146")
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_expressions = RewriteRuleSubtreeStream(self._adaptor, "rule expressions")
        try:
            try:
                # ProtoCC.g:369:16: ( 'pre' EQUALSIGN OCBRACE ( expressions )* CCBRACE -> ^( POLICY_PRE_ACTION_ ( expressions )* ) )
                # ProtoCC.g:369:18: 'pre' EQUALSIGN OCBRACE ( expressions )* CCBRACE
                pass 
                string_literal349 = self.match(self.input, 146, self.FOLLOW_146_in_rule_pre_action3740) 
                stream_146.add(string_literal349)


                EQUALSIGN350 = self.match(self.input, EQUALSIGN, self.FOLLOW_EQUALSIGN_in_rule_pre_action3742) 
                stream_EQUALSIGN.add(EQUALSIGN350)


                OCBRACE351 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_rule_pre_action3744) 
                stream_OCBRACE.add(OCBRACE351)


                # ProtoCC.g:369:42: ( expressions )*
                while True: #loop58
                    alt58 = 2
                    LA58_0 = self.input.LA(1)

                    if (LA58_0 in {ACCESS, ID, IF, STALL, STATE, UNDEF, 121}) :
                        alt58 = 1


                    if alt58 == 1:
                        # ProtoCC.g:369:42: expressions
                        pass 
                        self._state.following.append(self.FOLLOW_expressions_in_rule_pre_action3746)
                        expressions352 = self.expressions()

                        self._state.following.pop()
                        stream_expressions.add(expressions352.tree)



                    else:
                        break #loop58


                CCBRACE353 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_rule_pre_action3749) 
                stream_CCBRACE.add(CCBRACE353)


                # AST Rewrite
                # elements: expressions
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 369:63: -> ^( POLICY_PRE_ACTION_ ( expressions )* )
                # ProtoCC.g:369:66: ^( POLICY_PRE_ACTION_ ( expressions )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(POLICY_PRE_ACTION_, "POLICY_PRE_ACTION_")
                , root_1)

                # ProtoCC.g:369:87: ( expressions )*
                while stream_expressions.hasNext():
                    self._adaptor.addChild(root_1, stream_expressions.nextTree())


                stream_expressions.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "rule_pre_action"


    class rule_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "rule"
    # ProtoCC.g:371:1: rule : 'Rule' OBRACE label_state COMMA label_message COMMA label_state ( COMMA rule_pre_action )? ( COMMA rule_post_action )? CBRACE SEMICOLON -> ^( RULE_ label_state label_message label_state ( rule_pre_action )? ( rule_post_action )? ) ;
    def rule(self, ):
        retval = self.rule_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal354 = None
        OBRACE355 = None
        COMMA357 = None
        COMMA359 = None
        COMMA361 = None
        COMMA363 = None
        CBRACE365 = None
        SEMICOLON366 = None
        label_state356 = None
        label_message358 = None
        label_state360 = None
        rule_pre_action362 = None
        rule_post_action364 = None

        string_literal354_tree = None
        OBRACE355_tree = None
        COMMA357_tree = None
        COMMA359_tree = None
        COMMA361_tree = None
        COMMA363_tree = None
        CBRACE365_tree = None
        SEMICOLON366_tree = None
        stream_COMMA = RewriteRuleTokenStream(self._adaptor, "token COMMA")
        stream_OBRACE = RewriteRuleTokenStream(self._adaptor, "token OBRACE")
        stream_SEMICOLON = RewriteRuleTokenStream(self._adaptor, "token SEMICOLON")
        stream_CBRACE = RewriteRuleTokenStream(self._adaptor, "token CBRACE")
        stream_131 = RewriteRuleTokenStream(self._adaptor, "token 131")
        stream_rule_post_action = RewriteRuleSubtreeStream(self._adaptor, "rule rule_post_action")
        stream_label_state = RewriteRuleSubtreeStream(self._adaptor, "rule label_state")
        stream_label_message = RewriteRuleSubtreeStream(self._adaptor, "rule label_message")
        stream_rule_pre_action = RewriteRuleSubtreeStream(self._adaptor, "rule rule_pre_action")
        try:
            try:
                # ProtoCC.g:371:5: ( 'Rule' OBRACE label_state COMMA label_message COMMA label_state ( COMMA rule_pre_action )? ( COMMA rule_post_action )? CBRACE SEMICOLON -> ^( RULE_ label_state label_message label_state ( rule_pre_action )? ( rule_post_action )? ) )
                # ProtoCC.g:371:7: 'Rule' OBRACE label_state COMMA label_message COMMA label_state ( COMMA rule_pre_action )? ( COMMA rule_post_action )? CBRACE SEMICOLON
                pass 
                string_literal354 = self.match(self.input, 131, self.FOLLOW_131_in_rule3765) 
                stream_131.add(string_literal354)


                OBRACE355 = self.match(self.input, OBRACE, self.FOLLOW_OBRACE_in_rule3767) 
                stream_OBRACE.add(OBRACE355)


                self._state.following.append(self.FOLLOW_label_state_in_rule3769)
                label_state356 = self.label_state()

                self._state.following.pop()
                stream_label_state.add(label_state356.tree)


                COMMA357 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_rule3771) 
                stream_COMMA.add(COMMA357)


                self._state.following.append(self.FOLLOW_label_message_in_rule3773)
                label_message358 = self.label_message()

                self._state.following.pop()
                stream_label_message.add(label_message358.tree)


                COMMA359 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_rule3775) 
                stream_COMMA.add(COMMA359)


                self._state.following.append(self.FOLLOW_label_state_in_rule3777)
                label_state360 = self.label_state()

                self._state.following.pop()
                stream_label_state.add(label_state360.tree)


                # ProtoCC.g:372:5: ( COMMA rule_pre_action )?
                alt59 = 2
                LA59_0 = self.input.LA(1)

                if (LA59_0 == COMMA) :
                    LA59_1 = self.input.LA(2)

                    if (LA59_1 == 146) :
                        alt59 = 1
                if alt59 == 1:
                    # ProtoCC.g:372:6: COMMA rule_pre_action
                    pass 
                    COMMA361 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_rule3784) 
                    stream_COMMA.add(COMMA361)


                    self._state.following.append(self.FOLLOW_rule_pre_action_in_rule3786)
                    rule_pre_action362 = self.rule_pre_action()

                    self._state.following.pop()
                    stream_rule_pre_action.add(rule_pre_action362.tree)





                # ProtoCC.g:372:30: ( COMMA rule_post_action )?
                alt60 = 2
                LA60_0 = self.input.LA(1)

                if (LA60_0 == COMMA) :
                    alt60 = 1
                if alt60 == 1:
                    # ProtoCC.g:372:31: COMMA rule_post_action
                    pass 
                    COMMA363 = self.match(self.input, COMMA, self.FOLLOW_COMMA_in_rule3791) 
                    stream_COMMA.add(COMMA363)


                    self._state.following.append(self.FOLLOW_rule_post_action_in_rule3793)
                    rule_post_action364 = self.rule_post_action()

                    self._state.following.pop()
                    stream_rule_post_action.add(rule_post_action364.tree)





                CBRACE365 = self.match(self.input, CBRACE, self.FOLLOW_CBRACE_in_rule3797) 
                stream_CBRACE.add(CBRACE365)


                SEMICOLON366 = self.match(self.input, SEMICOLON, self.FOLLOW_SEMICOLON_in_rule3799) 
                stream_SEMICOLON.add(SEMICOLON366)


                # AST Rewrite
                # elements: rule_post_action, label_state, label_state, rule_pre_action, label_message
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 373:4: -> ^( RULE_ label_state label_message label_state ( rule_pre_action )? ( rule_post_action )? )
                # ProtoCC.g:373:7: ^( RULE_ label_state label_message label_state ( rule_pre_action )? ( rule_post_action )? )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(RULE_, "RULE_")
                , root_1)

                self._adaptor.addChild(root_1, stream_label_state.nextTree())

                self._adaptor.addChild(root_1, stream_label_message.nextTree())

                self._adaptor.addChild(root_1, stream_label_state.nextTree())

                # ProtoCC.g:373:53: ( rule_pre_action )?
                if stream_rule_pre_action.hasNext():
                    self._adaptor.addChild(root_1, stream_rule_pre_action.nextTree())


                stream_rule_pre_action.reset();

                # ProtoCC.g:373:70: ( rule_post_action )?
                if stream_rule_post_action.hasNext():
                    self._adaptor.addChild(root_1, stream_rule_post_action.nextTree())


                stream_rule_post_action.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "rule"


    class policy_rule_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_rule"
    # ProtoCC.g:375:1: policy_rule : ( data_rule | local_rule | rule );
    def policy_rule(self, ):
        retval = self.policy_rule_return()
        retval.start = self.input.LT(1)


        root_0 = None

        data_rule367 = None
        local_rule368 = None
        rule369 = None


        try:
            try:
                # ProtoCC.g:375:12: ( data_rule | local_rule | rule )
                alt61 = 3
                LA61 = self.input.LA(1)
                if LA61 in {DATA}:
                    alt61 = 1
                elif LA61 in {122}:
                    alt61 = 2
                elif LA61 in {131}:
                    alt61 = 3
                else:
                    nvae = NoViableAltException("", 61, 0, self.input)

                    raise nvae


                if alt61 == 1:
                    # ProtoCC.g:375:14: data_rule
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_data_rule_in_policy_rule3827)
                    data_rule367 = self.data_rule()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, data_rule367.tree)



                elif alt61 == 2:
                    # ProtoCC.g:375:26: local_rule
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_local_rule_in_policy_rule3831)
                    local_rule368 = self.local_rule()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, local_rule368.tree)



                elif alt61 == 3:
                    # ProtoCC.g:375:39: rule
                    pass 
                    root_0 = self._adaptor.nil()


                    self._state.following.append(self.FOLLOW_rule_in_policy_rule3835)
                    rule369 = self.rule()

                    self._state.following.pop()
                    self._adaptor.addChild(root_0, rule369.tree)



                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_rule"


    class policy_block_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_block"
    # ProtoCC.g:376:1: policy_block : 'Policy' ID OCBRACE ( policy_rule )* CCBRACE -> ^( POLICY_ ID ( policy_rule )* ) ;
    def policy_block(self, ):
        retval = self.policy_block_return()
        retval.start = self.input.LT(1)


        root_0 = None

        string_literal370 = None
        ID371 = None
        OCBRACE372 = None
        CCBRACE374 = None
        policy_rule373 = None

        string_literal370_tree = None
        ID371_tree = None
        OCBRACE372_tree = None
        CCBRACE374_tree = None
        stream_OCBRACE = RewriteRuleTokenStream(self._adaptor, "token OCBRACE")
        stream_128 = RewriteRuleTokenStream(self._adaptor, "token 128")
        stream_ID = RewriteRuleTokenStream(self._adaptor, "token ID")
        stream_CCBRACE = RewriteRuleTokenStream(self._adaptor, "token CCBRACE")
        stream_policy_rule = RewriteRuleSubtreeStream(self._adaptor, "rule policy_rule")
        try:
            try:
                # ProtoCC.g:376:14: ( 'Policy' ID OCBRACE ( policy_rule )* CCBRACE -> ^( POLICY_ ID ( policy_rule )* ) )
                # ProtoCC.g:376:16: 'Policy' ID OCBRACE ( policy_rule )* CCBRACE
                pass 
                string_literal370 = self.match(self.input, 128, self.FOLLOW_128_in_policy_block3842) 
                stream_128.add(string_literal370)


                ID371 = self.match(self.input, ID, self.FOLLOW_ID_in_policy_block3844) 
                stream_ID.add(ID371)


                OCBRACE372 = self.match(self.input, OCBRACE, self.FOLLOW_OCBRACE_in_policy_block3846) 
                stream_OCBRACE.add(OCBRACE372)


                # ProtoCC.g:376:36: ( policy_rule )*
                while True: #loop62
                    alt62 = 2
                    LA62_0 = self.input.LA(1)

                    if (LA62_0 in {DATA, 122, 131}) :
                        alt62 = 1


                    if alt62 == 1:
                        # ProtoCC.g:376:36: policy_rule
                        pass 
                        self._state.following.append(self.FOLLOW_policy_rule_in_policy_block3848)
                        policy_rule373 = self.policy_rule()

                        self._state.following.pop()
                        stream_policy_rule.add(policy_rule373.tree)



                    else:
                        break #loop62


                CCBRACE374 = self.match(self.input, CCBRACE, self.FOLLOW_CCBRACE_in_policy_block3851) 
                stream_CCBRACE.add(CCBRACE374)


                # AST Rewrite
                # elements: ID, policy_rule
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 376:57: -> ^( POLICY_ ID ( policy_rule )* )
                # ProtoCC.g:376:60: ^( POLICY_ ID ( policy_rule )* )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(POLICY_, "POLICY_")
                , root_1)

                self._adaptor.addChild(root_1, 
                stream_ID.nextNode()
                )

                # ProtoCC.g:376:73: ( policy_rule )*
                while stream_policy_rule.hasNext():
                    self._adaptor.addChild(root_1, stream_policy_rule.nextTree())


                stream_policy_rule.reset();

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_block"


    class policy_file_return(ParserRuleReturnScope):
        def __init__(self):
            super().__init__()

            self.tree = None





    # $ANTLR start "policy_file"
    # ProtoCC.g:378:1: policy_file : ( policy_block )+ -> ^( POL_FILE_ ( policy_block )+ ) ;
    def policy_file(self, ):
        retval = self.policy_file_return()
        retval.start = self.input.LT(1)


        root_0 = None

        policy_block375 = None

        stream_policy_block = RewriteRuleSubtreeStream(self._adaptor, "rule policy_block")
        try:
            try:
                # ProtoCC.g:378:12: ( ( policy_block )+ -> ^( POL_FILE_ ( policy_block )+ ) )
                # ProtoCC.g:378:14: ( policy_block )+
                pass 
                # ProtoCC.g:378:14: ( policy_block )+
                cnt63 = 0
                while True: #loop63
                    alt63 = 2
                    LA63_0 = self.input.LA(1)

                    if (LA63_0 == 128) :
                        alt63 = 1


                    if alt63 == 1:
                        # ProtoCC.g:378:14: policy_block
                        pass 
                        self._state.following.append(self.FOLLOW_policy_block_in_policy_file3869)
                        policy_block375 = self.policy_block()

                        self._state.following.pop()
                        stream_policy_block.add(policy_block375.tree)



                    else:
                        if cnt63 >= 1:
                            break #loop63

                        eee = EarlyExitException(63, self.input)
                        raise eee

                    cnt63 += 1


                # AST Rewrite
                # elements: policy_block
                # token labels: 
                # rule labels: retval
                # token list labels: 
                # rule list labels: 
                # wildcard labels: 
                retval.tree = root_0
                if retval is not None:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "rule retval", retval.tree)
                else:
                    stream_retval = RewriteRuleSubtreeStream(self._adaptor, "token retval", None)


                root_0 = self._adaptor.nil()
                # 379:2: -> ^( POL_FILE_ ( policy_block )+ )
                # ProtoCC.g:379:5: ^( POL_FILE_ ( policy_block )+ )
                root_1 = self._adaptor.nil()
                root_1 = self._adaptor.becomeRoot(
                self._adaptor.createFromType(POL_FILE_, "POL_FILE_")
                , root_1)

                # ProtoCC.g:379:17: ( policy_block )+
                if not (stream_policy_block.hasNext()):
                    raise RewriteEarlyExitException()

                while stream_policy_block.hasNext():
                    self._adaptor.addChild(root_1, stream_policy_block.nextTree())


                stream_policy_block.reset()

                self._adaptor.addChild(root_0, root_1)




                retval.tree = root_0





                retval.stop = self.input.LT(-1)


                retval.tree = self._adaptor.rulePostProcessing(root_0)
                self._adaptor.setTokenBoundaries(retval.tree, retval.start, retval.stop)



            except RecognitionException as re:
                self.reportError(re)
                self.recover(self.input, re)
                retval.tree = self._adaptor.errorNode(self.input, retval.start, self.input.LT(-1), re)

        finally:
            pass
        return retval

    # $ANTLR end "policy_file"



 

    FOLLOW_121_in_internal_event_function757 = frozenset([1])
    FOLLOW_const_decl_in_document1085 = frozenset([1, 4, 6, 19, 27, 33, 49, 51, 65, 68, 74, 102, 104, 106, 121])
    FOLLOW_init_hw_in_document1089 = frozenset([1, 4, 6, 19, 27, 33, 49, 51, 65, 68, 74, 102, 104, 106, 121])
    FOLLOW_arch_block_in_document1093 = frozenset([1, 4, 6, 19, 27, 33, 49, 51, 65, 68, 74, 102, 104, 106, 121])
    FOLLOW_expressions_in_document1097 = frozenset([1, 4, 6, 19, 27, 33, 49, 51, 65, 68, 74, 102, 104, 106, 121])
    FOLLOW_policy_file_in_document1105 = frozenset([1])
    FOLLOW_int_decl_in_declarations1116 = frozenset([1])
    FOLLOW_bool_decl_in_declarations1120 = frozenset([1])
    FOLLOW_state_decl_in_declarations1124 = frozenset([1])
    FOLLOW_data_decl_in_declarations1128 = frozenset([1])
    FOLLOW_id_decl_in_declarations1132 = frozenset([1])
    FOLLOW_CONSTANT_in_const_decl1144 = frozenset([49])
    FOLLOW_ID_in_const_decl1146 = frozenset([56])
    FOLLOW_INT_in_const_decl1148 = frozenset([1])
    FOLLOW_INTID_in_int_decl1170 = frozenset([82])
    FOLLOW_range_in_int_decl1172 = frozenset([49])
    FOLLOW_ID_in_int_decl1174 = frozenset([42, 95])
    FOLLOW_EQUALSIGN_in_int_decl1177 = frozenset([56])
    FOLLOW_INT_in_int_decl1179 = frozenset([42, 95])
    FOLLOW_SEMICOLON_in_int_decl1183 = frozenset([1])
    FOLLOW_BOOLID_in_bool_decl1211 = frozenset([49])
    FOLLOW_ID_in_bool_decl1213 = frozenset([42, 95])
    FOLLOW_EQUALSIGN_in_bool_decl1216 = frozenset([14])
    FOLLOW_BOOL_in_bool_decl1218 = frozenset([42, 95])
    FOLLOW_SEMICOLON_in_bool_decl1222 = frozenset([1])
    FOLLOW_STATE_in_state_decl1249 = frozenset([49])
    FOLLOW_ID_in_state_decl1251 = frozenset([95])
    FOLLOW_SEMICOLON_in_state_decl1253 = frozenset([1])
    FOLLOW_DATA_in_data_decl1272 = frozenset([49])
    FOLLOW_ID_in_data_decl1274 = frozenset([95])
    FOLLOW_SEMICOLON_in_data_decl1276 = frozenset([1])
    FOLLOW_set_decl_in_id_decl1295 = frozenset([78, 97])
    FOLLOW_NID_in_id_decl1298 = frozenset([49])
    FOLLOW_ID_in_id_decl1300 = frozenset([42, 95])
    FOLLOW_EQUALSIGN_in_id_decl1303 = frozenset([49, 97])
    FOLLOW_set_decl_in_id_decl1305 = frozenset([49, 97])
    FOLLOW_ID_in_id_decl1308 = frozenset([42, 95])
    FOLLOW_SEMICOLON_in_id_decl1312 = frozenset([1])
    FOLLOW_SET_in_set_decl1349 = frozenset([82])
    FOLLOW_OEBRACE_in_set_decl1351 = frozenset([49, 56])
    FOLLOW_val_range_in_set_decl1353 = frozenset([23])
    FOLLOW_CEBRACE_in_set_decl1355 = frozenset([1])
    FOLLOW_OEBRACE_in_range1378 = frozenset([49, 56])
    FOLLOW_val_range_in_range1380 = frozenset([35])
    FOLLOW_DOT_in_range1382 = frozenset([35])
    FOLLOW_DOT_in_range1384 = frozenset([49, 56])
    FOLLOW_val_range_in_range1386 = frozenset([23])
    FOLLOW_CEBRACE_in_range1388 = frozenset([1])
    FOLLOW_ARRAY_in_array_decl1437 = frozenset([82])
    FOLLOW_range_in_array_decl1439 = frozenset([1])
    FOLLOW_FIFO_in_fifo_decl1449 = frozenset([82])
    FOLLOW_range_in_fifo_decl1451 = frozenset([1])
    FOLLOW_network_block_in_init_hw1461 = frozenset([1])
    FOLLOW_machines_in_init_hw1465 = frozenset([1])
    FOLLOW_message_block_in_init_hw1469 = frozenset([1])
    FOLLOW_object_expr_in_object_block1480 = frozenset([95])
    FOLLOW_SEMICOLON_in_object_block1482 = frozenset([1])
    FOLLOW_object_id_in_object_expr1497 = frozenset([1])
    FOLLOW_object_func_in_object_expr1501 = frozenset([1])
    FOLLOW_ID_in_object_id1512 = frozenset([1])
    FOLLOW_ID_in_object_func1529 = frozenset([35])
    FOLLOW_DOT_in_object_func1531 = frozenset([49, 78])
    FOLLOW_object_idres_in_object_func1533 = frozenset([1, 80])
    FOLLOW_OBRACE_in_object_func1536 = frozenset([21, 24, 49])
    FOLLOW_object_expr_in_object_func1538 = frozenset([21, 24, 49])
    FOLLOW_COMMA_in_object_func1542 = frozenset([49])
    FOLLOW_object_expr_in_object_func1544 = frozenset([21, 24])
    FOLLOW_CBRACE_in_object_func1548 = frozenset([1, 80])
    FOLLOW_cache_block_in_machines1617 = frozenset([1])
    FOLLOW_dir_block_in_machines1621 = frozenset([1])
    FOLLOW_mem_block_in_machines1625 = frozenset([1])
    FOLLOW_CACHE_in_cache_block1640 = frozenset([81])
    FOLLOW_OCBRACE_in_cache_block1642 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_declarations_in_cache_block1644 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_CCBRACE_in_cache_block1647 = frozenset([49, 97])
    FOLLOW_objset_decl_in_cache_block1649 = frozenset([49, 97])
    FOLLOW_ID_in_cache_block1652 = frozenset([95])
    FOLLOW_SEMICOLON_in_cache_block1654 = frozenset([1])
    FOLLOW_DIR_in_dir_block1695 = frozenset([81])
    FOLLOW_OCBRACE_in_dir_block1697 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_declarations_in_dir_block1699 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_CCBRACE_in_dir_block1702 = frozenset([49, 97])
    FOLLOW_objset_decl_in_dir_block1704 = frozenset([49, 97])
    FOLLOW_ID_in_dir_block1707 = frozenset([95])
    FOLLOW_SEMICOLON_in_dir_block1709 = frozenset([1])
    FOLLOW_MEM_in_mem_block1750 = frozenset([81])
    FOLLOW_OCBRACE_in_mem_block1752 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_declarations_in_mem_block1754 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_CCBRACE_in_mem_block1757 = frozenset([49, 97])
    FOLLOW_objset_decl_in_mem_block1759 = frozenset([49, 97])
    FOLLOW_ID_in_mem_block1762 = frozenset([95])
    FOLLOW_SEMICOLON_in_mem_block1764 = frozenset([1])
    FOLLOW_SET_in_objset_decl1806 = frozenset([82])
    FOLLOW_OEBRACE_in_objset_decl1808 = frozenset([49, 56])
    FOLLOW_val_range_in_objset_decl1810 = frozenset([23])
    FOLLOW_CEBRACE_in_objset_decl1812 = frozenset([1])
    FOLLOW_NETWORK_in_network_block1838 = frozenset([81])
    FOLLOW_OCBRACE_in_network_block1840 = frozenset([22, 126, 133])
    FOLLOW_network_element_in_network_block1842 = frozenset([22, 126, 133])
    FOLLOW_CCBRACE_in_network_block1845 = frozenset([95])
    FOLLOW_SEMICOLON_in_network_block1847 = frozenset([1])
    FOLLOW_element_type_in_network_element1890 = frozenset([49])
    FOLLOW_ID_in_network_element1892 = frozenset([95])
    FOLLOW_SEMICOLON_in_network_element1894 = frozenset([1])
    FOLLOW_ID_in_network_send1915 = frozenset([35])
    FOLLOW_DOT_in_network_send1917 = frozenset([132, 147])
    FOLLOW_send_function_in_network_send1919 = frozenset([80])
    FOLLOW_OBRACE_in_network_send1921 = frozenset([49])
    FOLLOW_ID_in_network_send1923 = frozenset([21])
    FOLLOW_CBRACE_in_network_send1925 = frozenset([95])
    FOLLOW_SEMICOLON_in_network_send1927 = frozenset([1])
    FOLLOW_ID_in_network_bcast1947 = frozenset([35])
    FOLLOW_DOT_in_network_bcast1949 = frozenset([118, 137])
    FOLLOW_bcast_function_in_network_bcast1951 = frozenset([80])
    FOLLOW_OBRACE_in_network_bcast1953 = frozenset([49])
    FOLLOW_ID_in_network_bcast1955 = frozenset([21])
    FOLLOW_CBRACE_in_network_bcast1957 = frozenset([95])
    FOLLOW_SEMICOLON_in_network_bcast1959 = frozenset([1])
    FOLLOW_ID_in_network_mcast1979 = frozenset([35])
    FOLLOW_DOT_in_network_mcast1981 = frozenset([123, 143])
    FOLLOW_mcast_function_in_network_mcast1983 = frozenset([80])
    FOLLOW_OBRACE_in_network_mcast1985 = frozenset([49])
    FOLLOW_ID_in_network_mcast1987 = frozenset([24])
    FOLLOW_COMMA_in_network_mcast1989 = frozenset([49])
    FOLLOW_ID_in_network_mcast1991 = frozenset([21])
    FOLLOW_CBRACE_in_network_mcast1993 = frozenset([95])
    FOLLOW_SEMICOLON_in_network_mcast1995 = frozenset([1])
    FOLLOW_MSG_in_message_block2025 = frozenset([49])
    FOLLOW_ID_in_message_block2027 = frozenset([81])
    FOLLOW_OCBRACE_in_message_block2029 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_declarations_in_message_block2031 = frozenset([15, 22, 29, 57, 78, 97, 104])
    FOLLOW_CCBRACE_in_message_block2034 = frozenset([95])
    FOLLOW_SEMICOLON_in_message_block2036 = frozenset([1])
    FOLLOW_ID_in_message_constr2058 = frozenset([80])
    FOLLOW_OBRACE_in_message_constr2060 = frozenset([14, 21, 24, 49, 56, 78])
    FOLLOW_message_expr_in_message_constr2062 = frozenset([14, 21, 24, 49, 56, 78])
    FOLLOW_COMMA_in_message_constr2066 = frozenset([14, 49, 56, 78])
    FOLLOW_message_expr_in_message_constr2068 = frozenset([21, 24])
    FOLLOW_CBRACE_in_message_constr2072 = frozenset([1])
    FOLLOW_object_expr_in_message_expr2094 = frozenset([1])
    FOLLOW_set_func_in_message_expr2098 = frozenset([1])
    FOLLOW_INT_in_message_expr2102 = frozenset([1])
    FOLLOW_BOOL_in_message_expr2106 = frozenset([1])
    FOLLOW_NID_in_message_expr2110 = frozenset([1])
    FOLLOW_set_func_in_set_block2128 = frozenset([95])
    FOLLOW_SEMICOLON_in_set_block2130 = frozenset([1])
    FOLLOW_ID_in_set_func2145 = frozenset([35])
    FOLLOW_DOT_in_set_func2147 = frozenset([136, 138, 140, 141, 142, 148])
    FOLLOW_set_function_types_in_set_func2149 = frozenset([80])
    FOLLOW_OBRACE_in_set_func2151 = frozenset([21, 49])
    FOLLOW_set_nest_in_set_func2153 = frozenset([21, 49])
    FOLLOW_CBRACE_in_set_func2156 = frozenset([1])
    FOLLOW_set_func_in_set_nest2194 = frozenset([1])
    FOLLOW_object_expr_in_set_nest2198 = frozenset([1])
    FOLLOW_internal_event_func_in_internal_event_block2216 = frozenset([95])
    FOLLOW_SEMICOLON_in_internal_event_block2218 = frozenset([1])
    FOLLOW_internal_event_function_in_internal_event_func2232 = frozenset([80])
    FOLLOW_OBRACE_in_internal_event_func2234 = frozenset([49])
    FOLLOW_ID_in_internal_event_func2236 = frozenset([21])
    FOLLOW_CBRACE_in_internal_event_func2238 = frozenset([1])
    FOLLOW_ARCH_in_arch_block2262 = frozenset([49])
    FOLLOW_ID_in_arch_block2264 = frozenset([81])
    FOLLOW_OCBRACE_in_arch_block2266 = frozenset([22, 91, 100])
    FOLLOW_arch_body_in_arch_block2268 = frozenset([22])
    FOLLOW_CCBRACE_in_arch_block2270 = frozenset([1])
    FOLLOW_stable_def_in_arch_body2292 = frozenset([1, 91, 100])
    FOLLOW_process_block_in_arch_body2296 = frozenset([1, 91, 100])
    FOLLOW_STABLE_in_stable_def2306 = frozenset([81])
    FOLLOW_OCBRACE_in_stable_def2308 = frozenset([49])
    FOLLOW_ID_in_stable_def2310 = frozenset([22, 24])
    FOLLOW_COMMA_in_stable_def2313 = frozenset([49])
    FOLLOW_ID_in_stable_def2315 = frozenset([22, 24])
    FOLLOW_CCBRACE_in_stable_def2319 = frozenset([1])
    FOLLOW_PROC_in_process_block2338 = frozenset([80])
    FOLLOW_process_trans_in_process_block2340 = frozenset([81])
    FOLLOW_OCBRACE_in_process_block2342 = frozenset([4, 11, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_process_expr_in_process_block2344 = frozenset([4, 11, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_CCBRACE_in_process_block2347 = frozenset([1])
    FOLLOW_OBRACE_in_process_trans2373 = frozenset([49])
    FOLLOW_ID_in_process_trans2375 = frozenset([24])
    FOLLOW_COMMA_in_process_trans2377 = frozenset([4, 45, 49])
    FOLLOW_process_events_in_process_trans2379 = frozenset([21, 24])
    FOLLOW_process_finalstate_in_process_trans2381 = frozenset([21, 24])
    FOLLOW_CBRACE_in_process_trans2384 = frozenset([1])
    FOLLOW_COMMA_in_process_finalstate2407 = frozenset([49, 104])
    FOLLOW_process_finalident_in_process_finalstate2409 = frozenset([1])
    FOLLOW_expressions_in_process_expr2462 = frozenset([1])
    FOLLOW_network_send_in_process_expr2466 = frozenset([1])
    FOLLOW_network_mcast_in_process_expr2470 = frozenset([1])
    FOLLOW_network_bcast_in_process_expr2474 = frozenset([1])
    FOLLOW_transaction_in_process_expr2477 = frozenset([1])
    FOLLOW_AWAIT_in_transaction2487 = frozenset([81])
    FOLLOW_OCBRACE_in_transaction2489 = frozenset([22, 108])
    FOLLOW_trans_in_transaction2491 = frozenset([22, 108])
    FOLLOW_CCBRACE_in_transaction2494 = frozenset([1])
    FOLLOW_WHEN_in_trans2514 = frozenset([49])
    FOLLOW_ID_in_trans2516 = frozenset([32])
    FOLLOW_DDOT_in_trans2518 = frozenset([1, 4, 11, 17, 49, 51, 76, 102, 104, 106, 121])
    FOLLOW_trans_body_in_trans2520 = frozenset([1, 4, 11, 17, 49, 51, 76, 102, 104, 106, 121])
    FOLLOW_expressions_in_trans_body2553 = frozenset([1])
    FOLLOW_next_trans_in_trans_body2557 = frozenset([1])
    FOLLOW_next_break_in_trans_body2561 = frozenset([1])
    FOLLOW_transaction_in_trans_body2565 = frozenset([1])
    FOLLOW_network_send_in_trans_body2569 = frozenset([1])
    FOLLOW_network_mcast_in_trans_body2573 = frozenset([1])
    FOLLOW_network_bcast_in_trans_body2577 = frozenset([1])
    FOLLOW_NEXT_in_next_trans2595 = frozenset([81])
    FOLLOW_OCBRACE_in_next_trans2597 = frozenset([22, 108])
    FOLLOW_trans_in_next_trans2599 = frozenset([22, 108])
    FOLLOW_CCBRACE_in_next_trans2602 = frozenset([1])
    FOLLOW_BREAK_in_next_break2623 = frozenset([95])
    FOLLOW_SEMICOLON_in_next_break2625 = frozenset([1])
    FOLLOW_assignment_in_expressions2641 = frozenset([1])
    FOLLOW_conditional_in_expressions2645 = frozenset([1])
    FOLLOW_object_block_in_expressions2649 = frozenset([1])
    FOLLOW_set_block_in_expressions2653 = frozenset([1])
    FOLLOW_internal_event_block_in_expressions2657 = frozenset([1])
    FOLLOW_msg_stall_in_expressions2661 = frozenset([1])
    FOLLOW_set_access_in_expressions2665 = frozenset([1])
    FOLLOW_undefine_in_expressions2669 = frozenset([1])
    FOLLOW_process_finalident_in_assignment2676 = frozenset([42])
    FOLLOW_EQUALSIGN_in_assignment2678 = frozenset([14, 49, 56, 78])
    FOLLOW_assign_types_in_assignment2680 = frozenset([95])
    FOLLOW_SEMICOLON_in_assignment2682 = frozenset([1])
    FOLLOW_object_expr_in_assign_types2704 = frozenset([1])
    FOLLOW_message_constr_in_assign_types2708 = frozenset([1])
    FOLLOW_math_op_in_assign_types2712 = frozenset([1])
    FOLLOW_set_func_in_assign_types2716 = frozenset([1])
    FOLLOW_INT_in_assign_types2720 = frozenset([1])
    FOLLOW_BOOL_in_assign_types2724 = frozenset([1])
    FOLLOW_NID_in_assign_types2728 = frozenset([1])
    FOLLOW_val_range_in_math_op2739 = frozenset([67, 83])
    FOLLOW_set_in_math_op2741 = frozenset([49, 56])
    FOLLOW_val_range_in_math_op2749 = frozenset([1])
    FOLLOW_STALL_in_msg_stall2755 = frozenset([95])
    FOLLOW_SEMICOLON_in_msg_stall2757 = frozenset([1])
    FOLLOW_ACCESS_in_set_access2769 = frozenset([95])
    FOLLOW_SEMICOLON_in_set_access2771 = frozenset([1])
    FOLLOW_UNDEF_in_undefine2785 = frozenset([49])
    FOLLOW_ID_in_undefine2787 = frozenset([95])
    FOLLOW_SEMICOLON_in_undefine2789 = frozenset([1])
    FOLLOW_if_stmt_in_conditional2806 = frozenset([1])
    FOLLOW_ifnot_stmt_in_conditional2810 = frozenset([1])
    FOLLOW_IF_in_if_stmt2829 = frozenset([14, 49, 56, 78, 80])
    FOLLOW_cond_comb_in_if_stmt2831 = frozenset([81])
    FOLLOW_OCBRACE_in_if_stmt2833 = frozenset([4, 11, 17, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_if_expression_in_if_stmt2835 = frozenset([22])
    FOLLOW_CCBRACE_in_if_stmt2837 = frozenset([1, 37])
    FOLLOW_ELSE_in_if_stmt2844 = frozenset([81])
    FOLLOW_OCBRACE_in_if_stmt2848 = frozenset([4, 11, 17, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_else_expression_in_if_stmt2850 = frozenset([22])
    FOLLOW_CCBRACE_in_if_stmt2852 = frozenset([1, 37])
    FOLLOW_IF_in_ifnot_stmt2958 = frozenset([73])
    FOLLOW_NEG_in_ifnot_stmt2960 = frozenset([14, 49, 56, 78, 80])
    FOLLOW_cond_comb_in_ifnot_stmt2962 = frozenset([81])
    FOLLOW_OCBRACE_in_ifnot_stmt2964 = frozenset([4, 11, 17, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_if_expression_in_ifnot_stmt2966 = frozenset([22])
    FOLLOW_CCBRACE_in_ifnot_stmt2968 = frozenset([1, 37])
    FOLLOW_ELSE_in_ifnot_stmt2975 = frozenset([81])
    FOLLOW_OCBRACE_in_ifnot_stmt2979 = frozenset([4, 11, 17, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_else_expression_in_ifnot_stmt2981 = frozenset([22])
    FOLLOW_CCBRACE_in_ifnot_stmt2983 = frozenset([1, 37])
    FOLLOW_exprwbreak_in_if_expression3084 = frozenset([1, 4, 11, 17, 49, 51, 102, 104, 106, 121])
    FOLLOW_exprwbreak_in_else_expression3099 = frozenset([1, 4, 11, 17, 49, 51, 102, 104, 106, 121])
    FOLLOW_expressions_in_exprwbreak3114 = frozenset([1])
    FOLLOW_network_send_in_exprwbreak3118 = frozenset([1])
    FOLLOW_network_mcast_in_exprwbreak3122 = frozenset([1])
    FOLLOW_network_bcast_in_exprwbreak3126 = frozenset([1])
    FOLLOW_transaction_in_exprwbreak3130 = frozenset([1])
    FOLLOW_next_break_in_exprwbreak3134 = frozenset([1])
    FOLLOW_cond_rel_in_cond_comb3148 = frozenset([1, 112, 149])
    FOLLOW_combinatorial_operator_in_cond_comb3151 = frozenset([14, 49, 56, 78, 80])
    FOLLOW_cond_rel_in_cond_comb3153 = frozenset([1, 112, 149])
    FOLLOW_OBRACE_in_cond_rel3170 = frozenset([14, 49, 56, 78, 80])
    FOLLOW_cond_sel_in_cond_rel3173 = frozenset([1, 21])
    FOLLOW_CBRACE_in_cond_rel3175 = frozenset([1, 21])
    FOLLOW_cond_type_expr_in_cond_sel3199 = frozenset([1, 111, 113, 114, 115, 116, 117])
    FOLLOW_relational_operator_in_cond_sel3202 = frozenset([14, 49, 56, 78])
    FOLLOW_cond_type_expr_in_cond_sel3204 = frozenset([1, 111, 113, 114, 115, 116, 117])
    FOLLOW_cond_types_in_cond_type_expr3224 = frozenset([1, 67, 71, 83])
    FOLLOW_set_in_cond_type_expr3227 = frozenset([14, 49, 56, 78])
    FOLLOW_cond_types_in_cond_type_expr3239 = frozenset([1, 67, 71, 83])
    FOLLOW_object_expr_in_cond_types3260 = frozenset([1])
    FOLLOW_set_func_in_cond_types3264 = frozenset([1])
    FOLLOW_INT_in_cond_types3268 = frozenset([1])
    FOLLOW_BOOL_in_cond_types3272 = frozenset([1])
    FOLLOW_NID_in_cond_types3276 = frozenset([1])
    FOLLOW_policy_op_type_in_policy_op3308 = frozenset([1, 149])
    FOLLOW_149_in_policy_op3311 = frozenset([125, 129, 130, 134])
    FOLLOW_policy_op_type_in_policy_op3313 = frozenset([1, 149])
    FOLLOW_135_in_policy_op3330 = frozenset([1])
    FOLLOW_policy_data_type_in_policy_data3408 = frozenset([1, 149])
    FOLLOW_149_in_policy_data3411 = frozenset([119, 120, 124, 125, 127])
    FOLLOW_policy_data_type_in_policy_data3413 = frozenset([1, 149])
    FOLLOW_135_in_policy_data3430 = frozenset([1])
    FOLLOW_policy_coh_type_in_policy_coh3500 = frozenset([1, 149])
    FOLLOW_149_in_policy_coh3503 = frozenset([139, 144])
    FOLLOW_policy_coh_type_in_policy_coh3505 = frozenset([1, 149])
    FOLLOW_135_in_policy_coh3522 = frozenset([1])
    FOLLOW_ID_in_label_state3579 = frozenset([80])
    FOLLOW_OBRACE_in_label_state3581 = frozenset([125, 129, 130, 134, 135])
    FOLLOW_policy_op_in_label_state3583 = frozenset([24])
    FOLLOW_COMMA_in_label_state3585 = frozenset([119, 120, 124, 125, 127, 135])
    FOLLOW_policy_data_in_label_state3587 = frozenset([24])
    FOLLOW_COMMA_in_label_state3589 = frozenset([135, 139, 144])
    FOLLOW_policy_coh_in_label_state3591 = frozenset([21])
    FOLLOW_CBRACE_in_label_state3593 = frozenset([1])
    FOLLOW_ID_in_label_message3617 = frozenset([80])
    FOLLOW_OBRACE_in_label_message3619 = frozenset([125, 129, 130, 134, 135])
    FOLLOW_policy_op_in_label_message3621 = frozenset([24])
    FOLLOW_COMMA_in_label_message3623 = frozenset([119, 120, 124, 125, 127, 135])
    FOLLOW_policy_data_in_label_message3625 = frozenset([24])
    FOLLOW_COMMA_in_label_message3627 = frozenset([135, 139, 144])
    FOLLOW_policy_coh_in_label_message3629 = frozenset([21])
    FOLLOW_CBRACE_in_label_message3631 = frozenset([1])
    FOLLOW_DATA_in_data_rule3655 = frozenset([80])
    FOLLOW_OBRACE_in_data_rule3657 = frozenset([49])
    FOLLOW_label_state_in_data_rule3659 = frozenset([21])
    FOLLOW_CBRACE_in_data_rule3661 = frozenset([95])
    FOLLOW_SEMICOLON_in_data_rule3663 = frozenset([1])
    FOLLOW_122_in_local_rule3680 = frozenset([80])
    FOLLOW_OBRACE_in_local_rule3682 = frozenset([49])
    FOLLOW_label_state_in_local_rule3684 = frozenset([24])
    FOLLOW_COMMA_in_local_rule3686 = frozenset([49])
    FOLLOW_label_message_in_local_rule3688 = frozenset([24])
    FOLLOW_COMMA_in_local_rule3690 = frozenset([49])
    FOLLOW_label_state_in_local_rule3692 = frozenset([21])
    FOLLOW_CBRACE_in_local_rule3694 = frozenset([95])
    FOLLOW_SEMICOLON_in_local_rule3696 = frozenset([1])
    FOLLOW_145_in_rule_post_action3716 = frozenset([42])
    FOLLOW_EQUALSIGN_in_rule_post_action3718 = frozenset([81])
    FOLLOW_OCBRACE_in_rule_post_action3720 = frozenset([4, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_expressions_in_rule_post_action3722 = frozenset([4, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_CCBRACE_in_rule_post_action3725 = frozenset([1])
    FOLLOW_146_in_rule_pre_action3740 = frozenset([42])
    FOLLOW_EQUALSIGN_in_rule_pre_action3742 = frozenset([81])
    FOLLOW_OCBRACE_in_rule_pre_action3744 = frozenset([4, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_expressions_in_rule_pre_action3746 = frozenset([4, 22, 49, 51, 102, 104, 106, 121])
    FOLLOW_CCBRACE_in_rule_pre_action3749 = frozenset([1])
    FOLLOW_131_in_rule3765 = frozenset([80])
    FOLLOW_OBRACE_in_rule3767 = frozenset([49])
    FOLLOW_label_state_in_rule3769 = frozenset([24])
    FOLLOW_COMMA_in_rule3771 = frozenset([49])
    FOLLOW_label_message_in_rule3773 = frozenset([24])
    FOLLOW_COMMA_in_rule3775 = frozenset([49])
    FOLLOW_label_state_in_rule3777 = frozenset([21, 24])
    FOLLOW_COMMA_in_rule3784 = frozenset([146])
    FOLLOW_rule_pre_action_in_rule3786 = frozenset([21, 24])
    FOLLOW_COMMA_in_rule3791 = frozenset([145])
    FOLLOW_rule_post_action_in_rule3793 = frozenset([21])
    FOLLOW_CBRACE_in_rule3797 = frozenset([95])
    FOLLOW_SEMICOLON_in_rule3799 = frozenset([1])
    FOLLOW_data_rule_in_policy_rule3827 = frozenset([1])
    FOLLOW_local_rule_in_policy_rule3831 = frozenset([1])
    FOLLOW_rule_in_policy_rule3835 = frozenset([1])
    FOLLOW_128_in_policy_block3842 = frozenset([49])
    FOLLOW_ID_in_policy_block3844 = frozenset([81])
    FOLLOW_OCBRACE_in_policy_block3846 = frozenset([22, 29, 122, 131])
    FOLLOW_policy_rule_in_policy_block3848 = frozenset([22, 29, 122, 131])
    FOLLOW_CCBRACE_in_policy_block3851 = frozenset([1])
    FOLLOW_policy_block_in_policy_file3869 = frozenset([1, 128])



def main(argv, stdin=sys.stdin, stdout=sys.stdout, stderr=sys.stderr):
    from antlr3.main import ParserMain
    main = ParserMain("ProtoCCLexer", ProtoCCParser)

    main.stdin = stdin
    main.stdout = stdout
    main.stderr = stderr
    main.execute(argv)



if __name__ == '__main__':
    main(sys.argv)
