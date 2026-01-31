from selenium.webdriver.common.by import By

from PageObjects.loginPage import Login_Page_Class


class User_Registeration_Class(Login_Page_Class):

    user_name = "//input[@id='name']"
    confirm_password_id = "//input[@id='password-confirm']"

    def Enter_user_name(self, name):
        self.driver.implicitly_wait(3)
        self.driver.find_element(By.XPATH, self.user_name).send_keys(name)

    def Enter_confirm_password(self, password):
        self.driver.find_element(By.XPATH, self.confirm_password_id).send_keys(password)

