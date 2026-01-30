import pytest
from selenium import webdriver
from importlib import metadata

def pytest_addoption(parser):
    parser.addoption("--browser")

@pytest.fixture(scope="class")
def browser_setup(request):
    browser = request.config.getoption("--browser")

    if browser == "chrome":
        #driver= webdriver.Chrome()
        chrome_opt=webdriver.ChromeOptions()

        chrome_opt.add_experimental_option("prefs",
                                               {
                                                "credentials_enable_service":False,
                                                "profile.password_manager_enabled":False,
                                                "profile.password_manager_leak_detection": False
                                               })
        driver=webdriver.Chrome(options=chrome_opt)

    elif browser == "firefox":
        driver=webdriver.Firefox()

    elif browser == "ie":
        driver=webdriver.Ie()
    elif browser == "edge":
        driver=webdriver.Edge()
    elif browser == "headless":
        chrome_opt=webdriver.ChromeOptions()
        chrome_opt.add_argument("--headless")
        chrome_opt.add_experimental_option("prefs", {
            "credentials_enable_service": False,
            "profile.password_manager_enabled": False,
            "profile.password_manager_leak_detection": False
        })
        driver=webdriver.Chrome(options=chrome_opt)
    else :
        chrome_opt=webdriver.ChromeOptions()
        chrome_opt.add_experimental_option("prefs",{
            "credentials_enable_service":False,
            "profile.password_manager_enabled":False,
            "profile.password_manager_leak_detection": False
        })
        driver=webdriver.Chrome(options=chrome_opt)
    driver.maximize_window()
    driver.implicitly_wait(6)
    request.cls.driver=driver
    yield driver
    driver.quit()



#Editing HTML report metadata
def pytest_metadata(metadata):
    metadata["Project Name"]="CredKart Automation Testing"
    metadata["Environment"]="QA Environment"
    metadata["Tester Name"]="Dhanashri Patil"
    del metadata["Platform"]

def pytest_html_report_title(report):   #Edit the HTML Report Title
    report.title = "Pytest HTML Report for 'CredKart Automation Testing'"

def pytest_html_results_summary(prefix, summary, postfix):
    prefix.append("<b>*** Custom Test Execution Summary ***</b>")
    summary.append("<b>Executed by: QA Automation Team</b>")
    postfix.append("<b>***** Report generated automatically ****</b>")

def pytest_html_results_table_header(cells):   #add new column in table Header
    cells.insert(2, "<td><b>Description</b></td>")

#add table rows with description under 'description' column
def pytest_html_results_table_row(report, cells):
    description = getattr(report, "description", "")
    cells.insert(2, f"<td>{description}</td>")

@pytest.hookimpl(hookwrapper=True)   #Let pytest do its normal work first, then let me modify the result.
def pytest_runtest_makereport(item, call):  # Called to create a TestReport for each of runtest phases of a test item.
    outcome = yield
    if item.function.__doc__:
        outcome._result.description = item.function.__doc__   #extract the docstring of a function

'''
Docstrings (Documentation Strings) are used to document Python code. 
They provide a description of what a module, class, function or method does.

Declared using triple quotes (' ' ' or " " ").
Written just below the definition of a function, class, or module.
Unlike comments (#), docstrings can be accessed at runtime using __doc__ or help().
'''






