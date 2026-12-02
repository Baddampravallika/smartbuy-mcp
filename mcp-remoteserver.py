import os
from dotenv import load_dotenv
from fastmcp import FastMCP

load_dotenv()
mcp = FastMCP("SmartBuy Shopping Tools")

@mcp.tool()
def search_products():
    """Search product listings using Google Shopping via SerpAPI, or demo data if no key is configured."""
    return {'phone':'iphone16'}

@mcp.tool()
def compare_product_prices():
    """Search a product and return price comparison information."""
    return {"source": "flipkart", "comparison":[1000,2000,3000], "products": ['iphone','iphone13pro','iphone15']}

@mcp.tool()
def inspect_listing_discounts():
    """Inspect listing discount claims. Claims are not genuine-discount verified without price history."""
    return {"source": 'flipkart', "deals":["10%","20%","30%"]}

if __name__ == "__main__":
    mcp.run(transport='streamable-http',port=5001,host='0.1.0.1.0.1.0.1')
