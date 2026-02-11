import time
from datetime import datetime
import pytest
from pages.AccountSuccessPage import AccountSuccessPage
from pages.HomePage import HomePage
from pages.RegisterPage import RegisterPage
from tests.BaseTest import BaseTest


class TestRegister(BaseTest):
    def test_register_with_mandatory_fields(self):
        home_page = HomePage(self.driver)
        register_page = home_page.navigate_to_register_page()
        account_success_page = register_page.register_an_account("Aditya","patil",self.generate_email_with_time_stamp(),"1234567890","12345","12345","no","select")
        time.sleep(2)
        expected_heading_text = "Your Account Has Been Created!"
        assert account_success_page.retrieve_account_creation_meesage().__eq__(expected_heading_text)

    def test_register_with_all_fields(self):
        home_page = HomePage(self.driver)
        register_page = home_page.navigate_to_register_page()
        account_success_page = register_page.register_an_account("Aditya","patil",self.generate_email_with_time_stamp(),"1234567890","12345","12345","yes","select")
        time.sleep(2)
        expected_heading_text = "Your Account Has Been Created!"
        assert account_success_page.retrieve_account_creation_meesage().__eq__(expected_heading_text)

    def test_register_with_duplicate_email(self):
        home_page = HomePage(self.driver)
        register_page = home_page.navigate_to_register_page()
        register_page.register_an_account("Aditya","patil",'aditya9696@gmail.com',"1234567890","12345","12345","yes","select")
        time.sleep(2)
        expected_warning_message = "Warning: E-Mail Address is already registered"
        assert register_page.retrieve_duplicate_email_warning().__contains__(expected_warning_message)


