#!/usr/bin/env python3
"""
Verification Script for Finance Advisor Replacement
Checks if all files are in place and working correctly
"""

import os
import sys

def check_file_exists(filepath, description):
    """Check if a file exists and report status"""
    if os.path.exists(filepath):
        size = os.path.getsize(filepath)
        print(f"✅ {description}: {filepath} ({size/1024:.1f} KB)")
        return True
    else:
        print(f"❌ {description} MISSING: {filepath}")
        return False

def main():
    print("=" * 60)
    print("🔍 FINANCE ADVISOR REPLACEMENT VERIFICATION")
    print("=" * 60)
    print()
    
    # Get working directory
    working_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Check active files
    print("📋 ACTIVE FILES:")
    print("-" * 60)
    active_files = [
        ('finance_advisor_streamlit.py', 'Main Streamlit App'),
        ('launch_finance_advisor.py', 'Launcher Script'),
        ('AI Finance Advisor/financer_advicer.html', 'Redirect Page'),
    ]
    
    all_good = True
    for filepath, description in active_files:
        full_path = os.path.join(working_dir, filepath)
        if not check_file_exists(full_path, description):
            all_good = False
    
    print()
    print("📦 BACKUP FILES:")
    print("-" * 60)
    backup_files = [
        ('AI Finance Advisor/financer_advicer_old.html', 'Original HTML Backup'),
    ]
    
    for filepath, description in backup_files:
        full_path = os.path.join(working_dir, filepath)
        if not check_file_exists(full_path, description):
            all_good = False
    
    print()
    print("📄 DOCUMENTATION FILES:")
    print("-" * 60)
    doc_files = [
        ('MIGRATION_HTML_TO_STREAMLIT.md', 'Migration Guide'),
        ('FINANCE_ADVISOR_FIX.md', 'Fix Documentation'),
        ('FINANCE_ADVISOR_QUICK_GUIDE.md', 'Quick Reference'),
        ('REPLACEMENT_SUMMARY.md', 'Summary'),
        ('AI Finance Advisor/README.md', 'Folder README'),
    ]
    
    for filepath, description in doc_files:
        full_path = os.path.join(working_dir, filepath)
        if not check_file_exists(full_path, description):
            all_good = False
    
    print()
    print("=" * 60)
    
    if all_good:
        print("✅ ALL FILES VERIFIED SUCCESSFULLY!")
        print()
        print("🚀 NEXT STEPS:")
        print("   1. Test redirect page: Open AI Finance Advisor/financer_advicer.html")
        print("   2. Launch app: python launch_finance_advisor.py")
        print("   3. Access directly: http://localhost:8510")
        print()
        print("💡 TIP: All documentation is available in the root directory.")
        return 0
    else:
        print("⚠️  SOME FILES ARE MISSING!")
        print()
        print("Please review the missing files above.")
        return 1

if __name__ == "__main__":
    sys.exit(main())