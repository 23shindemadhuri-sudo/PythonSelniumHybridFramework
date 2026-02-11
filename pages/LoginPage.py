from selenium.webdriver.common.by import By

from pages.AccountPage import AccountPage


class LoginPage:

    def __init__(self,driver):
        self.driver = driver

    email_address_field_id = "input-email"
    passworn_field_id = "input-password"
    login_button_xpath = "//input[@type='submit']"
    warning_message_xpath = "//div[@id='account-login']/div[1]"

    def enter_email_address(self,email):
        self.driver.find_element(By.ID, self.email_address_field_id).clear()
        self.driver.find_element(By.ID, self.email_address_field_id).click()
        self.driver.find_element(By.ID,self.email_address_field_id).send_keys(email)

    def enter_password(self,password_text):
        self.driver.find_element(By.ID,self.passworn_field_id).click()
        self.driver.find_element(By.ID, self.passworn_field_id).clear()
        self.driver.find_element(By.ID, self.passworn_field_id).send_keys(password_text)

    def click_on_login_button(self):
        self.driver.find_element(By.XPATH,self.login_button_xpath).click()
        return AccountPage(self.driver)

    def login_to_application(self,email,password_text):
        self.enter_email_address(email)
        self.enter_password(password_text)
        return self.click_on_login_button()

    def retrieve_warning_message(self):
        return self.driver.find_element(By.XPATH,self.warning_message_xpath).text