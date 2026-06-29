import asyncio
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
import os
from dotenv import load_dotenv
from openai import OpenAI
import json

# loading environment varibles

load_dotenv()

# instantiating openai 
openai_client = OpenAI()

# setting mcp server execution template for mcp client

server_params = StdioServerParameters(
    command = 'uv',
    args = ['run', 'custom_mcp_server2.py']
)

# creating main function 

async def main():

    # creating communication channel between client and server
    print("Establising communication channel between client and server")
    async with stdio_client(server_params) as (read_stream, write_stream):
        
        # defining the manager who will manage client server communication
        print("Manager created that will manage client and server communication")
        async with ClientSession(read_stream, write_stream) as session:


            await session.initialize()

            print("HandShake Successfully between client and server")

            # asking server for tools
            tools_list = await session.list_tools()

            # print(f'Tools return by server : {tools_list}')

            # converting the server returned tools object into openai tools format
            
            print("Converting server tools list object into Openai tools format")
            openai_tools_list = [
                {
                    "type": "function",
                    "function" : {
                        "name":tool.name,
                        "description": tool.description,
                        "parameters": tool.inputSchema,
                    }
                }
                for tool in tools_list.tools
            ]


            # print(f'Openai tools format is : {openai_tools_list}')

            # user_prompt = "Hello AI! mery pass 50 usd hain onko convert kron pkr main or exchange rate hai 287.5"
            user_prompt = "hello mera name aizaz hai"
            print(f'user query > {user_prompt}')

            # now lets send our query to direct openai 

            response =  openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": user_prompt}],
                tools = openai_tools_list,
                tool_choice = "auto"
            )


            # print(response)
            message = response.choices[0].message
            # print(message)

            if message.tool_calls:

                for tool_call in message.tool_calls:

                    tool_name = tool_call.function.name
                    # now parsing the tool arguments which we got above into json bcz right now its string but to pass these to mcp server, it needs to be parsed into json 
                    tool_arguments = json.loads(tool_call.function.arguments)
                    print(f'Tool name : {tool_name}')
                    print(f'Arguments : {tool_arguments}')

                    print(f'Executing tool {tool_name} on mcp server')
                    tool_result = await session.call_tool(name = tool_name , arguments = tool_arguments)

                    # now printing raw response form server after tool execution
                    print(f'Server RAW Result : {tool_result.content[0].text}')
             
                 

if __name__ == "__main__":
    asyncio.run(main())