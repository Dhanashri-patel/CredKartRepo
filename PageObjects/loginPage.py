from logging import exception

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait


class Login_Page_Class:
    text_email_id = "email"
    text_password_id = "password"
    click_login_register_button_xpath = "//button[@type='submit']"
    click_menu_button_xpath = "//a[@role='button']"
    click_logout_button_xpath = "//a[normalize-space()='Logout']"



    def __init__(self, driver):
            self.driver = driver

    def enter_email(self,email):
        self.driver.find_element(By.ID, self.text_email_id).send_keys(email)

    def enter_password(self,password):
        self.driver.find_element(By.ID, self.text_password_id).send_keys(password)

    def click_login_register_button(self):
        self.driver.find_element(By.XPATH, self.click_login_register_button_xpath).click()


    def click_menu_button(self):
        self.driver.find_element(By.XPATH, self.click_menu_button_xpath).click()


    def click_logout_button(self):
        self.driver.find_element(By.XPATH, self.click_logout_button_xpath).click()

    def verify_menu_button_visibility(self):

        try:
            wait = WebDriverWait(self.driver, 6)
            wait.until(expected_conditions.visibility_of_element_located((By.XPATH,self.click_menu_button_xpath)))
            self.driver.find_element(By.XPATH,self.click_menu_button_xpath)
            return "pass"
        except Exception as e:
           # print(f"In except block of visibility of element located--> {e}")
            return "fail"
