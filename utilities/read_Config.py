import configparser

config=configparser.RawConfigParser()
config.read(".\\Configurations\\config.ini")

class Read_Config_Class:

    @staticmethod
    def get_data_for_email():
        return config.get("login_data","email")

    @staticmethod
    def get_data_for_password():
        return config.get("login_data", "password")

    @staticmethod
    def get_data_for_mainUrl():
        return config.get("application_urls", "main_url")

    @staticmethod
    def get_data_for_loginUrl():
        return config.get("application_urls","login_url")

    @staticmethod
    def get_data_for_registerUrl():
        return config.get("application_urls", "register_url")
