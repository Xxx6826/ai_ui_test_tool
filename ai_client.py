import requests
import json
from config import DEEPSEEK_API_KEY, DEEPSEEK_URL


def get_ai_actions(page_description):
    headers = {
        "Authorization": f"Bearer {DEEPSEEK_API_KEY}",
        "Content-Type": "application/json"
    }

    prompt = f"""
你是一个Web自动化测试专家。请为以下页面设计测试操作步骤：

页面描述：{page_description}

要求：
1. 设计3-5步操作（如点击按钮、输入文字、检查页面元素）
2. 每一步必须包含：操作类型（click/input/check）、目标元素描述、可选的值
3. 以JSON数组格式返回，格式如下：
[
    {{"action": "click", "target": "登录按钮"}},
    {{"action": "input", "target": "用户名输入框", "value": "testuser"}},
    {{"action": "check", "target": "页面标题", "expected": "欢迎页面"}}
]
只返回JSON数组，不要其他内容。
"""

    data = {
        "model": "deepseek-chat",
        "messages": [
            {"role": "system", "content": "你是一个Web自动化测试专家，只返回JSON格式数据。"},
            {"role": "user", "content": prompt}
        ],
        "stream": False
    }

    try:
        response = requests.post(DEEPSEEK_URL, headers=headers, json=data, timeout=30)
        if response.status_code == 200:
            result = response.json()
            ai_content = result['choices'][0]['message']['content']
            actions = json.loads(ai_content)
            print(f"✅ AI成功生成 {len(actions)} 个操作步骤")
            return actions
        else:
            print(f"❌ AI请求失败，状态码: {response.status_code}")
            return []
    except Exception as e:
        print(f"❌ 调用AI时出错: {e}")
        return []