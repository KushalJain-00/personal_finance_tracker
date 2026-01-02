# 💰 Personal Finance Tracker

A comprehensive command-line application for managing personal finances with expense tracking, income management, budget alerts, and financial analytics.

![Python Version](https://img.shields.io/badge/python-3.6%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Status](https://img.shields.io/badge/status-active-success)

## 📋 Table of Contents

- [Features](#features)
- [Demo](#demo)
- [Installation](#installation)
- [Usage](#usage)
- [Project Structure](#project-structure)
- [Technologies Used](#technologies-used)
- [Key Learnings](#key-learnings)
- [Future Enhancements](#future-enhancements)
- [Contributing](#contributing)
- [License](#license)
- [Contact](#contact)

## ✨ Features

### 💸 Expense Management
- **Add Expenses** - Record expenses with amount, category, and description
- **View All Expenses** - Display complete expense history with totals
- **Edit Expenses** - Modify existing expense details (amount, category, description)
- **Delete Expenses** - Remove unwanted expense entries
- **Category Breakdown** - Group and analyze expenses by category
- **Monthly Summaries** - View spending for current month

### 💵 Income Tracking
- **Add Income** - Record income from various sources (Salary, Freelance, Investments, etc.)
- **View Income** - Display all income records with totals
- **Source Management** - Track income from multiple sources

### 📊 Budget Management
- **Set Budgets** - Define monthly spending limits for each category
- **Budget Alerts** - Get warnings when approaching or exceeding budget limits
- **Budget Status** - Visual dashboard showing budget usage with progress bars
- **Smart Confirmations** - Confirm expenses that exceed budget limits

### 📈 Analytics & Insights
- **Data Analytics** - Comprehensive statistics including:
  - Total expenses and transaction count
  - Average expense per transaction
  - Highest and lowest expenses
  - Category-wise spending breakdown with percentages
  - Visual progress bars for category spending
- **Spending Trends** - Month-by-month spending analysis with:
  - Visual bar charts
  - Percentage changes from previous months
  - Spending increase/decrease indicators
- **Financial Dashboard** - Complete financial overview showing:
  - Monthly and total income
  - Monthly and total expenses
  - Savings calculations
  - Savings rate percentage
  - Financial health indicators
  - Income distribution visualization

### 🎨 User Experience
- Color-coded status indicators (🔴 Over budget, 🟡 Warning, 🟢 Good)
- Visual progress bars for budgets and categories
- Emoji indicators for better readability
- Comprehensive error handling and input validation
- User-friendly menu system

## 🎬 Demo

```
💰 Welcome to Personal Expense Tracker!
Loaded 15 expenses

============================================================
💰 EXPENSE TRACKER v3.0
============================================================

📊 EXPENSES
  1. Add Expense
  2. View All Expenses
  3. Edit Expense
  4. Delete Expense
  5. View by Category
  6. Monthly Summary

💵 INCOME
  7. Add Income
  8. View All Income

📈 ANALYTICS & BUDGETS
  9. Budget Status
 10. Set Budgets
 11. Data Analytics
 12. Spending Trends
 13. Financial Dashboard

 0. Exit
============================================================
```

### Budget Status Example:
```
FOOD
  Budget:    ₹500.00
  Spent:     ₹450.00
  Remaining: ₹50.00
  [████████████████████████░░░░░░] 90.0% - ⚠️  Warning
```

### Analytics Example:
```
📊 CATEGORY BREAKDOWN
------------------------------------------------------------
FOOD         ₹4,500.00 [██████████████████░░░░░░░░░░░░] 45.0%
TRANSPORT    ₹2,500.00 [██████████░░░░░░░░░░░░░░░░░░░░] 25.0%
UTILITIES    ₹1,500.00 [██████░░░░░░░░░░░░░░░░░░░░░░░░] 15.0%
```

## 🚀 Installation

### Prerequisites
- Python 3.6 or higher
- No external dependencies required (uses Python standard library only!)

### Steps

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/expense-tracker.git
   cd expense-tracker
   ```

2. **Run the application**
   ```bash
   python expense_tracker.py
   ```

That's it! No pip install needed - everything uses Python's standard library.

## 📖 Usage

### Starting the Application
```bash
python expense_tracker.py
```

### Adding an Expense
1. Select option `1` from the main menu
2. Enter the amount (must be positive)
3. Choose a category (1-5)
4. Enter a description
5. Confirm if budget alert appears

### Setting Budgets
1. Select option `10` from the main menu
2. Enter new budget amounts for each category
3. Press Enter to keep current budget for any category

### Viewing Analytics
1. Select option `11` for comprehensive data analytics
2. Select option `12` for month-by-month spending trends
3. Select option `13` for financial dashboard with savings

### Managing Income
1. Select option `7` to add income
2. Choose income source or enter custom source
3. Add optional description

## 📁 Project Structure

```
expense-tracker/
│
├── expense_tracker.py       # Main application file
├── expenses.json           # Data storage (auto-created)
├── README.md              # This file
└── LICENSE                # MIT License (optional)
```

### Data Storage
All data is stored in `expenses.json` with the following structure:
```json
{
  "expenses": [
    {
      "id": 1,
      "date": "2025-01-15 14:30:00",
      "amount": 500.0,
      "category": "FOOD",
      "description": "Groceries"
    }
  ],
  "income": [
    {
      "id": 1,
      "date": "2025-01-01 09:00:00",
      "amount": 50000.0,
      "source": "Salary",
      "description": "Monthly salary"
    }
  ],
  "budgets": {
    "FOOD": 5000,
    "TRANSPORT": 3000,
    "SNACKS": 2000,
    "UTILITIES": 4000,
    "OTHER": 2000
  }
}
```

## 🛠️ Technologies Used

- **Python 3** - Core programming language
- **json** - Data persistence
- **datetime** - Date and time handling
- **os** - File operations

### Why No External Dependencies?
This project intentionally uses only Python's standard library to:
- Demonstrate proficiency with core Python
- Ensure easy installation and portability
- Minimize dependency management
- Show understanding of fundamental concepts

## 🎓 Key Learnings

### Technical Skills Developed
- **Data Structures**: Complex nested dictionaries and lists for data management
- **File I/O**: JSON serialization and deserialization with error handling
- **Input Validation**: Robust validation with while loops and try-except blocks
- **Data Analysis**: Calculations for trends, percentages, and aggregations
- **String Formatting**: f-strings and alignment for visual displays
- **Error Handling**: Comprehensive try-except blocks for user input
- **Code Organization**: Modular function design with clear separation of concerns

### Software Development Practices
- **Iterative Development**: Built features incrementally
- **Code Review**: Fixed bugs through systematic review
- **Testing**: Validated edge cases and error conditions
- **User Experience**: Designed intuitive menus and helpful feedback
- **Documentation**: Comprehensive code comments and README

### Problem-Solving Approaches
- Breaking complex features into smaller functions
- Handling edge cases (division by zero, empty data, invalid input)
- Integrating multiple systems (expenses + income + budgets)
- Creating visual feedback with limited CLI capabilities

## 🔮 Future Enhancements

### Planned Features
- [ ] **Search Functionality** - Search expenses by description or date range
- [ ] **Export to CSV** - Export data for analysis in Excel/Google Sheets
- [ ] **Recurring Expenses** - Track and auto-generate recurring expenses
- [ ] **Multiple Currencies** - Support for different currencies with conversion
- [ ] **Data Visualization** - Charts using matplotlib or plotly
- [ ] **Web Interface** - Flask/Django web application
- [ ] **Database Integration** - SQLite or PostgreSQL for better data management
- [ ] **Multi-user Support** - User authentication and separate accounts
- [ ] **Mobile App** - React Native or Flutter mobile version
- [ ] **Cloud Sync** - Backup data to cloud storage

### Technical Improvements
- [ ] Add unit tests using pytest
- [ ] Implement logging for debugging
- [ ] Create configuration file for settings
- [ ] Add data validation schemas
- [ ] Implement backup/restore functionality

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch** (`git checkout -b feature/AmazingFeature`)
3. **Commit your changes** (`git commit -m 'Add some AmazingFeature'`)
4. **Push to the branch** (`git push origin feature/AmazingFeature`)
5. **Open a Pull Request**

### Areas for Contribution
- Bug fixes
- New features from the roadmap
- Documentation improvements
- Code optimization
- Test coverage
- UI/UX enhancements

## 📝 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👨‍💻 Contact

**Your Name**
- GitHub: [@Kushal-00](https://github.com/Kushal-00)
- LinkedIn: [Kushal Jain](https://www.linkedin.com/in/kushal-jain-855293376)
- Email: harshilkushal100@gmail.com

## 🙏 Acknowledgments

- Built as part of a Python learning journey
- Inspired by the need for simple, effective personal finance tracking
- Thanks to the Python community for excellent documentation

## 📊 Project Stats

- **Lines of Code**: ~735
- **Functions**: 18
- **Features**: 12
- **Development Time**: 18 hours
- **Status**: Production Ready

---

⭐ **Star this repo** if you find it helpful!

🐛 **Found a bug?** Open an issue!

💡 **Have an idea?** Submit a feature request!
