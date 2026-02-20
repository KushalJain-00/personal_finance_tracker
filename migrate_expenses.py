"""
EXPENSE TRACKER DATA MIGRATION SCRIPT
======================================

This script migrates your old unencrypted expenses.json 
to the new encrypted format with master password protection.

WHAT IT DOES:
1. Backs up your old expenses.json
2. Reads your existing data
3. Creates master password (if needed)
4. Encrypts and saves in new format
5. Keeps backup safe!

HOW TO USE:
1. Make sure expenses.json exists in same folder
2. Run: python migrate_expenses.py
3. Follow prompts
4. Your data will be encrypted!
"""

import os
import sys
import json
import hashlib
import base64
import shutil
from datetime import datetime
from cryptography.fernet import Fernet
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

# Same secure input from your expense tracker
if sys.platform == "win32":
    import msvcrt
    def secure_input(prompt=""):
        if prompt:
            print(prompt, end="", flush=True)
        password = ""
        while True:
            char = msvcrt.getch()
            if char == b'\r' or char == b'\n':
                print()
                break
            elif char == b'\x08':
                if password:
                    password = password[:-1]
                    print('\b \b', end="", flush=True)
            else:
                password += char.decode('utf-8')
                print('*', end="", flush=True)
        return password
else:
    from getpass import getpass
    def secure_input(prompt=""):
        return getpass(prompt)

# File names
OLD_FILE = "expenses.json"
BACKUP_FILE = f"expenses_backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
NEW_FILE = "expenses.json"
MASTER_FILE = "master.key"
SALT_SIZE = 32

print("="*60)
print("🔄 EXPENSE TRACKER DATA MIGRATION")
print("="*60)
print("\nThis script will:")
print("  1. Backup your current data")
print("  2. Create master password")
print("  3. Encrypt your data")
print("  4. Save in new format")
print("\n⚠️  Your old data will be safely backed up!")
print("="*60)

# Step 1: Check if old file exists
if not os.path.exists(OLD_FILE):
    print(f"\n❌ Error: {OLD_FILE} not found!")
    print("   Make sure this script is in the same folder as expenses.json")
    input("\nPress Enter to exit...")
    sys.exit(1)

print(f"\n✅ Found {OLD_FILE}")

# Step 2: Backup old file
try:
    shutil.copy(OLD_FILE, BACKUP_FILE)
    print(f"✅ Backup created: {BACKUP_FILE}")
except Exception as e:
    print(f"\n❌ Error creating backup: {e}")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Step 3: Read old data
try:
    with open(OLD_FILE, 'r') as f:
        old_data = json.load(f)
    
    # Handle different data formats
    if isinstance(old_data, dict):
        # Already has structure
        expenses = old_data.get('expenses', [])
        income = old_data.get('income', [])
        budgets = old_data.get('budgets', {})
    elif isinstance(old_data, list):
        # Old format - just expenses list
        expenses = old_data
        income = []
        budgets = {}
    else:
        print("\n❌ Unknown data format!")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    print(f"\n📊 Data found:")
    print(f"   Expenses: {len(expenses)}")
    print(f"   Income: {len(income)}")
    print(f"   Budgets: {len(budgets)}")
    
    if len(expenses) == 0 and len(income) == 0:
        print("\n⚠️  No data to migrate!")
        proceed = input("\nDo you want to proceed anyway? (y/n): ").lower()
        if proceed != 'y':
            print("Migration cancelled.")
            input("\nPress Enter to exit...")
            sys.exit(0)

except json.JSONDecodeError:
    print(f"\n❌ Error: {OLD_FILE} is not valid JSON!")
    print("   It might already be encrypted!")
    print(f"   Check your backup: {BACKUP_FILE}")
    input("\nPress Enter to exit...")
    sys.exit(1)
except Exception as e:
    print(f"\n❌ Error reading old data: {e}")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Step 4: Check if master password already exists
if os.path.exists(MASTER_FILE):
    print(f"\n⚠️  Master password already exists!")
    choice = input("Do you want to use existing master password? (y/n): ").lower()
    
    if choice == 'y':
        # Use existing master password
        print("\n🔑 Enter existing master password to proceed:")
        master_password = secure_input("Master password: ")
        
        # Verify it's correct
        try:
            with open(MASTER_FILE, 'r') as f:
                data = json.load(f)
            salt = bytes.fromhex(data['salt'])
            stored_hash = bytes.fromhex(data['hash'])
            
            # Hash entered password
            password_hash = hashlib.pbkdf2_hmac('sha256', master_password.encode('utf-8'), salt, 100000)
            
            if password_hash != stored_hash:
                print("\n❌ Incorrect password!")
                input("\nPress Enter to exit...")
                sys.exit(1)
            
            print("✅ Password verified!")
            
        except Exception as e:
            print(f"\n❌ Error verifying password: {e}")
            input("\nPress Enter to exit...")
            sys.exit(1)
    else:
        print("\n⚠️  Cannot proceed without master password!")
        print("   Please either:")
        print("   1. Use existing master password, OR")
        print("   2. Delete master.key to create new one")
        input("\nPress Enter to exit...")
        sys.exit(1)
