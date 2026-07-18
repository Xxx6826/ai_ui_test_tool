import pytest
import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from ai_client import get_ai_actions
from config import TARGET_URL

PAGE_DESCRIPTION = "一个登录页面，包含用户名输入框、密码输入框和登录按钮"

actions = get_ai_actions(PAGE_DESCRIPTION)

if not actions:
    pytest.skip("AI未能生成操作步骤，跳过测试", allow_module_level=True)


print("\n📋 AI 生成的操作步骤：")
for i, action in enumerate(actions, 1):
    print(f"  步骤{i}: {action}")
print("=" * 50)


@pytest.fixture
def driver():
    service = Service(ChromeDriverManager().install())
    driver = webdriver.Chrome(service=service)
    driver.get(TARGET_URL)
    driver.maximize_window()
    yield driver



@pytest.mark.parametrize("action", actions)
def test_ui_action(action, driver):
    action_type = action.get('action')
    target = action.get('target')
    value = action.get('value', '')

    print(f"🔍 执行操作: {action_type} - {target} {value}")

    element_map = {
        "用户名输入框": (By.ID, "username"),
        "密码输入框": (By.ID, "password"),
        "登录按钮": (By.ID, "loginBtn"),
    }

    if action_type == "input":
        if target in element_map:
            by, selector = element_map[target]
            element = driver.find_element(by, selector)
            element.clear()
            element.send_keys(value)
            time.sleep(1.5)
        else:
            print(f"⚠️ 未找到元素: {target}")

    elif action_type == "click":
        if target in element_map:
            by, selector = element_map[target]
            element = driver.find_element(by, selector)
            element.click()
            time.sleep(2)
        else:
            print(f"⚠️ 未找到元素: {target}")

    elif action_type == "check":

        if "标题" in target or "页面" in target:
            assert "登录" in driver.title or "AI测试页面" in driver.title
        else:
            assert value in driver.page_source
