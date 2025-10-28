# Contributing to SmartNetQuote

Thanks for your interest in contributing to SmartNetQuote.

## Development Setup

1. Fork the repository
2. Clone your fork:
   ```bash
   git clone https://github.com/YOUR_USERNAME/SmartNetQuote-Admin-App.git
   cd SmartNetQuote-Admin-App/backend
   ```

3. Create a virtual environment:
   ```bash
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
   ```

4. Set up environment:
   ```bash
   cp .env.example .env
   ```

5. Run the development server:
   ```bash
   uvicorn main:app --reload
   ```

## Making Changes

1. Create a feature branch:
   ```bash
   git checkout -b feature_name
   ```

2. Make your changes following the code style:
   - Use clear variable names (example_variable)
   - Keep functions small and focused
   - Add docstrings to classes and functions
   - Follow PEP 8 style guide

3. Test your changes:
   ```bash
   # Test the API manually
   curl http://localhost:8000/health
   ```

4. Commit your changes:
   ```bash
   git add .
   git commit -m "Add feature description"
   ```

5. Push to your fork:
   ```bash
   git push origin feature_name
   ```

6. Open a Pull Request

## Code Style

- Write simple, clear code
- Use descriptive names for variables and functions
- Keep files organized in the proper directories
- Add comments for complex logic
- Follow the existing OOP structure

## Project Structure

New features should follow this pattern:

1. **Model** (models/): Database table definition
2. **Schema** (schemas/): Request/response validation
3. **Service** (services/): Business logic
4. **Route** (routes/): API endpoints

## Pull Request Guidelines

- Clear title describing the change
- Description of what changed and why
- Reference any related issues
- Make sure the code runs without errors
- Update documentation if needed

## Questions?

Open an issue or reach out to the project maintainers.
