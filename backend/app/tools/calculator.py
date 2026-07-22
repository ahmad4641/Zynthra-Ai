import ast
import operator
from app.tools import BaseTool, register_tool

# Safe mathematical operations
_OPERATORS = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.USub: operator.neg
}

def safe_eval(node):
    if isinstance(node, ast.Num):  # <number>
        return node.n
    elif isinstance(node, ast.BinOp):  # <left> <operator> <right>
        return _OPERATORS[type(node.op)](safe_eval(node.left), safe_eval(node.right))
    elif isinstance(node, ast.UnaryOp):  # <operator> <operand> e.g., -1
        return _OPERATORS[type(node.op)](safe_eval(node.operand))
    else:
        raise TypeError(node)

@register_tool
class CalculatorTool(BaseTool):
    name = "calculator"
    description = "Evaluates basic mathematical expressions safely. Use this to do math instead of calculating it yourself."
    parameters = {
        "type": "object",
        "properties": {
            "expression": {
                "type": "string",
                "description": "The mathematical expression to evaluate (e.g., '2 + 2 * 3')"
            }
        },
        "required": ["expression"]
    }

    def execute(self, expression: str) -> str:
        try:
            result = safe_eval(ast.parse(expression, mode='eval').body)
            return str(result)
        except Exception as e:
            return f"Error evaluating expression: {str(e)}"
