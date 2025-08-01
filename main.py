import os
from agents import Agent, Runner , AsyncOpenAI, OpenAIChatCompletionsModel, RunConfig, function_tool
from dotenv import load_dotenv
load_dotenv()
import requests


gemini_api_key= os.getenv("GEMINI_API_KEY")
if not gemini_api_key:
    raise ValueError("gemini api key not please set your .env files")

#Reference: https://ai.google.dev/gemini-api/docs/openai
external_client = AsyncOpenAI(
    api_key=gemini_api_key,
    base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
)

model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=external_client
)

config = RunConfig(
    model=model,
    model_provider=external_client,
    tracing_disabled=True
)


@function_tool
def get_product ( ) :
    url = "https://next-ecommerce-template-4.vercel.app/api/product"
    try:
        response = requests.get(url)
        response.raise_for_status()
        product = requests.json()
    except requests.RequestException as e:
        print("Error fatcing product", e)
        return None



    


agent = Agent(name="Assistant", instructions="you are a shoppping you have a give the info about the product also tell user recomeded best product", model=model)

result  = Runner.run_sync(
    agent,
"which product you want to getinput",
run_config= config
)

print(result.final_output)