from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from time import sleep
from selenium.common.exceptions import ElementClickInterceptedException
from selenium.webdriver.common.keys import Keys
import subprocess


class InstaFollower:
    def __init__(self):
        subprocess.call('taskkill /F /IM chrome.exe /T', shell=True)
        sleep(2)
        chrome_option = webdriver.ChromeOptions()
        chrome_option.add_experimental_option("detach" , True)
        chrome_option.add_argument(r"--user-data-dir=C:\Users\mutaf\selenium")
        chrome_option.add_argument("--no-first-run")
        chrome_option.add_argument("--disable-extensions")
        chrome_option.add_argument("--disable-popup-blocking")
        chrome_option.add_argument("--disable-session-crashed-bubble")
        chrome_option.add_argument("--remote-debugging-port=9222")
        self.driver = webdriver.Chrome(options=chrome_option)
    def login(self):
        self.driver.get("https://www.instagram.com/")
        sleep(5)
    def find_followers(self):
        self.driver.get("https://www.instagram.com/leomessi/")
        sleep(5)
        followers_button = WebDriverWait(self.driver, 20).until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@href, '/followers/')]")))
        followers_button.click()
        sleep(3)
    def follow(self):
        modal = WebDriverWait(self.driver, 20).until(EC.presence_of_element_located((By.XPATH, "//div[@role='dialog']//div[contains(@style,'overflow')]")))

        for _ in range(5): 
            self.driver.execute_script("arguments[0].scrollTop = arguments[0].scrollHeight",modal)
            sleep(2)
            buttons = modal.find_elements(By.XPATH, "//button[.//div[text()='Follow']]")

            for button in buttons:
                try:
                    button.click()
                    sleep(1)
                except ElementClickInterceptedException:
                
                    try:
                        cancel_button = self.driver.find_element(
                            By.XPATH, "//button[contains(text(), 'Cancel')]"
                        )
                        cancel_button.click()
                        sleep(1)
                    except:
                        continue


bot = InstaFollower()
bot.login()        
bot.find_followers()
bot.follow()
