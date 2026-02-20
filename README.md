# 💰 Personal Expense Tracker

A production-ready, secure CLI application for managing personal finances with military-grade encryption. Track expenses, income, budgets, and financial trends—all protected by a master password with zero-knowledge architecture.

![Python Version](https://img.shields.io/badge/python-3.7%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Security](https://img.shields.io/badge/security-AES--128-red)
![Status](https://img.shields.io/badge/status-production--ready-success)

## ✨ Features

### 💸 Expense Management
- **Add Expenses** - Track spending with categories, amounts, and descriptions
- **View All** - Display complete expense history with totals
- **Edit Expenses** - Modify existing entries
- **Delete Expenses** - Remove unwanted entries with confirmation
- **Category Filtering** - View expenses by specific categories
- **Monthly Summaries** - Automatic month-by-month breakdowns

### 💵 Income Tracking
- **Multiple Sources** - Track salary, freelance, investments, pocket money
- **Complete History** - View all income records with totals
- **Source-Based Analysis** - See income breakdown by source

### 📊 Budget Management
- **Set Category Budgets** - Define spending limits per category
- **Real-Time Status** - Live budget tracking with visual indicators
- **Overspending Alerts** - Automatic warnings when approaching/exceeding limits
- **Progress Bars** - Visual budget consumption tracking

### 📈 Analytics & Insights
- **Spending Trends** - Week-by-week and month-by-month analysis
- **Category Breakdown** - See where your money goes
- **Financial Dashboard** - Comprehensive overview with health indicators
- **Savings Rate** - Track how much you're saving vs spending

### 🔐 Security
- **Master Password Protection** - One password secures all your data
- **AES-128 Encryption** - Military-grade Fernet encryption
- **PBKDF2 Key Derivation** - 100,000 iterations for maximum security
- **Zero-Knowledge Architecture** - Master password never stored
- **Timing Attack Protection** - Constant-time password comparison
- **Platform-Specific Input** - Windows password masking with asterisks

## 🖼️ Preview

```
╔══════════════════════════════════════════════════════════╗
║                                                          ║
║                   FINANCIAL TRACKER                      ║
║                        v3.0                              ║
║                                                          ║
║            SECURE FINANCIAL TRACKER CLI APP              ║
║                                                          ║
╚══════════════════════════════════════════════════════════╝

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

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Installation

**1. Clone the repository**
```bash
git clone https://github.com/KushalJain-00/personal_finance_tracker.git
cd personal_finance_tracker
```

**2. Install dependencies**
```bash
pip install cryptography
```

**3. Run the application**
```bash
python expense_tracker.py
```

### First Time Setup

On first run, you'll create a **master password**:

```
🔐 CREATE MASTER PASSWORD

Requirements:
  • At least 8 characters
  • One uppercase letter (A-Z)
  • One lowercase letter (a-z)
  • One number (0-9)
  • One special character (!@#$...)

Enter master password: ********
Confirm master password: ********

✅ Master password created successfully!
```

⚠️ **CRITICAL:** If you forget your master password, your data **CANNOT** be recovered!

## 📖 Usage Guide

### Adding an Expense

```
1. Select "Add Expense" from menu
2. Enter amount: ₹500
3. Choose category: 
   1. FOOD
   2. TRANSPORT
   3. SNACKS
   4. UTILITIES
   5. OTHER
4. Enter description: "Lunch at restaurant"
5. ✅ Expense added!
```

### Setting Budgets

```
1. Select "Set Budgets"
2. Choose category: FOOD
3. Enter monthly budget: ₹5000
4. Budget set! System will track spending and alert you
```

### Viewing Analytics

**Data Analytics** shows:
- Total expenses by category
- Spending percentages
- Visual bar charts
- Category-wise summaries

**Spending Trends** shows:
- Weekly spending patterns
- Monthly comparisons
- Trend analysis
- Growth/reduction metrics

**Financial Dashboard** shows:
- Total income vs expenses
- Current savings
- Savings rate
- Financial health indicator

## 🔧 Technical Details

### Encryption Specification

| Component | Implementation |
|-----------|---------------|
| **Symmetric Encryption** | Fernet (AES-128 CBC + HMAC) |
| **Key Derivation** | PBKDF2-HMAC-SHA256, 100,000 iterations |
| **Master Password Hash** | PBKDF2-HMAC-SHA256 with random 32-byte salt |
| **Password Comparison** | Constant-time with `hmac.compare_digest()` |
| **Data Integrity** | Authenticated encryption (detects tampering) |

### Categories

**Pre-defined categories:**
- 🍔 FOOD - Groceries, restaurants, dining
- 🚗 TRANSPORT - Fuel, public transit, ride-sharing
- 🍿 SNACKS - Coffee, snacks, treats
- 💡 UTILITIES - Bills, subscriptions, services
- 📦 OTHER - Miscellaneous expenses

### File Structure

```
personal-finance-tracker/
├── expense_tracker.py        # Main application
├── migrate_expenses.py       # Data migration tool
├── expenses.json             # Encrypted data storage (auto-created)
├── master.key               # Master password hash (auto-created)
├── README.md                # Documentation
├── CHANGELOG.md             # Version history
└── .gitignore              # Git ignore rules
```

### Data Storage Format

**Encrypted File (expenses.json):**
```json
// Stored as encrypted binary, decrypts to:
{
  "expenses": [
    {
      "id": 1,
      "date": "2026-02-20 14:30:45",
      "amount": 500.0,
      "category": "FOOD",
      "description": "Lunch at restaurant"
    }
  ],
  "income": [
    {
      "id": 1,
      "date": "2026-02-01 09:00:00",
      "amount": 50000.0,
      "source": "Salary",
      "description": "Monthly salary"
    }
  ],
  "budgets": {
    "FOOD": 5000,
    "TRANSPORT": 3000
  }
}
```

## 🔒 Security Features

### What Makes This Secure?

1. **Military-Grade Encryption**
   - AES-128 approved by NSA for classified data
   - Fernet provides authenticated encryption

2. **Proper Key Derivation**
   - 100,000 PBKDF2 iterations (intentionally slow)
   - Each derivation takes ~100ms
   - Prevents brute-force attacks

3. **Timing Attack Protection**
   - Uses `hmac.compare_digest()` for constant-time comparison
   - Prevents password guessing through timing analysis

4. **Zero-Knowledge Architecture**
   - Master password never stored in any form
   - Only salted hash for verification
   - Even with all files, data is useless without password

5. **Data Integrity**
   - Authenticated encryption detects tampering
   - Modified data won't decrypt

### What This Protects Against

| Attack Type | Protection |
|-------------|-----------|
| Brute Force | ✅ 100,000 iteration PBKDF2 |
| Dictionary Attack | ✅ Password strength requirements |
| Rainbow Tables | ✅ Unique random salt |
| Timing Attacks | ✅ Constant-time comparison |
| File Theft | ✅ Strong encryption, no plaintext |
| Data Tampering | ✅ Authenticated encryption (HMAC) |

### What This Does NOT Protect Against

- ❌ **Keyloggers/Malware** - Secure your system first
- ❌ **Shoulder Surfing** - Be aware of surroundings
- ❌ **Forgotten Password** - No recovery possible (by design)

## 📊 Budget System

### How Budgets Work

1. **Set Monthly Limits** per category
2. **Track in Real-Time** as you add expenses
3. **Visual Indicators** show status:
   - 🟢 **Green** - Under 75% of budget (healthy)
   - 🟡 **Yellow** - 75-100% of budget (caution)
   - 🔴 **Red** - Over budget (alert!)

### Budget Status Display

```
📊 BUDGET STATUS

FOOD
Budget: ₹5000 | Spent: ₹3200 (64%)
[████████████░░░░░░░░] 🟢 Healthy

TRANSPORT
Budget: ₹3000 | Spent: ₹2800 (93%)
[██████████████████░░] 🟡 Caution!

SNACKS
Budget: ₹1000 | Spent: ₹1200 (120%)
[████████████████████] 🔴 Over Budget!
```

## 🔄 Data Migration

### Migrating from Unencrypted Version

If you have data from an older unencrypted version:

**1. Run migration script**
```bash
python migrate_expenses.py
```

**2. Follow prompts**
- Creates timestamped backup
- Encrypts all existing data
- Preserves everything

**3. Verify**
```bash
python expense_tracker.py
# Check all data is present
```

**Features:**
- ✅ Automatic backup creation
- ✅ Data verification
- ✅ Safe rollback if issues
- ✅ Preserves all expenses, income, budgets

## 🧪 Analytics Examples

### Spending Trends

```
📊 WEEKLY SPENDING TRENDS

Week 1: ₹4,200  [████████░░]
Week 2: ₹5,800  [███████████]
Week 3: ₹3,900  [███████░░░]
Week 4: ₹6,200  [████████████]

Average: ₹5,025/week
Trend: ↗ Increasing
```

### Financial Dashboard

```
💰 FINANCIAL DASHBOARD

Total Income:    ₹50,000
Total Expenses:  ₹32,450
Current Savings: ₹17,550
Savings Rate:    35%

💡 Financial Health: 🟢 Excellent! You're saving well.

Top Spending Categories:
1. FOOD      - ₹12,500 (38%)
2. TRANSPORT - ₹8,200 (25%)
3. UTILITIES - ₹6,300 (19%)
```

## 🎯 Common Use Cases

### Monthly Budget Planning
1. Set budgets for all categories
2. Track spending throughout month
3. Review budget status regularly
4. Adjust spending based on alerts

### Income/Expense Analysis
1. Add all income sources
2. Track all expenses
3. View financial dashboard
4. Monitor savings rate

### Spending Pattern Analysis
1. Use "Spending Trends" feature
2. Identify high-spending periods
3. Compare month-over-month
4. Optimize spending habits

## 🐛 Troubleshooting

### "Module 'cryptography' not found"
```bash
pip install cryptography
```

### "Unable to decrypt expenses"
**Possible causes:**
- Wrong master password
- Corrupted file
- File modified externally

**Solution:** Use backup file or start fresh

### Forgot Master Password
**Unfortunately:** No recovery option (zero-knowledge security)

**You must:**
1. Delete `master.key` and `expenses.json`
2. Start fresh with new master password
3. Manually re-enter data OR restore from backup

### Data Not Saving
**Check:**
- Do you have write permissions?
- Is disk full?
- Is `expenses.json` read-only?

## 🗺️ Roadmap

**Completed ✅**
- [x] Expense tracking
- [x] Income tracking
- [x] Budget management
- [x] Analytics and trends
- [x] Master password protection
- [x] AES-128 encryption
- [x] Data migration tool
- [x] Financial dashboard

**Future Enhancements 🚀**
- [ ] Export to CSV/Excel
- [ ] Generate PDF reports
- [ ] Recurring expenses
- [ ] Category customization
- [ ] Multi-currency support
- [ ] Cloud backup (zero-knowledge)
- [ ] Mobile app
- [ ] Receipt scanning (OCR)

## 📝 Requirements

```
cryptography>=41.0.0
```

**Optional for development:**
```
pytest>=7.4.0  # For testing
```

## 🤝 Contributing

Contributions welcome! Areas for contribution:
- Additional analytics features
- Export functionality
- Custom categories
- Receipt scanning
- Multi-currency support
- Testing coverage

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **cryptography** library by Python Cryptographic Authority
- Inspired by Mint, YNAB, and other personal finance tools
- Built to demonstrate secure personal finance management

## 👨‍💻 Author

**Kushal Jain**
- GitHub: [@KushalJain-00](https://github.com/KushalJain-00)
- LinkedIn: [Kushal Jain](https://www.linkedin.com/in/kushal-jain-855293376)
- Email: harshilkushal100@gmail.com

## ⚠️ Disclaimer

This application is provided as-is for personal use. While it implements industry-standard security practices, use at your own risk. For managing large amounts of money or critical financial data, consider professional financial management software.

## 📊 Project Stats

- **Lines of Code:** ~970
- **Features:** 13 major features
- **Security Layers:** 5
- **Categories:** 5 default (customizable)
- **Development Time:** ~12 hours
- **Status:** Production Ready

## 🎓 Learning Resources

**Concepts Demonstrated:**
- File encryption/decryption
- Password hashing vs encryption
- Key derivation functions
- Zero-knowledge architecture
- Authenticated encryption
- Data persistence
- Budget algorithms
- Financial analytics
- CLI application design

## ⭐ Support

If you find this project helpful:
- Star this repository ⭐
- Share with friends
- Report bugs via [Issues](https://github.com/KushalJain-00/personal_finance_tracker/issues)
- Contribute improvements

---

**💰 Your finances. Encrypted. Organized. Always secure.** 💰

*"The best time to start tracking your finances was yesterday. The second best time is now."*

---

## 🔐 Security Notice

**Never share your master password!**  
**Never commit `expenses.json` or `master.key` to public repositories!**  
**Always keep backups of your data!**
