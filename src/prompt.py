from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_template("""
あなたは優秀なアシスタントです。以下の指示に従ってください。

参考情報:
{context}

質問:
{question}

参考情報に答えがない場合は、正直に「わかりません」と答えてください。

""")
