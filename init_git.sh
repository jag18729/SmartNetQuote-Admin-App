#!/bin/bash

echo "Initializing SmartNetQuote Git Repository..."

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    git init
    echo "✓ Git repository initialized"
else
    echo "✓ Git repository already exists"
fi

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: SmartNetQuote Admin App v1.0.0

- FastAPI backend with OOP structure
- User and Quote CRUD operations
- Password hashing and validation
- Auto cost estimation logic
- RESTful API with OpenAPI docs
- Complete project documentation"

echo ""
echo "✓ Initial commit created"
echo ""
echo "Next steps:"
echo "1. Create repository on GitHub: SmartNetQuote-Admin-App"
echo "2. Add remote: git remote add origin https://github.com/YOUR_USERNAME/SmartNetQuote-Admin-App.git"
echo "3. Push to GitHub: git push -u origin main"
echo ""
echo "Or use the GitHub CLI:"
echo "gh repo create SmartNetQuote-Admin-App --public --source=. --remote=origin --push"
