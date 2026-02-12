# -*- coding: utf-8 -*-
from auth import login, create_default_users, encrypt_existing_data
from banking import banking_menu
from language_manager import lang_manager, trans, input_trans
import os

def display_welcome():
    """عرض شاشة الترحيب"""
    welcome_ar = """
    ╔══════════════════════════════════════════════╗
    ║         🏦 النظام البنكي الذكي               ║
    ║           آمن • سريع • موثوق                 ║
    ║                                              ║
    ║   🔒 أمان مشفر                               ║
    ║   💰 دعم متعدد العملات                       ║
    ║   📊 معاملات فورية                           ║
    ║   👥 تحكم بالصلاحيات                         ║
    ╚══════════════════════════════════════════════╝
    """
    
    welcome_en = """
    ╔══════════════════════════════════════════════╗
    ║         🏦 SMART BANKING SYSTEM             ║
    ║           Secure • Fast • Reliable          ║
    ║                                              ║
    ║   🔒 Encrypted Security                      ║
    ║   💰 Multi-Currency Support                 ║
    ║   📊 Real-time Transactions                  ║
    ║   👥 Role-Based Access Control              ║
    ╚══════════════════════════════════════════════╝
    """
    
    if lang_manager.get_current_lang_code() == "ar":
        print(welcome_ar)
    else:
        print(welcome_en)

def display_features():
    """عرض مميزات النظام"""
    if lang_manager.get_current_lang_code() == "ar":
        features = f"""
    {trans('system', 'features_title')}:
    • 🔐  تسجيل دخول آمن بكلمات مرور مشفرة
    • 💰  إيداع، سحب، وتحويل الأموال
    • 💱  صرف عملات متعدد
    • 📊  تسجيل المعاملات الفوري
    • 📄  كشوف الحسابات
    • 👥  صلاحيات حسب الدور ({trans('roles', 'admin')}, {trans('roles', 'teller')}, {trans('roles', 'client')})
    • 📈  تقارير يومية وإحصائيات
    • 🔒  نسخ احتياطي تلقائي
    """
    else:
        features = f"""
    {trans('system', 'features_title')}:
    • 🔐  Secure login with encrypted passwords
    • 💰  Deposit, withdraw, and transfer money
    • 💱  Multi-currency exchange
    • 📊  Real-time transaction logging
    • 📄  Account statements
    • 👥  Role-based access ({trans('roles', 'admin')}, {trans('roles', 'teller')}, {trans('roles', 'client')})
    • 📈  Daily reports and analytics
    • 🔒  Automatic backups
    """
    
    print(features)

def display_login_info():
    """عرض معلومات تسجيل الدخول الافتراضية"""
    print("\n" + "="*50)
    
    if lang_manager.get_current_lang_code() == "ar":
        print("👤 بيانات الدخول الافتراضية")
        print("="*50)
        print("حساب المسؤول:")
        print("  اسم المستخدم: admin")
        print("  كلمة المرور: admin123")
        print("\nحسابات الكاشير:")
        print("  اسم المستخدم: teller1 / teller2")
        print("  كلمة المرور: teller123 / teller456")
        print("\nحسابات العملاء:")
        print("  اسم المستخدم: client1 / client2")
        print("  كلمة المرور: client123 / client456")
    else:
        print("👤 DEFAULT LOGIN CREDENTIALS")
        print("="*50)
        print("Admin Account:")
        print("  Username: admin")
        print("  Password: admin123")
        print("\nTeller Accounts:")
        print("  Username: teller1 / teller2")
        print("  Password: teller123 / teller456")
        print("\nClient Accounts:")
        print("  Username: client1 / client2")
        print("  Password: client123 / client456")
    
    print("="*50)
    
    if lang_manager.get_current_lang_code() == "ar":
        print("⚠️  غير كلمات المرور بعد أول دخول!")
    else:
        print("⚠️  Change passwords after first login!")
    
    print("="*50)

def check_system_status():
    """فحص حالة النظام"""
    print("\n" + "="*50)
    print(trans('system', 'status'))
    print("="*50)
    
    files_to_check = {
        "data/users.txt": trans('auth', 'title'),
        "data/clients.txt": trans('banking', 'view_clients'),
        "data/exchange_rates.txt": trans('currencies', 'exchange_rates'),
        "data/transactions.txt": trans('reports', 'statement'),
        "data/logs/activity.log": trans('banking', 'system_log')
    }
    
    for file_path, description in files_to_check.items():
        if os.path.exists(file_path):
            print(f"{trans('system', 'ready')}: {description}")
        else:
            print(f"{trans('system', 'missing')}: {description}")
    
    # عدد العملاء
    try:
        if os.path.exists("data/clients.txt"):
            with open("data/clients.txt", "r", encoding="utf-8") as f:
                clients = len([line for line in f if line.strip()])
            print(f"👥 {trans('banking', 'view_clients')}: {clients}")
    except:
        pass
    
    print("="*50)

def main():
    """الدالة الرئيسية"""
    # اختيار اللغة أولاً
    lang_manager.display_language_selector()
    
    display_welcome()
    display_features()
    
    # فحص النظام
    print(f"\n🔍 {trans('system', 'status')}...")
    create_default_users()
    encrypt_existing_data()
    
    print(f"\n✅ {trans('messages', 'success')}")
    print(f"✅ {trans('system', 'ready')}")
    
    print("\n" + "="*50)
    print(trans('system', 'welcome'))
    print("="*50)
    
    while True:
        print(f"\n{trans('menu', 'main')}")
        print(f"1. {trans('menu', 'login')}")
        print(f"2. ℹ️  {trans('menu', 'info')}")
        print(f"3. 🌍 {trans('menu', 'language')}")
        print(f"4. 🖥️  {trans('system', 'status')}")
        print(f"5. 🚪 {trans('system', 'exit')}")
        print("-" * 40)

        choice = input(f"{trans('menu', 'choose')}: ").strip()

        if choice == "1":
            user = login()
            if user:
                banking_menu(user)
        
        elif choice == "2":
            display_login_info()
        
        elif choice == "3":
            lang_manager.display_language_selector()
            display_welcome()
        
        elif choice == "4":
            check_system_status()
        
        elif choice == "5":
            print("\n" + "="*50)
            print(trans('system', 'thank_you'))
            print(trans('system', 'goodbye'))
            print("="*50)
            break
        
        else:
            print(trans('menu', 'invalid'))

if __name__ == "__main__":
    main()