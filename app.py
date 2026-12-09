import os

import numexpr
import streamlit as st
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain.chains import LLMChain
from langchain.prompts import PromptTemplate
from langchain_community.utilities import WikipediaAPIWrapper
from langchain.agents import Tool, initialize_agent, AgentType
from langchain_community.callbacks import StreamlitCallbackHandler

load_dotenv()

## Set up the Streamlit app
st.set_page_config(page_title="Text To Math Problem Solver And Data Search Assistant", page_icon="🧮")
st.title("Text To Math Problem Solver Using Groq")

groq_api_key = st.sidebar.text_input(
    label="Groq API Key",
    type="password",
    value=os.getenv("GROQ_API_KEY", ""),
).strip()
model_name = st.sidebar.selectbox("Model", ["openai/gpt-oss-120b", "openai/gpt-oss-20b"])

if not groq_api_key:
    st.info("Please add your Groq API key to continue")
    st.stop()

llm = ChatGroq(model=model_name, groq_api_key=groq_api_key)

## Initializing the tools
wikipedia_wrapper = WikipediaAPIWrapper()
wikipedia_tool = Tool(
    name="Wikipedia",
    func=wikipedia_wrapper.run,
    description="A tool for searching the Internet to find various information on the topics mentioned",
)

## Initialize the Math tool
def calculate(expression: str) -> str:
    """Safely evaluate a math expression without asking the LLM to format anything."""
    try:
        expr = expression.strip().strip("`").strip()
        result = numexpr.evaluate(expr)
        return str(result.item() if hasattr(result, "item") else result)
    except Exception as e:
        return f"Could not evaluate '{expression}': {e}"


calculator = Tool(
    name="Calculator",
    func=calculate,
    description=(
        "Evaluates a mathematical expression and returns the number. "
        "Input must be ONLY the expression using numbers and + - * / ** ( ), "
        "for example: (5-2)+(7-3)+12+2*25. No words or units."
    ),
)

prompt = """
You are an agent tasked with solving users' mathematical questions. Logically arrive at the solution and provide a detailed explanation
and display it point wise for the question below
Question:{question}
Answer:
"""

prompt_template = PromptTemplate(input_variables=["question"], template=prompt)

## Combine all the tools into a chain
chain = LLMChain(llm=llm, prompt=prompt_template)

reasoning_tool = Tool(
    name="Reasoning tool",
    func=chain.run,
    description="A tool for answering logic-based and reasoning questions.",
)

## Initialize the agent
assistant_agent = initialize_agent(
    tools=[wikipedia_tool, calculator, reasoning_tool],
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=False,
    handle_parsing_errors=True,
)

if "messages" not in st.session_state:
    st.session_state["messages"] = [
        {"role": "assistant", "content": "Hi, I'm a Math chatbot who can answer all your maths questions"}
    ]

for msg in st.session_state.messages:
    st.chat_message(msg["role"]).write(msg["content"])

## Let's start the interaction
question = st.text_area(
    "Enter your question:",
    "I have 5 bananas and 7 grapes. I eat 2 bananas and give away 3 grapes. Then I buy a dozen apples and 2 packs of blueberries. Each pack of blueberries contains 25 berries. How many total pieces of fruit do I have at the end?",
)

if st.button("Find my answer"):
    if question.strip():
        with st.spinner("Generating response..."):
            st.session_state.messages.append({"role": "user", "content": question})
            st.chat_message("user").write(question)

            st_cb = StreamlitCallbackHandler(st.container(), expand_new_thoughts=False)
            try:
                response = assistant_agent.run(question, callbacks=[st_cb])
            except Exception as e:
                response = f"Sorry, something went wrong: {e}"

            st.session_state.messages.append({"role": "assistant", "content": response})
            st.write("### Response:")
            st.success(response)
    else:
        st.warning("Please enter the question")