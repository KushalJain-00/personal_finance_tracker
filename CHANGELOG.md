# Changelog

All notable changes to Personal Expense Tracker will be documented in this file.

## [3.0.0] - 2026-02-20

### 🔐 Major Security Update - Encryption Added!

This version adds complete encryption to all financial data. This is a **BREAKING CHANGE** - old unencrypted data must be migrated.

### Added
- 🔐 **Master Password System** - One password protects all data
- 🔒 **AES-128 Encryption** - Military-grade Fernet encryption for all data
- 🔑 **PBKDF2 Key Derivation** - 100,000 iterations for maximum security
- 🛡️ **Zero-Knowledge Architecture** - Master password never stored
- ⏱️ **Timing Attack Protection** - Constant-time password comparison
- 🪟 **Windows Password Masking** - Asterisks when typing password
- 🎨 **Professional Banner** - Enhanced visual design
- ✨ **Smooth Animations** - Typewriter effects and transitions
- 🔄 **Data Migration Tool** - migrate_expenses.py for upgrading from v2.0
- 💾 **Automatic Backups** - Migration creates timestamped backups
- ⚠️ **InvalidToken Handling** - Graceful handling of decryption failures
- 🏗️ **Enhanced Error Messages** - Clear, helpful error information

### Changed
- **Data Storage Format** - Now stored encrypted (binary) instead of plain JSON
- **File Access** - All data read/write now goes through encryption layer
- **Startup Flow** - Now includes master password creation/login
- **Exit Animation** - Smooth, professional exit with vault locking message

### Security
- ✅ All data encrypted at rest
- ✅ Master password hashed with PBKDF2-HMAC-SHA256
- ✅ Unique random salt per installation
- ✅ Authenticated encryption prevents tampering
- ✅ Constant-time password verification

### Migration
- Unencrypted data from v2.0 must be migrated using migrate_expenses.py
- Migration process preserves all expenses, income, and budgets
- Automatic backup creation before migration
- Data verification after encryption

### Files Added
- `master.key` - Master password hash and salt (auto-generated)
- `migrate_expenses.py` - Data migration utility

### Files Changed
- `expenses.json` - Now stored encrypted (was plain JSON)

## [2.0.0] - 2026-02-13

### Added
- 📊 **Data Analytics** - Comprehensive spending analysis
- 📈 **Spending Trends** - Weekly and monthly trend tracking
- 💹 **Financial Dashboard** - Complete financial health overview
- 🎯 **Budget Status** - Visual budget tracking with progress bars
- 💰 **Savings Rate** - Track saving vs spending percentage
- 📊 **Category Breakdown** - Detailed expense distribution
- 🟢 **Financial Health Indicator** - Red/Yellow/Green health status
- 📅 **Monthly Summaries** - Automatic month-by-month breakdowns
- 💵 **Income Sources** - Pre-defined source categories
- ✏️ **Edit Expenses** - Modify existing expense entries
- 🔍 **View by Category** - Filter expenses by category
- 🎨 **Enhanced UI** - Better formatting and visual indicators

### Changed
- Improved menu organization with sections
- Better error handling throughout
- Enhanced data validation
- Improved user feedback messages

### Technical
- Refactored code into classes (Income, Expense, Budget, Analytics, Data)
- Better code organization and modularity
- Improved data structure with budgets dictionary
- Enhanced error messages

## [1.0.0] - 2026-02-05

### Added - Initial Release
- ➕ **Add Expenses** - Track spending with amount, category, description
- 📋 **View All Expenses** - Display complete expense history
- 🗑️ **Delete Expenses** - Remove unwanted entries
- 💵 **Add Income** - Track income from various sources
- 📊 **View All Income** - Display income history with totals
- 🎯 **Set Budgets** - Define spending limits per category
- ⚠️ **Budget Alerts** - Warnings when approaching/exceeding budgets
- 💾 **Data Persistence** - Save/load data in JSON format
- 🏷️ **5 Categories** - FOOD, TRANSPORT, SNACKS, UTILITIES, OTHER
- 📅 **Date Tracking** - Automatic timestamp for all entries
- 🆔 **Auto ID Generation** - Unique IDs for all entries

### Categories Included
- 🍔 FOOD - Groceries, restaurants, dining
- 🚗 TRANSPORT - Fuel, transit, ride-sharing
- 🍿 SNACKS - Coffee, snacks, treats
- 💡 UTILITIES - Bills, subscriptions
- 📦 OTHER - Miscellaneous expenses

### File Structure
- `expense_tracker.py` - Main application file
- `expenses.json` - Data storage (plain JSON)

### Technical Stack
- Python 3.7+
- JSON for data storage
- datetime for timestamps
- Object-oriented design

---

## Version Numbering

This project follows [Semantic Versioning](https://semver.org/):
- **MAJOR** version for incompatible API changes
- **MINOR** version for new functionality (backwards compatible)
- **PATCH** version for backwards compatible bug fixes

---

## Upgrade Guide

### From v2.0 to v3.0 (Encryption Added)

**IMPORTANT:** This is a breaking change! Follow these steps:

**Step 1: Backup Your Data**
```bash
# Make a copy of your current expenses.json
copy expenses.json expenses_backup.json
```

**Step 2: Run Migration**
```bash
# Run the migration script
python migrate_expenses.py
```

**Step 3: Create Master Password**
- Follow prompts to create master password
- Store it safely - cannot be recovered if lost!

**Step 4: Verify**
```bash
# Run the new version
python expense_tracker.py
# Enter master password
# Verify all data is present
```

**Step 5: Clean Up**
```bash
# Once verified, you can delete the backup
# BUT KEEP IT until you're 100% sure everything works!
```

### From v1.0 to v2.0 (Analytics Added)

No migration needed - fully backwards compatible.
Simply replace expense_tracker.py and run!

---

## Breaking Changes

### v3.0.0
- **Data format changed** from plain JSON to encrypted
- **New files required**: master.key (auto-created)
- **Master password required** to access data
- **Migration mandatory** for existing users
- **Old unencrypted files incompatible** with new version

### v2.0.0
- No breaking changes (backwards compatible)

---

## Security Updates

### v3.0.0
- Added AES-128 encryption for all data
- Implemented PBKDF2 key derivation (100k iterations)
- Zero-knowledge architecture
- Timing attack protection
- Password strength requirements

---

## Known Issues

### v3.0.0
- Master password cannot be recovered if forgotten (by design)
- Migration requires all data to fit in memory
- Windows-only password masking (uses getpass on other platforms)

### v2.0.0
- No encryption (fixed in v3.0.0)
- Data stored in plain text (fixed in v3.0.0)

---

## Future Releases

### [3.1.0] - Planned
- Password strength indicator
- Change master password feature
- Export to CSV/Excel
- PDF report generation

### [3.2.0] - Planned
- Recurring expenses
- Category customization
- Multi-currency support
- Expense search feature

### [4.0.0] - Future
- Cloud backup (zero-knowledge)
- Multi-device sync
- Mobile app
- Receipt scanning (OCR)
- Bill reminders

---

## Contributors

- **Kushal Jain** - Initial work and all versions

---

## Support

For issues or questions:
- GitHub Issues: https://github.com/KushalJain-00/personal_finance_tracker/issues
- Email: harshilkushal100@gmail.com

---

*Keep this changelog updated with each release!*
