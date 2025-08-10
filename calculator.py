# class Calculator:
#     def add(self, a, b):
#         return a + b
#
#     def substract(self, a, b):
#         return a - b
#
#     def multy(self, a, b):
#         return a * b
#
#     def divide(self, a, b):
#         if b == 0:
#             raise ValueError("Нельзя делить на 0 !")
#         return a / b
#
#     def is_even(self, n):
#         return n % 2 == 0


#работа с coverage
#pip install coverage
#coverage run
#coverage run test_calculator
#coverage run -m pytest test_calculator
#coverage report    --- репорт с покрытием
#coverage report -m --- репорт с количеством пропущенных строк
#coverage html      --- репорт в HTML




# Части элементов HTML
# id
# tag h1, p
#  значение атрибута href="\about"
#  # name
# class
# селекторы


import time
from selenium import webdriver
from selenium.webdriver.common.by import By

browser = webdriver.Chrome()
browser.get('http://suninjuly.github.io/simple_form_find_task.html')

button = browser.find_element(By.ID, "submit_button").text
title_h1 = browser.find_element(By.TAG_NAME,"h1").text
stroka_p = browser.find_element(By.XPATH, "/html/body/div/p[1]").text
stroka_p1 = browser.find_element(By.XPATH, '/html/body/div/p[2]').text
class_v = browser.find_element(By.CLASS_NAME, "form-group").text
class_v1 = browser.find_element(By.XPATH, "/html/body/div/form/div[2]").text

print(button)           #Submit
print(title_h1)         #Hello!
print(stroka_p)         #Please, fill out the form with the find methods and required locators.
print(stroka_p1)        #Finally, your script should click Submit button and you'll see the verification code for Stepik quiz.
print(class_v)          #First name:*
print(class_v1)         #Last name:*


time.sleep(10)
