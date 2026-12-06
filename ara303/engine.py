from __future__ import annotations
import ast
import sympy as sp

_ALLOWED_FUNCTIONS = {
    "sin": sp.sin, "cos": sp.cos, "tan": sp.tan,
    "sqrt": sp.sqrt, "exp": sp.exp, "log": sp.log,
    "ln": sp.log, "abs": sp.Abs,
}
_ALLOWED_CONSTANTS = {"pi": sp.pi, "E": sp.E, "e": sp.E}
_ALLOWED_BINOPS = {ast.Add: lambda a,b:a+b, ast.Sub:lambda a,b:a-b,
                   ast.Mult:lambda a,b:a*b, ast.Div:lambda a,b:a/b,
                   ast.Pow:lambda a,b:a**b}

class ExpressionError(ValueError):
    pass

def parse_expression(source: str) -> sp.Expr:
    if not source or len(source) > 240:
        raise ExpressionError("Digite uma expressão com até 240 caracteres.")
    try:
        tree = ast.parse(source.replace("^", "**"), mode="eval")
        if sum(1 for _ in ast.walk(tree)) > 100:
            raise ExpressionError("A expressão ficou longa demais; tente dividi-la em partes menores.")
        return _convert(tree.body)
    except ExpressionError:
        raise
    except Exception as exc:
        raise ExpressionError("Não consegui interpretar a expressão. Use x, números, +, -, *, /, ^ e funções como sin(x).") from exc

def _convert(node):
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return sp.Rational(str(node.value))
    if isinstance(node, ast.Name):
        if node.id in _ALLOWED_CONSTANTS: return _ALLOWED_CONSTANTS[node.id]
        if node.id in _ALLOWED_FUNCTIONS: raise ExpressionError("Use a função com parênteses, por exemplo sin(x).")
        if not node.id.isidentifier() or len(node.id) > 2: raise ExpressionError("Use x como variável e nomes simples para parâmetros.")
        return sp.Symbol(node.id, real=True)
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = _convert(node.operand)
        return value if isinstance(node.op, ast.UAdd) else -value
    if isinstance(node, ast.BinOp) and type(node.op) in _ALLOWED_BINOPS:
        left, right = _convert(node.left), _convert(node.right)
        if isinstance(node.op, ast.Pow) and right.is_number and right.is_integer and abs(int(right)) > 100:
            raise ExpressionError("Para manter o cálculo ágil, use expoentes inteiros entre -100 e 100.")
        return _ALLOWED_BINOPS[type(node.op)](left, right)
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _ALLOWED_FUNCTIONS and len(node.args) == 1 and not node.keywords:
        return _ALLOWED_FUNCTIONS[node.func.id](_convert(node.args[0]))
    raise ExpressionError("Expressão não suportada. São aceitas operações aritméticas e funções matemáticas comuns.")

def _format(expr):
    return sp.sstr(expr)

def solve(operation: str, expression: str, variable: str = "x", point: str = "0") -> dict:
    if variable not in {"x", "t", "u"}:
        raise ExpressionError("Escolha x, t ou u como variável.")
    x = sp.Symbol(variable, real=True)
    expr = parse_expression(expression)
    if operation == "derivative":
        result = sp.diff(expr, x)
        steps = [f"Função: f({variable}) = {_format(expr)}", f"Aplicamos as regras de derivação em relação a {variable}.", f"Simplificamos o resultado: f′({variable}) = {_format(result)}."]
        hint = _derivative_hint(expr, x)
    elif operation == "integral":
        result = sp.integrate(expr, x)
        if result.has(sp.Integral):
            steps = [f"Integral identificada: ∫({_format(expr)}) d{variable}.", "O SymPy manteve uma forma integral porque não encontrou uma primitiva elementar nesta forma."]
        else:
            steps = [f"Integral: ∫({_format(expr)}) d{variable}.", "Buscamos uma primitiva cuja derivada reproduza o integrando.", f"Resultado: {_format(result)} + C."]
        hint = "A constante C representa a família de primitivas."
    elif operation == "limit":
        p = parse_expression(point)
        result = sp.limit(expr, x, p)
        steps = [f"Expressão: {_format(expr)}.", f"Aproximamos {variable} de {_format(p)}.", f"Limite: {_format(result)}."]
        hint = "O limite descreve o comportamento da função perto do ponto, mesmo quando o valor no ponto é diferente."
    else:
        raise ExpressionError("Operação inválida. Escolha derivada, integral ou limite.")
    return {"operation":operation,"expression":_format(expr),"result":_format(result),"steps":steps,"hint":hint}

def _derivative_hint(expr, x):
    if expr == x**2: return "Regra da potência: d(xⁿ)/dx = n·xⁿ⁻¹."
    if expr.func == sp.sin: return "Regra trigonométrica: d(sin x)/dx = cos x."
    if expr.func == sp.cos: return "Regra trigonométrica: d(cos x)/dx = −sin x."
    if expr.is_Add: return "Regra da soma: derivamos cada parcela separadamente."
    if expr.is_Mul: return "Produto de funções: aplicamos a regra do produto quando necessário."
    if expr.is_Pow: return "Potência: aplicamos a regra da potência e, quando necessário, a regra da cadeia."
    return "A resposta é simbólica e pode ser verificada derivando o resultado."
