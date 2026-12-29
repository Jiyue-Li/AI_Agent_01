from langchain_core.tools import tool
from pydantic import BaseModel, Field

class AddInputArgs(BaseModel):
    a: float = Field(description="first number")
    b: float = Field(description="second number")

@tool(
    description="add two numbers",
    args_schema=AddInputArgs,
    return_direct=True,
)
def add(a: float, b: float) -> float:
    """add two numbers"""
    return a + b

@tool(
    description="subtract two numbers",
    args_schema=AddInputArgs,
    return_direct=True,
)
def subtract(a: float, b: float) -> float:
    """subtract two numbers"""
    return a - b

@tool(
    description="multiply two numbers",
    args_schema=AddInputArgs,
    return_direct=True,
)
def multiply(a: float, b: float) -> float:
    """multiply two numbers"""
    return a * b

class DivideInputArgs(BaseModel):
    a: float = Field(description="numerator")
    b: float = Field(description="denominator")

@tool(
    description="divide two numbers",
    args_schema=DivideInputArgs,
    return_direct=True,
)
def divide(a: float, b: float) -> float:
    """divide two numbers""" 
    if b == 0:
        raise ValueError("Denominator cannot be zero.")
    return a / b

# print(add.invoke({"a": 1, "b": 2}))   # 3.0