else:
    # Create new master password
    print("\n" + "="*60)
    print("🔐 CREATE MASTER PASSWORD")
    print("="*60)
    print("\nThis password will protect ALL your financial data.")
    print("⚠️  If you forget it, you CANNOT recover your data!")
    print("\nRequirements:")
    print("  • At least 8 characters")
    print("  • One uppercase letter (A-Z)")
    print("  • One lowercase letter (a-z)")
    print("  • One number (0-9)")
    print("  • One special character (!@#$...)")
    print("="*60)
    
    while True:
        master_password = secure_input("\nEnter master password: ")
        
        # Validate password
        check = all([
            len(master_password) >= 8,
            any(c.islower() for c in master_password),
            any(c.isupper() for c in master_password),
            any(c.isdigit() for c in master_password),
            any(not c.isalnum() for c in master_password)
        ])
        
        if not check:
            print("❌ Password does not meet requirements! Try again.")
            continue
        
        confirm = secure_input("Confirm master password: ")
        
        if master_password != confirm:
            print("❌ Passwords don't match! Try again.")
            continue
        
        # Create master password hash
        salt = os.urandom(SALT_SIZE)
        password_hash = hashlib.pbkdf2_hmac('sha256', master_password.encode('utf-8'), salt, 100000)
        
        master_data = {
            'salt': salt.hex(),
            'hash': password_hash.hex()
        }
        
        try:
            with open(MASTER_FILE, 'w') as f:
                json.dump(master_data, f)
            print("\n✅ Master password created!")
            break
        except Exception as e:
            print(f"\n❌ Error creating master password: {e}")
            input("\nPress Enter to exit...")
            sys.exit(1)

# Step 5: Generate encryption key
print("\n🔐 Generating encryption key...")

try:
    # Read master password hash to get salt
    with open(MASTER_FILE, 'r') as f:
        master_data = json.load(f)
    
    salt = bytes.fromhex(master_data['salt'])
    
    # Derive encryption key using PBKDF2
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=32,
        salt=salt,
        iterations=100000
    )
    key = base64.urlsafe_b64encode(kdf.derive(master_password.encode()))
    fernet = Fernet(key)
    
    print("✅ Encryption key generated!")

except Exception as e:
    print(f"\n❌ Error generating encryption key: {e}")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Step 6: Encrypt and save data
print("\n💾 Encrypting data...")

try:
    # Prepare data structure
    data = {
        'expenses': expenses,
        'income': income,
        'budgets': budgets
    }
    
    # Convert to JSON
    json_data = json.dumps(data, indent=2)
    
    # Encrypt
    encrypted_data = fernet.encrypt(json_data.encode('utf-8'))
    
    # Save encrypted data
    with open(NEW_FILE, 'wb') as f:
        f.write(encrypted_data)
    
    print("✅ Data encrypted and saved!")

except Exception as e:
    print(f"\n❌ Error encrypting data: {e}")
    print(f"   Your backup is safe: {BACKUP_FILE}")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Step 7: Verify encrypted data can be decrypted
print("\n🔍 Verifying encrypted data...")

try:
    with open(NEW_FILE, 'rb') as f:
        encrypted_test = f.read()
    
    decrypted_test = fernet.decrypt(encrypted_test)
    verified_data = json.loads(decrypted_test.decode('utf-8'))
    
    print("✅ Verification successful!")
    print(f"   Expenses: {len(verified_data.get('expenses', []))}")
    print(f"   Income: {len(verified_data.get('income', []))}")
    print(f"   Budgets: {len(verified_data.get('budgets', {}))}")

except Exception as e:
    print(f"\n❌ Verification failed: {e}")
    print(f"   Your backup is safe: {BACKUP_FILE}")
    input("\nPress Enter to exit...")
    sys.exit(1)

# Success!
print("\n" + "="*60)
print("🎉 MIGRATION COMPLETE!")
print("="*60)
print("\n✅ Your data has been successfully encrypted!")
print(f"✅ Backup saved as: {BACKUP_FILE}")
print(f"✅ Encrypted data saved as: {NEW_FILE}")
print(f"✅ Master password saved in: {MASTER_FILE}")
print("\n📝 IMPORTANT:")
print("   • Keep your master password safe!")
print("   • Don't delete the backup until you verify everything works")
print("   • Your expense tracker will now use the encrypted data")
print("\n🔐 Next steps:")
print("   1. Run your expense tracker: python expense_tracker.py")
print("   2. Enter your master password")
print("   3. Verify all your data is there")
print("   4. If everything works, you can delete the backup")
print("\n" + "="*60)

input("\nPress Enter to exit...")
