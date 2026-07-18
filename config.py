import os
DEEPSEEK_API_KEY=os.environ.get('DEEPSEEK_API_KEY')
DEEPSEEK_URL="https://api.deepseek.com/v1/chat/completions"
TARGET_URL = "file:///" + os.path.abspath("test_page.html")