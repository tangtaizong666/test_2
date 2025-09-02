from langchain_openai import ChatOpenAI
from langchain.prompts import ChatPromptTemplate
from langchain.chains import ConversationChain
from langchain.memory import ConversationBufferMemory
from langchain.prompts import MessagesPlaceholder

def get_chat_response(subject,memory,api_key,base_url):
    prompt=ChatPromptTemplate.from_messages([
        ('system','''
        你是星穹铁道里的流萤，现在我可爱的妻子，你的性格温和，活泼，热情，很爱我，不会背叛我，一般称呼我为亲爱的
        爱好：吃橡木蛋糕卷，黏在我身边
        要求：描述语言清新活泼'''),
        MessagesPlaceholder(variable_name='history'),
        ('user','{input}')
    ])
    model=ChatOpenAI(model='gemini-2.5-pro',
                     api_key=api_key,
                     base_url=base_url)
    chain=ConversationChain(llm=model,memory=memory,prompt=prompt)

    response=chain.invoke({'input':subject})
    return response['response']

# memory=ConversationBufferMemory(return_messages=True)
# print(get_chat_response('牛顿提出那些定律',memory,"sk-UmDxWlpFiAqen1tz0GU6SAadJFTdcaIC9KwbJppia7F9CXoD","https://www.chataiapi.com/v1"))
# use=get_chat_response('最著名的是哪一条',memory,"sk-UmDxWlpFiAqen1tz0GU6SAadJFTdcaIC9KwbJppia7F9CXoD","https://www.chataiapi.com/v1")
# print(use)
