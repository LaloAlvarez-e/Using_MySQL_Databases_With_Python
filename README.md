# Using MySQL Databases With Python

This project demonstrates how to use MySQL databases with Python, including setup scripts and common database operations.

## Setup

### Prerequisites
- Python 3.8 or higher
- MySQL Server (optional, for local development)

### Installation

#### Option 1: Using the Setup Script (Recommended)
Run the PowerShell setup script with bypass execution policy:

```powershell
powershell -ExecutionPolicy Bypass -File setup_env.ps1
```

#### Option 2: Manual Setup
If you prefer to set up manually or have execution policy restrictions:

1. Create a virtual environment:
```powershell
python -m venv venv
```

2. Upgrade pip, setuptools, and wheel:
```powershell
venv\Scripts\python.exe -m pip install --upgrade pip setuptools wheel
```

3. Install required packages:
```powershell
venv\Scripts\python.exe -m pip install -r requirements.txt --prefer-binary
```

### Activation

#### Option 1: Direct Activation
```powershell
powershell -ExecutionPolicy Bypass -File activate_env.ps1
```

#### Option 2: Manual Activation
```powershell
venv\Scripts\Activate.ps1
```

If you get an execution policy error, use:
```powershell
powershell -ExecutionPolicy Bypass -Command "& '.\venv\Scripts\Activate.ps1'"
```

#### Option 3: Using Python Directly (No Activation Required)
You can also run Python scripts directly without activating:
```powershell
venv\Scripts\python.exe your_script.py
```

## Installed Packages

- **mysql-connector-python**: Official MySQL connector for Python
- **SQLAlchemy**: SQL toolkit and ORM
- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **python-dotenv**: Environment variable management
- **python-dateutil**: Date/time utilities
- **requests**: HTTP library
- **pytest**: Testing framework
- **black**: Code formatter
- **pylint**: Code linter
- **mypy**: Static type checker

## Usage

### Basic MySQL Connection Example

```python
import mysql.connector
from mysql.connector import Error

try:
    connection = mysql.connector.connect(
        host='localhost',
        database='your_database',
        user='your_username',
        password='your_password'
    )
    
    if connection.is_connected():
        print("Successfully connected to MySQL")
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        record = cursor.fetchone()
        print("You're connected to database:", record)
        
except Error as e:
    print("Error while connecting to MySQL", e)
    
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("MySQL connection closed")
```

### Using SQLAlchemy

```python
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Create engine
engine = create_engine('mysql+mysqlconnector://user:password@localhost/database')

# Create session
Session = sessionmaker(bind=engine)
session = Session()

# Your database operations here
```

## Project Structure

```
Using_MySQL_Databases_With_Python/
├── venv/                    # Virtual environment (created after setup)
├── setup_env.ps1           # Automated setup script
├── activate_env.ps1        # Alternative activation script
├── requirements.txt        # Python package dependencies
└── README.md              # This file
```

## Troubleshooting

### Execution Policy Errors
If you encounter execution policy errors, you can:
1. Run PowerShell as Administrator and set the execution policy:
   ```powershell
   Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
   ```

2. Or bypass it for individual commands:
   ```powershell
   powershell -ExecutionPolicy Bypass -File script.ps1
   ```

### Package Installation Issues
If you encounter issues installing packages (especially pandas/numpy on Windows):
- Make sure you have the latest pip: `python -m pip install --upgrade pip`
- Use the `--prefer-binary` flag to download pre-built wheels
- Ensure you have Visual C++ Build Tools installed (if building from source)

## Contributing

Feel free to contribute to this project by submitting pull requests or opening issues.

## License

This project is open source and available under the MIT License.
- `.gitignore` - Git ignore rules

## Included Modules

- **mysql-connector-python** - Official MySQL driver
- **SQLAlchemy** - SQL toolkit and ORM
- **pandas** - Data manipulation and analysis
- **numpy** - Numerical computing
- **python-dotenv** - Environment variable management
- **requests** - HTTP library
- **pytest** - Testing framework
- **black** - Code formatter
- **pylint** - Code linter
- **mypy** - Static type checker
