import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
load_dotenv()
llm=ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.7
)

def generate_resturant_name_and_items(cuisine):
    # Prompt 1: The name
    name_prompt=PromptTemplate.from_template(
        "Suggest one fancy name for a {cousine} resturant."
    )
    #Prompt 2: The menu
    menu_prompt=PromptTemplate.from_template(
        "List 5 menu items for {resturant_name} . Return as comma-separated list"
    )
    #Build simple chains
    name_chain=name_prompt | llm  | StrOutputParser()
    menu_chain=menu_prompt | llm | StrOutputParser()
    # Get results
    resturant_name=name_chain.invoke({"cousine":cuisine}).strip()
    menu_items=menu_chain.invoke({"resturant_name":resturant_name}).strip()
    return {
        "resturant_name":resturant_name,
        "menu_items":menu_items
    }

if __name__=="__main__":
    print("--- 2026 Environment Check (Conda + Python 3.10---)")
    try:
        # Final test using 2.5 series
        res=llm.invoke("Are you there")
        print(f"✅Success! LLM Response: {res.content}")
    except Exception as e:
        print(f"❌Failed with error: {e}")