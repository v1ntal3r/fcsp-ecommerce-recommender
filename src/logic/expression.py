"""Logical expressions over the product variables P, Q, R, S, T.

Owner: Vincent. Operators: ∧ ∨ ¬ → ↔ (also: and, or, not, ->, <->).
Variables (group doc, section 4):
    P = price < 50 EUR, Q = rating >= 4.0, R = discount >= 20 %,
    S = is_bestseller, T = review_count >= 1,000
"""

from __future__ import annotations
import itertools

MAX_PRICE = 50
MIN_RATING = 4.0
MIN_DISCOUNT = 20
MIN_POPULAR = 1000


VARIABLES = {
    "P": lambda product: product.price < MAX_PRICE,
    "Q": lambda product: product.rating >= MIN_RATING,
    "R": lambda product: product.discount >= MIN_DISCOUNT,
    "S": lambda product: product.is_bestseller,
    "T": lambda product: product.review_count >= MIN_POPULAR
}
SYMBOLS = {"∧", "∨", "¬", "→", "↔", "(", ")"}


ALIASES = {
    "AND": "∧",
    "OR": "∨",
    "NOT": "¬",
    "->": "→",
    "<->": "↔"
}


def variable_value(name, product): 
    """Find the truth value of any variable in P-T"""
    
    if name not in VARIABLES:
        raise ValueError(f"Unknown variable '{name}' – use P, Q, R, S, T")
    return VARIABLES[name](product)


def tokenize(text):
    """Split an expression into tokens
    Accept symbols, words and errors via dictionaries
    Deliberatly not accepting "PandQ" because it is hard to tell if it was intentional
    raising value error for unknowns
    """
    i = 0
    results = []
    while i < len(text): 
        if text[i].isalpha(): 
            start = i
            while i < len(text) and text[i].isalpha(): 
                i += 1
            word = text[start:i]
            if word.upper() in VARIABLES:
                results.append(text[start:i].upper())
            elif word.upper() in ALIASES:
                results.append(ALIASES[word.upper()])
            else:
                raise ValueError(f"Unexpected word '{text[start:i]}' at position {start} to {i-1}")
        elif text.startswith("->", i):
            results.append(ALIASES["->"])
            i += 2
        elif text.startswith("<->", i):
            results.append(ALIASES["<->"])
            i += 3
        elif text[i] in SYMBOLS: 
            results.append(text[i])
            i += 1
        elif text[i].isspace():
            i += 1
        else: 
            raise ValueError(f"Unexpected character '{text[i]}' at position {i}")
    return results


class LogicExpression:
    """A parsed expression such as (P ∧ Q) → ¬R."""

    def __init__(self, text: str) -> None:
        """turns text into tokens and that into a tree that is created through self._parse_equiv to later evaluate the logical expression
        Raises error when an enexpected character or value appears        """
        self.text = text
        self._tokens = tokenize(text)
        self._pos = 0
        self.tree = self._parse_equiv()
        if self._peek() != None: 
            raise ValueError(f"Unexpected {self._peek()} Token")
    
    def _peek(self):
        """peek looks at the current positions token, only looks no action, as long as its within the length, if it isnt
        then it returns none showing the text is over"""
        if self._pos < len(self._tokens):
            return self._tokens[self._pos]
        else:
            return None
        
    def _advance(self):
        """first look at the current token in peek then move the position one to the right and return the token""" 
        token = self._peek()
        self._pos += 1
        return token
    
    
    def _parse_not(self):
        """highest step of figuring out what it is, the not condition, if peek is not "not"then pass it on, else call 
        itself recursivly so a double not is possible"""
        if self._peek() == "¬": 
            self._advance()
            return ("¬", self._parse_not())
        return self._parse_atom()

        
    def _parse_atom(self): 
        """after checking the token for not next check """
        token = self._advance()
        if token in VARIABLES:
            return token
        if token == "(": 
            inner = self._parse_equiv()
            if self._advance() != ")": 
                raise ValueError("Closing bracket expected")
            return inner
        if token is None: 
            raise ValueError("Expression ended to early")
        raise ValueError(f"{token} was unexpected")
    
    
    def _parse_and(self): 
        left = self._parse_not()
        while self._peek() == "∧": 
            self._advance()
            right = self._parse_not()
            left = ( "∧", left, right)
        return left
            
            
    def _parse_or(self): 
        left = self._parse_and()
        while self._peek() == "∨": 
            self._advance()
            right = self._parse_and()
            left = ("∨", left, right)
        return left
        
    
    def _parse_implies(self): 
        left = self._parse_or()
        if self._peek() == "→":
            self._advance()
            right = self._parse_implies()
            return ("→", left, right)
        return left
    
    def _parse_equiv(self):
        left = self._parse_implies()
        while self._peek() == "↔": 
            self._advance()
            right = self._parse_implies()
            left = ( "↔", left, right)
        return left
        
        
    def evaluate(self, product) -> bool:
        """Truth value of the expression for one product."""
        values = {}
        for letter in VARIABLES: 
            values[letter] = variable_value(letter, product)
        return self._eval(self.tree, values)
        
    def _eval(self, node, values):
        if isinstance(node, str):
            return values[node.upper()]
        if node[0] == "¬": 
            return not self._eval(node[1], values)
        operator, left, right = node
        a = self._eval(left, values)
        b = self._eval(right, values)
        if operator == "∧":
            return a and b
        if operator == "∨":
            return a or b
        if operator == "→":
            return not a or b
        if operator == "↔":
            return a == b
        
        
    def truth_table(self) -> list[tuple[dict, bool]]:
        """Every combination of the variables with the result."""
        table = []
        rows = itertools.product([False, True], repeat=len(VARIABLES))
        for row in rows: 
            values = dict(zip(VARIABLES, row))
            result = self._eval(self.tree, values)
            table.append((values, result))
        return table


    def is_equivalent(self, other: LogicExpression) -> bool:
        """True if both expressions agree on every row."""
        table_a = self.truth_table()
        table_b = other.truth_table()
        for row_a, row_b in zip(table_a, table_b): 
            if row_a[1] != row_b[1]: 
                return False
        return True
            

