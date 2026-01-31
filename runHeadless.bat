call "D:\software Testing\Cred Automation testing 2025\05_Pytest_Framework\.venv\Scripts\activate.bat"
python -m pytest -s --browser "headless" --html=".\Html_Reports\my_html_report_28th_jan_2026.html" -k "verify_Credkart_url_001" --alluredir=AllureReports
pause