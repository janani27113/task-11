from selenium import webdriver
from selenium.webdriver.common.by import By
import time
import pytest

# test data
home_url = "https://www.guvi.in/"
login_url = "https://www.guvi.in/sign-in/?sourceUri=http%3A%2F%2Fwww.guvi.in%2F"

valid_username = "janani27113@gmail.com"
valid_password = "jananipraveen19."




# this runs before every test - opens a fresh browser
# and after every test - closes it
@pytest.fixture()
def driver():
    drv = webdriver.Chrome()
    drv.maximize_window()
    yield drv
    drv.quit()


def click_login(drv):
    drv.get(home_url)
    time.sleep(2)
    drv.find_element(By.ID, "login-btn").click()
    time.sleep(2)



