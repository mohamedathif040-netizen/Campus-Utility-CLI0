\# Campus Utility \& Grade Calculator CLI



A modular Python command-line application designed to help VTU engineering students with academic calculations.



\## Features



1\. SGPA Calculator

2\. CGPA Calculator

3\. Attendance Shortage Predictor

4\. Internal Marks Validator

5\. About Project



\## Technologies Used



\- Python

\- Git and GitHub

\- Pytest

\- GitHub Actions

\- pip-audit



\## Project Structure



```text

Campus-Utility-CLI0/

├── main.py

├── modules/

│   ├── sgpa.py

│   ├── cgpa.py

│   ├── attendance.py

│   └── internal\_marks.py

├── tests/

├── .github/

│   └── workflows/

├── requirements.txt

├── README.md

└── pyproject.toml

```



\## Installation



```bash

git clone https://github.com/mohamedathif040-netizen/Campus-Utility-CLI0.git

cd Campus-Utility-CLI0

python -m venv .venv

```



Activate on Git Bash:



```bash

source .venv/Scripts/activate

```



Install dependencies:



```bash

pip install -r requirements.txt

```



\## Run the Application



```bash

python main.py

```



\## Run Automated Tests



```bash

python -m pytest -v

```



\## Team Contributions



\- Mohamed Athif – Main application and integration.

\- Kishan – SGPA and CGPA boundary testing.

\- Lakshith – Attendance and internal marks testing.

\- Member 4 – CI/CD and security automation.



\## Automation



GitHub Actions automatically runs the Python tests and dependency security checks.



\## Repository



https://github.com/mohamedathif040-netizen/Campus-Utility-CLI0

