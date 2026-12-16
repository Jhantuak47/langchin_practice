from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage
from langsmith import traceable

load_dotenv()  

MAX_ITERATION=10
model = "qwen3.5:0.8b"


@tool
def get_product_price(product: str) -> float:
    """loop up for the price of a product in the catalog."""
    print(f"   >> Executing get prodct price (product = {product})")

    prices = {
        "laptop": 1200,
        "headphones": 145.89,
        "keyboard": 89.90
    }

    return prices.get(product, 0)


@tool
def apply_discount(price: float, discount_tier: str) -> float:
    """Apply a discount tier to a price and return the final price.
    Available tiers: bronze, silver, gols
    """

    print(f"   >> Ececuting apply discount (price={price}), (discount_rate) = {discount_tier}")

    discount_percentages = {
        "bronze": 5,
        "silver": 12,
        "gold": 23
    }

    discount = discount_percentages.get(discount_tier)

    return round(price * (1-discount / 100), 2)


# Agent loop


@traceable(name="LangChain Agent Loop")
def run_agent(question: str):
   tools = [get_product_price, apply_discount]
   tool_dict = {
       t.name: t for t in tools
   }
   print(f"tool dict: ({tool_dict})")
   llm = init_chat_model(f"ollama: {model}", temperature=0)
   llm_with_tools = llm.bind_tools(tools)

   print(f"Question: {question}")
   print(" = " * 60)


print(f"module name = ({__name__})")

if __name__ == "__main__":
    print("Hello Langchiain agent (.bind_tools)!")
    print()

    print(run_agent("What is the price of a laptop after applying a gold discount?"))