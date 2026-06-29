from mcp.server.fastmcp import FastMCP

# initialization of mcp server

my_mcp_server = FastMCP()


# defining custom tools for our mcp server

@my_mcp_server.tool()

def greeting(name:str)->str:
    """tool to greet user
    
    Args:
        name: Name of user
    """
    return f'Hi! {name}, Nice to meet you'

@my_mcp_server.tool()
def usd_to_pkr(amount: float, exchange_rate: float)->float:
    """Tool to convert USD to PKR 
    
    Args:
    
        amount: the value to convert into PKR
        exhange_rate : the rate at which USD is currently available in market
        
    """
    return amount*exchange_rate


my_mcp_server.run(transport="stdio")
    