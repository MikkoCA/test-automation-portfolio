# Test Automation Portfolio

A comprehensive test automation framework for web and API testing.

## Project Structure

```
.
├── tests/          # Test cases
├── pages/          # Page Object Model classes
├── utils/          # Utility functions and helpers
├── reports/        # Test execution reports
├── .env.example    # Environment variables template
├── pytest.ini      # Pytest configuration
└── requirements.txt # Python dependencies
```

## Setup

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd test-automation-portfolio
   ```

2. **Create a virtual environment**
   ```bash
   python -m venv .venv
   ```

3. **Activate the virtual environment**
   - Windows:
     ```bash
     .venv\Scripts\activate
     ```
   - Linux/Mac:
     ```bash
     source .venv/bin/activate
     ```

4. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

5. **Configure environment variables**
   ```bash
   cp .env.example .env
   # Edit .env with your actual values
   ```

## Running Tests

### Run all tests
```bash
pytest
```

### Run specific test file
```bash
pytest tests/test_example.py
```

### Run tests with markers
```bash
pytest -m smoke
pytest -m regression
```

### Run tests in parallel
```bash
pytest -n auto
```

### Run with verbose output
```bash
pytest -v
```

## Reports

Test reports are generated in the `reports/` directory:
- HTML report: `reports/report.html`
- JUnit XML: `reports/junit.xml`

## Configuration

Edit `pytest.ini` to customize test execution settings, markers, and output options.

## Environment Variables

Copy `.env.example` to `.env` and configure:
- API endpoints
- Browser settings
- Timeouts
- Other test configuration

## Contributing

1. Create a feature branch
2. Write tests following the existing structure
3. Ensure all tests pass
4. Submit a pull request

## License

MIT License

