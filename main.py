from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.maximize_window()

try:
    driver.get(url='https://smartcode.am/hy/')
    time.sleep(3)
    try:
        for i in range(2, 7):
            time.sleep(1)
            for j in range(1, 5):
                time.sleep(1)
                item = driver.find_element(By.CSS_SELECTOR, f'body > main > section.courses.bg-silver > div > div.section-box > div > div.courses-box.active > div:nth-child({j})').text
                with open('courses.txt', 'a', encoding='utf-8') as file:
                    file.write(item + '\n\n')
            time.sleep(1)
            driver.find_element(By.CSS_SELECTOR, f'body > main > section.courses.bg-silver > div > div.section-box > div > ul > li:nth-child({i})').click()
    except:
        exit()
except Exception as ex:
    print(ex.__class__.__name__)
finally:
    driver.close()
    driver.quit()