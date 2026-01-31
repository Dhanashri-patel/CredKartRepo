import allure
import pytest
from faker import Faker

from PageObjects.loginPage import Login_Page_Class
from PageObjects.registrationPage import User_Registeration_Class
from utilities.logger_file import log_generator_class
from utilities.read_Config import Read_Config_Class


@pytest.mark.usefixtures("browser_setup")
class Test_User_Profile:
    driver= None
    mainurl=Read_Config_Class.get_data_for_mainUrl()
    loginurl=Read_Config_Class.get_data_for_loginUrl()
    registerurl=Read_Config_Class.get_data_for_registerUrl()
    email_id = Read_Config_Class.get_data_for_email()
    pass_word = Read_Config_Class.get_data_for_password()

    log = log_generator_class.log_generator_method()

    @allure.title("CredKart URL Verification")
    @allure.suite("CredKart Automation Test Project")
    @allure.description("This test case verifies CredKart url")
    @allure.epic("Epic: USerProfile")
    @allure.issue("Title Verification")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("CredKart Url launch verification")
    def test_verify_Credkart_url_001(self):
        """This test is to verify the Credkart URL"""
        self.driver.get(self.mainurl)
        self.log.info(f"Main Application URL-> {self.mainurl} is launched")
        if self.driver.title == "CredKart":
            self.log.info(f"Successfully launched main application URL-> {self.mainurl}")
            print(f"Driver.title-->{self.driver.title}")
            self.log.info(f"Taking Screenshot after successfully landing on page-> {self.driver.title} ")
            self.driver.save_screenshot(".\\Screenshots\\test_verify_CredKart_url_001_pass.png")
            allure.attach.file(".\\Screenshots\\test_verify_CredKart_url_001_pass.png",attachment_type=allure.attachment_type.PNG)
        else:
            self.driver.save_screenshot(".\\Screenshots\\test_verify_CredKart_url_001_fail.png")
            self.log.info(f"Screenshot taken on failure of launching main application URL-> {self.mainurl}")
            allure.attach.file(".\\Screenshots\\test_verify_CredKart_url_001_fail.png",attachment_type=allure.attachment_type.PNG)
            assert False

    @pytest.mark.dependency(name="test_verify_Credkart_url_001")
    @allure.title("CredKart User Login Verification")
    @allure.suite("CredKart Automation Test Project")
    @allure.description("This test case verifies CredKart user login")
    @allure.epic("Epic: UserLogin")
    @allure.issue("User Login Verification")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("CredKart user login verification")
    def test_CredKart_login_002(self):
        """This test is to verify the Credkart login"""
        self.log.info(f"Login page URL-> {self.loginurl} is launched")
        self.driver.get(self.loginurl)
        self.log.info(f"Sending login credentials.......")
        self.loginpage = Login_Page_Class(self.driver)
        self.loginpage.enter_email(self.email_id)
        self.loginpage.enter_password(self.pass_word)
        self.log.info(f"Clicking on login button.......")
        self.loginpage.click_login_register_button()

        if self.loginpage.verify_menu_button_visibility() == "pass":
            self.log.info(f"Login Successful and taking screenshot.......")
            self.driver.save_screenshot(f".\\Screenshots\\User_Login_Successful_{self.email_id}.png")
            allure.attach.file(f".\\Screenshots\\User_Login_Successful_{self.email_id}.png",attachment_type=allure.attachment_type.PNG)
            self.loginpage.click_menu_button()
            self.log.info(f"Clicked on menu button after successful login .......")
            self.loginpage.click_logout_button()
            self.log.info(f"Logged out successfully.......")

        else:
            self.log.info(f"Login Failed and taking screenshot.......")
            self.driver.save_screenshot(f".\\Screenshots\\User_Login_Failed_{self.email_id}.png")
            allure.attach.file(f".\\Screenshots\\User_Login_Failed_{self.email_id}.png",attachment_type=allure.attachment_type.PNG)
            assert False, "User Login Failed"

    @pytest.mark.dependency(name="test_verify_Credkart_url_001")
    @allure.title("CredKart User Registration Verification")
    @allure.suite("CredKart Automation Test Project")
    @allure.description("This test case verifies CredKart user registration")
    @allure.epic("Epic: UserRegistration")
    @allure.issue("User Registration Verification")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("CredKart user registration verification")
    def test_CredKart_register_003(self):
        """This test is to verify the Credkart user registration"""
        self.driver.get(self.registerurl)
        self.log.info(f"Registration page URL-> {self.registerurl} is launched")
        fake_name=Faker().user_name()
        fake_email_id = Faker().email()
        pass_word = "Credence_user_101@123"
        self.registerpage = User_Registeration_Class(self.driver)

        self.log.info(f"Sending registration details to registration form.......")
        self.registerpage.Enter_user_name(fake_name)
        self.registerpage.enter_email(fake_email_id)
        self.registerpage.enter_password(pass_word)
        self.registerpage.Enter_confirm_password(pass_word)
        self.log.info(f"Clicking on Register button.......")
        self.registerpage.click_login_register_button()

        if self.registerpage.verify_menu_button_visibility() == "pass":
            self.log.info(f"Registration Successful and taking screenshot.......")
            self.driver.save_screenshot(f".\\Screenshots\\USer_Registration_Successful_{fake_email_id}.png")
            allure.attach.file(f".\\Screenshots\\USer_Registration_Successful_{fake_email_id}.png",attachment_type=allure.attachment_type.PNG)
            self.registerpage.click_menu_button()
            self.log.info(f"Clicked on menu button after successful registration .......")
            self.registerpage.click_logout_button()
            self.log.info(f"Logged out successfully.......")
        else:
            self.log.info(f"Registration Failed and taking screenshot.......")
            self.driver.save_screenshot(f".\\Screenshots\\USer_Registration_Failed_{fake_email_id}.png")
            allure.attach.file(f".\\Screenshots\\USer_Registration_Failed_{fake_email_id}.png",attachment_type=allure.attachment_type.PNG)
            assert False, "User Registration Failed"






