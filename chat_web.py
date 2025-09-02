import streamlit as st
from chat_h import get_chat_response
from langchain.memory import ConversationBufferMemory






#标题
st.header('流萤酱❤️')
#侧边栏
with st.sidebar:
    api_key=st.text_input('请输入你的api密钥')
    base_url=st.text_input('（如果是买的api）请输入你的base_url')

#初始化memory和messages
if 'memory' not in st.session_state:
    st.session_state['memory']=ConversationBufferMemory(return_messages=True)

    st.session_state['messages']=[{'role':'ai','content':'怎么了，亲爱的,有什么是我可以帮忙的吗'}]

#st.chat_message(role).write(content)，streamlit的聊天样式组件，根据role显示不同的聊天气泡
#这里遍历所有的消息并渲染到页面上，让用户可以看到之前的消息
for message in st.session_state['messages']:
    if message['role']=='ai':
        avatar='D:/openai实战/a8c3eb4506207c02af95de9edd963906.jpg'
    else:
        avatar='😎'
    # st.chat_message(message['role']).write(message['content'])
    # with st.chat_message(message['role'],avatar=avatar):
    with st.chat_message(message['role'], avatar=avatar):
        st.write(message['content'])
    #     st.write(message['content'])
subject=st.chat_input()
if subject:
    if subject and not api_key:
        st.info('请输入你的api_key')
        st.stop()
    #保存用户消息到历史消息储存，并打印
    st.session_state['messages'].append({'role':'human','content':subject})
    st.chat_message('human',avatar='😎').write(subject)

    with st.spinner('小流萤正在努力思考，清稍等...'):
        response=get_chat_response(subject,st.session_state['memory'],api_key,base_url)
        msg={'role':'ai','content':response}
        #保存ai回复的消息到历史消息并打印
        st.session_state['messages'].append(msg)
        st.chat_message('ai',avatar='D:/openai实战/a8c3eb4506207c02af95de9edd963906.jpg').write(response)