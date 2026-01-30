import allure
import pytest

from PageObjects.loginPage import Login_Page_Class
from testCases.conftest import browser_setup
from utilities.logger_file import log_generator_class
from utilities.read_Config import Read_Config_Class
from utilities.xlsUtils import Excel_File_Oper_Methods


class Test_CredKart_using_DDT:
    driver = None
    log = log_generator_class.log_generator_method()


    @pytest.mark.usefixtures("browser_setup")
    @pytest.mark.dependency(name="test_verify_Credkart_url_001")
    @allure.title("CredKart User Login Verification using DDT")
    @allure.suite("CredKart Automation Test Project")
    @allure.description("This test case verifies CredKart user login with ddt")
    @allure.epic("Epic: UserLogin with DDT")
    @allure.issue("User Login Verification with DDT")
    @allure.severity(allure.severity_level.CRITICAL)
    @allure.story("CredKart user login verification with DDT")
    def test_CredKart_using_ddt_004(self):
        """This test is to verify login using DDT"""
        login_url = Read_Config_Class.get_data_for_loginUrl()
        file_path=".\\test_data\\Login_creds_for_test.xlsx"
        sheet_name="Sheet1"
        max_rows = Excel_File_Oper_Methods.get_max_rows(file_path,sheet_name)
        self.log.info(f"Rows reading from excel file and MAx rows are = {max_rows}.............")
        for i in range(2, max_rows+1):
            self.log.info("Launching login page url.............")
            self.driver.get(login_url)
            self.log.info("Login page url launch successful.............")
            self.log.info("Reading login creds from excel.............")
            email_id = Excel_File_Oper_Methods.get_data_from_excel(file_path,sheet_name,i,2)
            pass_word = Excel_File_Oper_Methods.get_data_from_excel(file_path,sheet_name,i,3)
            self.log.info("Reading login creds from excel successful.............")
            loginpage = Login_Page_Class(self.driver)
            self.log.info("Sending login creds to login page.............")
            loginpage.enter_email(email_id)
            loginpage.enter_password(pass_word)
            self.log.info("Sending login creds to login page successful.............")
            loginpage.click_login_register_button()
            self.log.info("Login button clicked.............")
            self.log.info("Checking visibility of menu button.............")
            if loginpage.verify_menu_button_visibility() is "pass":
                self.log.info("Visibility of menu button is successful and taking screenshot.............")
                self.driver.save_screenshot(f".\\Screenshots\\login_with_{email_id}_passed.png")
                allure.attach.file(f".\\Screenshots\\login_with_{email_id}_passed.png",attachment_type=allure.attachment_type.PNG)
                loginpage.click_menu_button()
                self.log.info("Menu button clicked.............")
                loginpage.click_logout_button()
                self.log.info("Menu button clicked.............")
                actual_status = "login_pass"
                if actual_status == Excel_File_Oper_Methods.get_data_from_excel(file_path,sheet_name,i,4):
                    testcase_status= "Pass"
                else:
                    testcase_status= "Fail"
            else:
                self.log.info("Visibility of menu button is Unsuccessful and taking screenshot............")
                self.driver.save_screenshot(f".\\Screenshots\\login_with_{email_id}_failed.png")
                allure.attach.file(f".\\Screenshots\\login_with_{email_id}_failed.png",attachment_type=allure.attachment_type.PNG)
                actual_status = "login_fail"
                if actual_status == Excel_File_Oper_Methods.get_data_from_excel(file_path,sheet_name,i,4):
                    testcase_status= "Pass"
                else:
                    testcase_status= "Fail"
                assert testcase_status=="Pass", "Login Failed"

            Excel_File_Oper_Methods.write_data_to_excel(file_path,sheet_name,i,5,actual_status)
            Excel_File_Oper_Methods.write_data_to_excel(file_path,sheet_name,i,6,testcase_status)
