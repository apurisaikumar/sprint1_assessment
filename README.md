# Sprint 1 - Python, OOP and SQL Competency Assessment

## Project Overview

This project was developed as part of the AI/ML Engineer Sprint 1 Assessment.

The objective of this sprint is to demonstrate:

* Object-Oriented Programming (OOP)
* Python Coding Standards
* Exception Handling
* Logging
* SQL Proficiency
* Modular Development
* Utility Function Design
* Git and GitHub Practices
* Unit Testing

---

## Project Structure

```text
project/

├── src/
│   ├── __init__.py
│   ├── loader.py
│   ├── writer.py
│   ├── logger.py
│   ├── database.py
│   ├── config.py
│   ├── exceptions.py
│   └── utils.py

├── sql/
│   ├── schema.sql
│   ├── queries.sql
│   ├── views.sql
│   └── indexes.sql

├── tests/
│   ├── conftest.py
│   ├── test_loader.py
│   └── test_utils.py

├── sample_data/

├── outputs/

├── logs/

├── config.json

├── main.py

├── requirements.txt

└── README.md
```

---

## Features Implemented

### DataLoader

Supports:

* CSV Files
* JSON Files
* TXT Files

Capabilities:

* File Path Validation
* Automatic File Type Detection
* Logging
* Exception Handling

---

### DataWriter

Supports:

* CSV Output
* JSON Output
* TXT Output
* Pickle Output

Capabilities:

* Output Directory Creation
* Logging
* Reusable Design

---

### LoggerManager

Features:

* Centralized Logging
* File Logging
* Console Logging

Log File:

```text
logs/application.log
```

Supported Levels:

* INFO
* WARNING
* ERROR

---

### Custom Exceptions

Implemented:

* InvalidFileException
* UnsupportedFileFormatException
* DatabaseConnectionException
* ConfigurationException

---

### Utility Functions

Implemented:

* Execution Time Decorator
* Path Validator
* File Extension Validator
* Timestamp Generator
* Configuration Reader
* Logger Helper
* Database Connection Helper

---

### Database Connector

Implemented using SQLite.

Features:

* Database Connection
* Query Execution
* Data Retrieval
* Connection Closure

---

### ConfigManager

Features:

* Configuration Loading
* Configuration Validation
* Property Usage
* Class Method Usage

---

## OOP Concepts Demonstrated

### Inheritance

```python
class DataLoader(BaseFileManager):
    pass

class DataWriter(BaseFileManager):
    pass
```

### Encapsulation

```python
self._file_path
self._database_path
```

### Composition

```python
self.logger = LoggerManager.get_logger()
```

### Static Methods

```python
@staticmethod
```

### Class Methods

```python
@classmethod
```

### Properties

```python
@property
```

### Type Hinting

Implemented across all modules.

### Docstrings

Implemented for all classes and methods.

---

## SQL Assessment

### Tables Created

1. customers
2. products
3. orders
4. order_items
5. payments

### Relationships

* One-to-Many
* Foreign Keys
* Primary Keys

### SQL Concepts Demonstrated

#### Basic Queries

* SELECT
* WHERE
* GROUP BY
* ORDER BY

#### Intermediate Queries

* INNER JOIN
* LEFT JOIN
* RIGHT JOIN (SQLite equivalent)
* UNION
* CASE

#### Advanced Queries

* CTE
* Subqueries
* ROW_NUMBER()
* RANK()
* DENSE_RANK()
* LAG()
* LEAD()

#### Optimization

* Indexes
* Views

---

## Unit Testing

Implemented using pytest.

Tests:

* test_loader.py
* test_utils.py

Run:

```bash
pytest -v
```

Sample Result:

```text
3 passed
```

---

## Installation

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows Git Bash:

```bash
source venv/Scripts/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the Project

```bash
python main.py
```

---

## Assumptions

* SQLite is used as the database engine.
* Sample data files are stored in the sample_data folder.
* Logs are generated inside the logs directory.
* Output files are generated inside the outputs directory.

---

## Sample Outputs

Generated Outputs:

```text
outputs/output.csv
outputs/output.json
outputs/output.txt
outputs/output.pkl
```

Generated Logs:

```text
logs/application.log
```

Generated Database:

```text
project.db
```

---

## Challenges Encountered

* Python package import issues during pytest execution.
* Logger configuration and singleton management.
* Reusable file handling design.
* SQL window function implementation.

---

## Key Learnings

* Object-Oriented Design Principles
* Exception Handling Best Practices
* Modular Python Development
* SQL Query Optimization
* Logging and Monitoring
* Unit Testing with pytest

---

## Future Enhancements

* Support for Excel Files
* Environment-Based Configuration
* Database Connection Pooling
* Advanced Test Coverage
* CI/CD Integration
* MLOps Integration

```
```
