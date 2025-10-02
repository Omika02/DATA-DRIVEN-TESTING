# DATA-DRIVEN-TESTING

COMPANY: CODTECH IT SOLUTIONS

NAME: OMIKA JENA

INTERN ID: CT04DY2062

DOMAIN: AUTOMATION TESTING

DURATION: 4 WEEKS

MENTOR: NEELA SANTHOSH

 **Description of the Task: Data-Driven Testing using Selenium and CSV in Python**

The task aimed to implement a **data-driven testing framework** using **Selenium WebDriver** in Python, where multiple sets of test inputs are read from a **CSV (Comma-Separated Values) file**. Instead of hardcoding inputs into the test script, this approach allows the script to fetch test data dynamically, execute the tests with different input combinations, and log the results systematically. This improves flexibility, scalability, and maintainability of automated test cases.

In this task, we created a **CSV file** (`test_data.csv`) that stored multiple sets of username and password combinations. Each row in the CSV file represented a test scenario, such as valid credentials, invalid credentials, or edge cases. The Selenium script was designed to open a web browser, navigate to a login page, input the data read from the CSV file, attempt login, and then validate whether the login attempt was successful or not. The outcome of each test case (PASS, FAIL, or ERROR) was logged into a separate file (`test_results.log`) for easy analysis and record-keeping.

This task is a practical demonstration of **data-driven testing (DDT)**, which is a widely used methodology in software testing. By separating the test logic (the Python script) from the test data (the CSV file), testers can reuse the same code to validate multiple scenarios without making any modifications to the script.



**Tools Used**

1. **Python Programming Language** – The primary language used for writing the test automation script. Python was chosen for its readability, simplicity, and strong support for testing frameworks.

2. **Selenium WebDriver** – A powerful open-source tool used for automating web applications. It allows interaction with browser elements such as buttons, text fields, and links, mimicking real user actions like typing, clicking, and navigating.

3. **CSV (Comma-Separated Values) File** – A simple file format used to store test inputs in a structured way. It enabled multiple input sets to be read dynamically during execution.

4. **Log File (`test_results.log`)** – Used to capture test outcomes for each input set. This log file helps track which test data passed or failed, providing traceability for debugging and validation.



**Editor and Platform Used**

The script was developed using **Visual Studio Code (VS Code)**, which is a lightweight yet powerful code editor widely used in software development. VS Code supports Python development with extensions such as the Python interpreter, auto-completion, debugging tools, and Git integration. It provides a clean interface for writing, testing, and debugging Selenium scripts efficiently.

The testing was carried out on a local system with **Google Chrome** as the web browser, controlled by **ChromeDriver**. The setup can easily be adapted to other browsers like Firefox, Edge, or Safari by using the respective WebDriver executables.


 **Applicability of This Code**

This data-driven Selenium script can be applied in a variety of real-world testing scenarios, particularly in applications requiring **form validation and login functionality**. Common use cases include:

* **Login Page Testing**: Verifying valid and invalid login attempts with multiple credentials.
* **Form Submission**: Testing different input combinations in forms such as registration, feedback, or checkout pages.
* **Regression Testing**: Running multiple data sets after code changes to ensure that existing functionality is not broken.
* **Cross-Browser and Cross-Platform Testing**: Running the same data-driven tests on multiple browsers or devices.

By applying this approach, testing teams can ensure higher **coverage, efficiency, and reliability** in web application testing. It minimizes repetitive coding, supports quick updates in test scenarios (by editing the CSV file), and provides clear logging of results for stakeholders.

In conclusion, this project highlights how integrating **Selenium WebDriver, Python, CSV files, and VS Code** creates a robust data-driven testing framework that can be scaled and adapted to a wide range of software testing needs.

*OUTPUT*

<img width="947" height="494" alt="Image" src="https://github.com/user-attachments/assets/022670b5-e46b-4c2f-9476-856b5c435699" />

