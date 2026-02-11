import time
from datetime import datetime

import pytest
from selenium.webdriver.common.by import By

from pages.AccountPage import AccountPage
from pages.HomePage import HomePage
from pages.LoginPage import LoginPage
from tests.BaseTest import BaseTest
from utilities import ExcelUtils


class TestLogin(BaseTest):

    @pytest.mark.parametrize("email_address,password",ExcelUtils.get_data_from_excel("ExcelFiles/TutorialSample.xlsx","LoginTest"))
    def test_login_with_valid_credentials(self,email_address,password):
        home_page = HomePage(self.driver)
        login_page = home_page.navigate_to_login_page()
        account_page = login_page.login_to_application(email_address,password)
        time.sleep(2)
        assert account_page.display_your_status_of_edit_your_information_option()

    def test_login_with_invalid_email_and_valid_password(self):
        home_page = HomePage(self.driver)
        login_page = home_page.navigate_to_login_page()
        login_page.login_to_application(self.generate_email_with_time_stamp(),"12345")
        time.sleep(2)
        expected_error_message = "Warning: No match for E-Mail Address and/or Password."
        time.sleep(2)
        assert login_page.retrieve_warning_message().__contains__(expected_error_message)

    def test_login_with_valid_email_and_invalid_password(self):
        home_page = HomePage(self.driver)
        login_page = home_page.navigate_to_login_page()
        login_page.login_to_application("aditya9696@gmail.com","12345678")
        expected_error_message = "Warning: No match for E-Mail Address and/or Password."
        time.sleep(2)
        assert login_page.retrieve_warning_message().__contains__(expected_error_message)

    def test_login_with_without_entering_credentials(self):
        home_page = HomePage(self.driver)
        login_page = home_page.navigate_to_login_page()
        login_page.login_to_application("","")
        expected_error_message = "Warning: No match for E-Mail Address and/or Password."
        time.sleep(2)
        assert login_page.retrieve_warning_message().__contains__(expected_error_message)




