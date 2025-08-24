from openai import OpenAI

# 初始化客户端
client = OpenAI(
    api_key="sk-",  # 替换为你的 Moonshot API Key
    base_url="https://api.moonshot.cn/v1",
)

# 示例访谈文本
interview_texts = [
    "我发现我的孩子在社交场合很紧张，不太和同龄人交流。",
    "孩子在学校经常因为小事发脾气，但在家里会比较安静。",
    "我希望能够学到更多方法帮助孩子提升语言能力。"
]

# 构建 messages，指示模型做主题分析
messages = [
    {
        "role": "system",
        "content": (
            "你是 Kimi，一个心理学领域的 AI 助手。"
            "你擅长对访谈文本进行主题分析和总结。"
            "输出尽量清晰地列出主题，并对每条文本对应主题进行标注。"
        )
    },
    {
        "role": "user",
        "content": (
            f"请对以下自闭症儿童家长访谈文本进行主题分析，列出主要主题，并说明每条文本对应的主题：\n\n"
            + "\n".join(interview_texts)
        )
    }
]

# 调用 API
completion = client.chat.completions.create(
    model="moonshot-v1-8k",
    messages=messages,
    temperature=0.3
)

# 获取回答
answer = completion.choices[0].message
print(answer.content)