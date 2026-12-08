from pytest import fixture
from selenium.webdriver.chrome.webdriver import WebDriver as Chrome


@fixture()
def Setup_Teardown():
    driver = Chrome()
    driver.get("https://demowebshop.tricentis.com/")
    driver.maximize_window()
    yield driver
    driver.close()

# @fixture()
# def Sample_fixture():
#     print("Something")
#