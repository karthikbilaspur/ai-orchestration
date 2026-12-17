import ast, operator
from collections.abc import Callable
from typing import cast


def _truediv(left: int | float, right: int | float) -> int | float:
    return left / right


def _power(left: int | float, right: int | float) -> int | float:
    return left**right


OPS: dict[type[ast.AST], Callable[..., int | float]] = cast(
    dict[type[ast.AST], Callable[..., int | float]],
    {
        ast.Add: operator.add,
        ast.Sub: operator.sub,
        ast.Mult: operator.mul,
        ast.Div: cast(Callable[..., int | float], _truediv),
        ast.Pow: cast(Callable[..., int | float], _power),
        ast.Mod: operator.mod,
        ast.USub: operator.neg,
    },
)
def _eval(node: ast.AST) -> int | float:
    if isinstance(node, ast.Expression): return _eval(node.body)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)): return node.value
    if isinstance(node, ast.BinOp) and type(node.op) in OPS: return OPS[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and type(node.op) in OPS: return OPS[type(node.op)](_eval(node.operand))
    raise ValueError("Unsupported expression")
def calculator(expression: str) -> dict[str, str | int | float]:
    try:
        result = _eval(ast.parse(expression.strip(), mode="eval"))
        return {"expression": expression, "result": result}
    except Exception as e:
        return {"expression": expression, "error": str(e)}
