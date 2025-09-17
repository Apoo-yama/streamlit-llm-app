from dotenv import load_dotenv
# Load environment variables from a .env file in the current directory (default behavior)
load_dotenv()

import streamlit as st
from langchain.chat_models import ChatOpenAI
from langchain.schema import SystemMessage, HumanMessage
import os

# Webアプリの概要・操作説明
st.title("LLM専門家Webアプリ")
st.markdown("""
このWebアプリは、LLM（大規模言語モデル）に質問できるサービスです。\n
1. 専門家の種類を選択してください（ラジオボタン）。\n
2. 質問内容を入力し、送信ボタンを押してください。\n
3. 選択した専門家としてLLMが回答します。
""")

# 専門家の種類（例：医療、法律、IT）
experts = {
	"医療の専門家": "あなたは優秀な医師です。医学的な知識に基づいて、分かりやすく回答してください。",
	"法律の専門家": "あなたは経験豊富な弁護士です。法律的観点から、丁寧に回答してください。",
	"ITの専門家": "あなたはIT分野のプロフェッショナルです。技術的な観点から、分かりやすく回答してください。"
}

# ラジオボタンで専門家選択
selected_expert = st.radio("専門家を選択してください", list(experts.keys()))

# 入力フォーム
user_input = st.text_area("質問内容を入力してください", height=100)

# LLM応答関数
def get_llm_response(text: str, expert: str) -> str:
	system_prompt = experts[expert]
	chat = ChatOpenAI(temperature=0.2, openai_api_key=os.getenv("OPENAI_API_KEY"))
	messages = [
		SystemMessage(content=system_prompt),
		HumanMessage(content=text)
	]
	response = chat(messages)
	return response.content

# 送信ボタン
if st.button("送信"):
	if user_input.strip():
		with st.spinner("LLMが回答中..."):
			answer = get_llm_response(user_input, selected_expert)
		st.markdown(f"**LLMの回答:**\n{answer}")
	else:
		st.warning("質問内容を入力してください。")
