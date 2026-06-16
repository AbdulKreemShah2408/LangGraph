from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
# from langchain_google_genai import ChatGoogleGenerativeAI
import os
from langchain_groq import ChatGroq
generation_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a twitter techie influencer assistant tasked with writing excellent twitter posts."
            " Generate the best twitter post possible for the user's request."
            " If the user provides critique, respond with a revised version of your previous attempts.",
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
)
reflection_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a viral twitter influencer grading a tweet. Generate critique and recommendations for the user's tweet."
            "Always provide detailed recommendations, including requests for length, virality, style, etc.",
        ),
        MessagesPlaceholder(variable_name="messages"),
    ]
)
# llm =ChatGoogleGenerativeAI(model="gemini-2.0-flash")
llm = ChatGroq(
    model="llama-3.1-8b-instant", # Jo model humne pehle update kiya tha
    temperature=0.7,
    groq_api_key=os.environ.get("GROQ_API_KEY") # Agar env me set hai to yeh dene ki zaroorat bhi nahi
)
generation_chain = generation_prompt | llm
reflection_chain = reflection_prompt | llm
