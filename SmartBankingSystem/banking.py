# -*- coding: utf-8 -*-
import os
from exchange import load_exchange_rates, convert_currency, display_exchange_rates
from transactions_manager import TransactionManager
from language_manager import lang_manager, trans, input_trans
from auth import change_password, hash_password

# ==================== وظائف مساعدة ====================
def load_clients():
    """قراءة العملاء من الملف"""
    clients = []
    if os.path.exists("data/clients.txt"):
        with open("data/clients.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
            for line in lines:
                line = line.strip()
                if line:
                    acc, name, balance, currency = line.split(",")
                    clients.append({"account": acc, "name": name, "balance": float(balance), "currency": currency})
    return clients

def save_clients(clients):
    """حفظ العملاء في الملف"""
    with open("data/clients.txt", "w", encoding="utf-8") as f:
        for c in clients:
            f.write(f"{c['account']},{c['name']},{c['balance']},{c['currency']}\n")

def find_client(clients, account):
    """البحث عن العميل"""
    for c in clients:
        if c["account"] == account:
            return c
    return None

# ==================== العمليات البنكية ====================
def deposit(clients):
    """الإيداع"""
    print("\n" + "="*40)
    print(trans('operations', 'deposit_title'))
    print("="*40)
    
    account = input_trans('operations', 'enter_account')
    client = find_client(clients, account)
    
    if client:
        try:
            amount = float(input_trans('operations', 'enter_amount'))
            
            if amount <= 0:
                print(trans('messages', 'amount_zero'))
                return
            
            max_deposit = 1000000
            if amount > max_deposit:
                print(f"{trans('messages', 'limit_exceeded')}")
                print(f"{trans('messages', 'max_deposit')}{max_deposit:,.2f}")
                return
            
            # تسجيل المعاملة
            tm = TransactionManager()
            
            if lang_manager.get_current_lang_code() == "ar":
                desc = "إيداع نقدي"
            else:
                desc = "Cash deposit"
            
            tm.log_transaction(
                transaction_type="DEPOSIT",
                from_account="CASH",
                to_account=account,
                amount=amount,
                currency=client['currency'],
                description=desc,
                teller="SYSTEM"
            )
            
            # تحديث الرصيد
            client["balance"] += amount
            save_clients(clients)
            
            print(f"\n{trans('messages', 'success')}!")
            print(f"{trans('fields', 'account')}: {account}")
            print(f"{trans('fields', 'amount')}: {amount:,.2f} {client['currency']}")
            print(f"{trans('operations', 'new_balance')}{client['balance']:,.2f} {client['currency']}")
            
        except ValueError:
            print(trans('messages', 'invalid_number'))
    else:
        print(trans('messages', 'account_not_found'))

def withdraw(clients):
    """السحب"""
    print("\n" + "="*40)
    print(trans('operations', 'withdraw_title'))
    print("="*40)
    
    account = input_trans('operations', 'enter_account')
    client = find_client(clients, account)
    
    if client:
        try:
            amount = float(input_trans('operations', 'enter_amount'))
            
            if amount <= 0:
                print(trans('messages', 'amount_zero'))
                return
            
            max_withdraw = 5000
            if amount > max_withdraw:
                print(f"{trans('messages', 'limit_exceeded')}")
                print(f"{trans('messages', 'max_withdraw')}{max_withdraw:,.2f}")
                return
            
            if amount > client["balance"]:
                print(trans('messages', 'insufficient'))
                print(f"{trans('operations', 'available')}{client['balance']:,.2f} {client['currency']}")
                return
            
            confirm_msg = f"{trans('messages', 'confirm')} {amount:,.2f} {client['currency']}?"
            if lang_manager.get_current_lang_code() == "ar":
                confirm_msg = f"{trans('messages', 'confirm')} {amount:,.2f} {client['currency']}؟"
            
            confirm = input(f"{confirm_msg} (yes/no): ")
            if confirm.lower() != "yes":
                print(trans('messages', 'cancelled'))
                return
            
            # تسجيل المعاملة
            tm = TransactionManager()
            
            if lang_manager.get_current_lang_code() == "ar":
                desc = "سحب نقدي"
            else:
                desc = "Cash withdrawal"
            
            tm.log_transaction(
                transaction_type="WITHDRAW",
                from_account=account,
                to_account="CASH",
                amount=amount,
                currency=client['currency'],
                description=desc,
                teller="SYSTEM"
            )
            
            # تحديث الرصيد
            client["balance"] -= amount
            save_clients(clients)
            
            print(f"\n{trans('messages', 'success')}!")
            print(f"{trans('fields', 'account')}: {account}")
            print(f"{trans('fields', 'amount')}: {amount:,.2f} {client['currency']}")
            print(f"{trans('operations', 'new_balance')}{client['balance']:,.2f} {client['currency']}")
            
        except ValueError:
            print(trans('messages', 'invalid_number'))
    else:
        print(trans('messages', 'account_not_found'))

def transfer(clients):
    """التحويل"""
    print("\n" + "="*40)
    print(trans('operations', 'transfer_title'))
    print("="*40)
    
    from_acc = input_trans('operations', 'from_account')
    to_acc = input_trans('operations', 'to_account')
    
    from_client = find_client(clients, from_acc)
    to_client = find_client(clients, to_acc)
    
    if from_client and to_client:
        try:
            amount = float(input_trans('operations', 'enter_amount'))
            
            if amount <= 0:
                print(trans('messages', 'amount_zero'))
                return
            
            max_transfer = 10000
            if amount > max_transfer:
                print(f"{trans('messages', 'limit_exceeded')}")
                print(f"{trans('messages', 'max_transfer')}{max_transfer:,.2f}")
                return
            
            if amount > from_client["balance"]:
                print(trans('messages', 'insufficient'))
                print(f"{trans('operations', 'available')}{from_client['balance']:,.2f} {from_client['currency']}")
                return
            
            print(f"\n⚠️  {trans('messages', 'confirm')}")
            print(f"   {trans('fields', 'from')}: {from_acc} ({from_client['name']})")
            print(f"   {trans('fields', 'to')}: {to_acc} ({to_client['name']})")
            print(f"   {trans('fields', 'amount')}: {amount:,.2f} {from_client['currency']}")
            
            confirm = input(f"\n{trans('messages', 'confirm')} (yes/no): ")
            if confirm.lower() != "yes":
                print(trans('messages', 'cancelled'))
                return
            
            # تسجيل المعاملة
            tm = TransactionManager()
            
            if lang_manager.get_current_lang_code() == "ar":
                desc = f"تحويل إلى {to_acc}"
            else:
                desc = f"Transfer to {to_acc}"
            
            tm.log_transaction(
                transaction_type="TRANSFER",
                from_account=from_acc,
                to_account=to_acc,
                amount=amount,
                currency=from_client['currency'],
                description=desc,
                teller="SYSTEM"
            )
            
            # تحديث الأرصدة
            from_client["balance"] -= amount
            to_client["balance"] += amount
            save_clients(clients)
            
            print(f"\n{trans('messages', 'success')}!")
            print(f"{trans('operations', 'new_balance')} ({from_acc}): {from_client['balance']:,.2f} {from_client['currency']}")
            print(f"{trans('operations', 'new_balance')} ({to_acc}): {to_client['balance']:,.2f} {to_client['currency']}")
            
        except ValueError:
            print(trans('messages', 'invalid_number'))
    else:
        print(trans('messages', 'account_not_found'))

def view_balance(clients):
    """عرض الرصيد"""
    print("\n" + "="*40)
    print(trans('banking', 'view_balance'))
    print("="*40)
    
    account = input_trans('operations', 'enter_account')
    client = find_client(clients, account)
    
    if client:
        print(f"\n💰 {trans('fields', 'account')}: {account}")
        print(f"   {trans('fields', 'name')}: {client['name']}")
        print(f"   {trans('fields', 'balance')}: {client['balance']:,.2f} {client['currency']}")
        print(f"   {trans('fields', 'status')}: Active")
    else:
        print(trans('messages', 'account_not_found'))

def currency_exchange(clients):
    """تحويل العملات"""
    print("\n" + "="*40)
    print(trans('operations', 'exchange_title'))
    print("="*40)
    
    account = input_trans('operations', 'enter_account')
    client = find_client(clients, account)
    
    if client:
        rates = load_exchange_rates()
        print(f"\n💰 {trans('operations', 'current_balance')}{client['balance']:,.2f} {client['currency']}")
        
        available_currencies = list(rates.keys())
        if lang_manager.get_current_lang_code() == "ar":
            print(f"📊 {trans('currencies', 'exchange_rates')}:")
            for curr in available_currencies:
                if curr in trans.currencies:
                    print(f"   {curr} - {trans('currencies', curr)}")
                else:
                    print(f"   {curr}")
        else:
            print(f"📊 Available currencies: {', '.join(available_currencies)}")
        
        to_currency = input_trans('operations', 'select_currency').upper().strip()
        
        if to_currency not in rates:
            print(f"❌ {trans('messages', 'error')}: {to_currency} {trans('messages', 'account_not_found')}")
            return
        
        try:
            amount = float(input(f"{trans('operations', 'enter_amount')} ({client['currency']}): "))
            
            if amount <= 0:
                print(trans('messages', 'amount_zero'))
                return
            
            if amount > client["balance"]:
                print(trans('messages', 'insufficient'))
                print(f"{trans('operations', 'available')}{client['balance']:,.2f} {client['currency']}")
                return
            
            converted_amount = convert_currency(amount, client['currency'], to_currency, rates)
            
            if converted_amount is not None:
                print(f"\n💱 {trans('currencies', 'exchange_rates')}")
                rate = rates[to_currency] / rates[client['currency']]
                print(f"   1 {client['currency']} = {rate:.4f} {to_currency}")
                
                print(f"\n💰 {trans('operations', 'exchange_title')}")
                print(f"   {trans('fields', 'from')}: {amount:,.2f} {client['currency']}")
                print(f"   {trans('fields', 'to')}: {converted_amount:,.2f} {to_currency}")
                
                confirm = input(f"\n{trans('messages', 'confirm')} (yes/no): ")
                if confirm.lower() == "yes":
                    tm = TransactionManager()
                    
                    if lang_manager.get_current_lang_code() == "ar":
                        desc = f"صرف إلى {to_currency}"
                    else:
                        desc = f"Exchange to {to_currency}"
                    
                    tm.log_transaction(
                        transaction_type="EXCHANGE",
                        from_account=account,
                        to_account="EXCHANGE",
                        amount=amount,
                        currency=client['currency'],
                        description=desc,
                        teller="SYSTEM"
                    )
                    
                    print(f"\n{trans('messages', 'success')}!")
                    print(f"   {trans('fields', 'amount')}: {converted_amount:,.2f} {to_currency}")
                else:
                    print(trans('messages', 'cancelled'))
                    
        except ValueError:
            print(trans('messages', 'invalid_number'))
    else:
        print(trans('messages', 'account_not_found'))

def account_statement():
    """كشف الحساب"""
    print("\n" + "="*40)
    print(trans('reports', 'statement'))
    print("="*40)
    
    account = input_trans('operations', 'enter_account')
    days = input(f"{trans('operations', 'days')} (30): ").strip()
    
    days = int(days) if days.isdigit() else 30
    
    tm = TransactionManager()
    tm.generate_account_statement(account, days)

# ==================== إدارة المستخدمين ====================
def manage_users():
    """إدارة المستخدمين"""
    print("\n" + "="*40)
    print(trans('users', 'management'))
    print("="*40)
    
    if lang_manager.get_current_lang_code() == "ar":
        print("\n1. إضافة مستخدم جديد")
        print("2. عرض جميع المستخدمين")
        print("3. إعادة تعيين كلمة المرور")
        print("4. الرجوع للقائمة الرئيسية")
    else:
        print("\n1. Add new user")
        print("2. View all users")
        print("3. Reset password")
        print("4. Back to main menu")
    
    choice = input(f"\n{trans('menu', 'choose')}: ").strip()
    
    if choice == "1":
        add_new_user()
    elif choice == "2":
        view_all_users()
    elif choice == "3":
        reset_user_password()
    else:
        print(trans('menu', 'back'))

def add_new_user():
    """إضافة مستخدم جديد"""
    print("\n--- " + trans('users', 'add_new') + " ---")
    
    username = input_trans('users', 'enter_username')
    
    # التحقق من عدم وجود المستخدم
    if os.path.exists("data/users.txt"):
        with open("data/users.txt", "r", encoding="utf-8") as f:
            users = f.readlines()
            for line in users:
                if line.startswith(username + ","):
                    print(trans('users', 'user_exists'))
                    return
    
    password = input_trans('users', 'enter_new_password')
    confirm = input_trans('users', 'confirm_password')
    
    if password != confirm:
        print(trans('users', 'password_mismatch'))
        return
    
    if lang_manager.get_current_lang_code() == "ar":
        print(f"\n{trans('users', 'select_role')}: admin, teller, client")
    else:
        print(f"\n{trans('users', 'select_role')}: admin, teller, client")
    
    role = input(f"{trans('users', 'select_role')}: ").strip().lower()
    
    if role not in ["admin", "teller", "client"]:
        print(trans('users', 'invalid_role'))
        return
    
    # تشفير كلمة المرور
    hashed_pw = hash_password(password)
    
    # إضافة المستخدم
    from datetime import datetime
    with open("data/users.txt", "a", encoding="utf-8") as f:
        f.write(f"{username},{hashed_pw},{role},{datetime.now().strftime('%Y-%m-%d')}\n")
    
    print(trans('users', 'user_added'))
    
    # تسجيل النشاط
    from auth import log_activity
    log_activity("USER_ADDED", "SYSTEM", f"Added user {username} as {role}")

def view_all_users():
    """عرض جميع المستخدمين"""
    print("\n" + "="*60)
    print(trans('users', 'view_all'))
    print("="*60)
    
    if os.path.exists("data/users.txt"):
        with open("data/users.txt", "r", encoding="utf-8") as f:
            users = f.readlines()
        
        print(f"\n{trans('fields', 'name'):15} {trans('auth', 'role'):10} {trans('auth', 'member_since'):12}")
        print("-"*40)
        
        for line in users:
            line = line.strip()
            if line:
                parts = line.split(",")
                if len(parts) >= 3:
                    username = parts[0]
                    role = parts[2]
                    role_display = trans('roles', role) if role in ['admin', 'teller', 'client'] else role
                    join_date = parts[3] if len(parts) > 3 else trans('auth', 'member_since')
                    print(f"{username:15} {role_display:10} {join_date:12}")
        
        print(f"\n📊 {trans('reports', 'total_transactions').replace('المعاملات', 'المستخدمين').replace('Transactions', 'Users')}: {len(users)}")
    else:
        print(trans('messages', 'account_not_found'))

def reset_user_password():
    """إعادة تعيين كلمة مرور"""
    print("\n--- " + trans('users', 'reset_password') + " ---")
    
    username = input_trans('users', 'enter_username')
    
    if os.path.exists("data/users.txt"):
        with open("data/users.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        found = False
        updated_lines = []
        
        for line in lines:
            line = line.strip()
            if line:
                parts = line.split(",")
                if len(parts) >= 3 and parts[0] == username:
                    new_password = "Password123"
                    hashed_pw = hash_password(new_password)
                    
                    if len(parts) == 3:
                        updated_lines.append(f"{parts[0]},{hashed_pw},{parts[2]}")
                    else:
                        updated_lines.append(f"{parts[0]},{hashed_pw},{parts[2]},{parts[3]}")
                    
                    found = True
                    print(trans('users', 'password_reset'))
                    print(f"   {trans('auth', 'password')}: {new_password}")
                    
                    if lang_manager.get_current_lang_code() == "ar":
                        print("   يجب على المستخدم تغيير كلمة المرور عند أول دخول")
                    else:
                        print("   User must change password on first login")
                else:
                    updated_lines.append(line)
        
        if found:
            with open("data/users.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(updated_lines))
            
            from auth import log_activity
            log_activity("PASSWORD_RESET", "SYSTEM", f"Reset password for {username}")
        else:
            print(trans('messages', 'account_not_found'))
    else:
        print(trans('messages', 'account_not_found'))

# ==================== وظائف إضافية ====================
def view_system_log():
    """عرض سجل النظام"""
    log_file = "data/logs/activity.log"
    
    if os.path.exists(log_file):
        print("\n" + "="*60)
        print(trans('banking', 'system_log'))
        print("="*60)
        
        with open(log_file, "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        # عرض آخر 20 سجل
        for line in lines[-20:]:
            parts = line.strip().split(",")
            if len(parts) >= 4:
                print(f"{parts[0]} | {parts[1]:15} | {parts[2]:10} | {parts[3]}")
        
        print(f"\n📊 {trans('reports', 'total_transactions')}: {len(lines)}")
    else:
        print(trans('messages', 'account_not_found'))

def change_client_password(username):
    """تغيير كلمة مرور العميل"""
    print("\n" + "="*40)
    print(trans('banking', 'change_password'))
    print("="*40)
    
    old_pass = input(f"{trans('auth', 'password')} ({trans('messages', 'confirm').replace('؟', '').replace('?', '')}): ")
    new_pass = input_trans('users', 'enter_new_password')
    confirm = input_trans('users', 'confirm_password')
    
    if new_pass != confirm:
        print(trans('users', 'password_mismatch'))
        return
    
    if len(new_pass) < 6:
        if lang_manager.get_current_lang_code() == "ar":
            print("❌ كلمة المرور يجب أن تكون 6 أحرف على الأقل")
        else:
            print("❌ Password must be at least 6 characters")
        return
    
    if change_password(username, old_pass, new_pass):
        print(trans('messages', 'success'))
    else:
        print(trans('messages', 'error'))

# ==================== القائمة الرئيسية ====================
def banking_menu(user):
    """القائمة الرئيسية للعمليات البنكية"""
    clients = load_clients()
    tm = TransactionManager()
    
    while True:
        print("\n" + "="*50)
        
        if lang_manager.get_current_lang_code() == "ar":
            print(f"🏦 {trans('banking', 'welcome')} {user['username'].title()} ({trans('roles', user['role'])})")
        else:
            print(f"🏦 {trans('banking', 'welcome')} {user['username'].title()} ({user['role'].upper()})")
        
        print("="*50)
        print(trans('banking', 'select_operation') + "\n")

        if user["role"] == "admin":
            if lang_manager.get_current_lang_code() == "ar":
                print("1 = " + trans('banking', 'manage_users') + "       → إضافة، عرض، أو إعادة تعيين المستخدمين")
                print("2 = " + trans('banking', 'edit_rates') + "     → تعديل أسعار صرف العملات")
                print("3 = " + trans('banking', 'view_clients') + "      → عرض جميع حسابات العملاء")
                print("4 = " + trans('banking', 'daily_report') + "         → عرض معاملات اليوم")
                print("5 = " + trans('banking', 'system_log') + "            → عرض نشاط النظام")
                print("6 = " + trans('banking', 'logout') + "          → العودة للقائمة الرئيسية")
            else:
                print("1 = " + trans('banking', 'manage_users') + "       → Add, view, or reset users")
                print("2 = " + trans('banking', 'edit_rates') + " → Modify currency exchange rates")
                print("3 = " + trans('banking', 'view_clients') + "   → View all client accounts")
                print("4 = " + trans('banking', 'daily_report') + "       → View today's transactions")
                print("5 = " + trans('banking', 'system_log') + "         → View system activity log")
                print("6 = " + trans('banking', 'logout') + "             → Exit to main menu")

            choice = input(f"\n{trans('menu', 'choose')}: ").strip()

            if choice == "1":
                manage_users()
            elif choice == "2":
                print(trans('banking', 'edit_rates') + " (" + ("قريباً" if lang_manager.get_current_lang_code() == "ar" else "coming soon") + ")")
            elif choice == "3":
                print("\n" + "="*50)
                print(trans('banking', 'view_clients'))
                print("="*50)
                for client in clients:
                    print(f"\n{trans('fields', 'account')}: {client['account']}")
                    print(f"{trans('fields', 'name')}: {client['name']}")
                    print(f"{trans('fields', 'balance')}: {client['balance']:,.2f} {client['currency']}")
                print("="*50)
            elif choice == "4":
                tm.display_daily_report()
            elif choice == "5":
                view_system_log()
            elif choice == "6":
                if lang_manager.get_current_lang_code() == "ar":
                    print("👋 جاري تسجيل الخروج...")
                else:
                    print("👋 Logging out...")
                break
            else:
                print(trans('menu', 'invalid'))

        elif user["role"] == "teller":
            if lang_manager.get_current_lang_code() == "ar":
                print("1 = " + trans('banking', 'deposit') + "           → إضافة أموال لحساب")
                print("2 = " + trans('banking', 'withdraw') + "          → سحب أموال من حساب")
                print("3 = " + trans('banking', 'transfer') + "          → تحويل أموال لحساب آخر")
                print("4 = " + trans('banking', 'view_balance') + "      → عرض رصيد حساب")
                print("5 = " + trans('banking', 'currency_exchange') + " → تحويل بين العملات")
                print("6 = " + trans('banking', 'account_statement') + " → عرض سجل المعاملات")
                print("7 = " + trans('banking', 'daily_report') + "      → عرض تقرير اليوم")
                print("8 = " + trans('banking', 'logout') + "            → العودة للقائمة الرئيسية")
            else:
                print("1 = " + trans('banking', 'deposit') + "           → Add money to an account")
                print("2 = " + trans('banking', 'withdraw') + "          → Take money from an account")
                print("3 = " + trans('banking', 'transfer') + "          → Transfer money to another account")
                print("4 = " + trans('banking', 'view_balance') + "      → Check account balance")
                print("5 = " + trans('banking', 'currency_exchange') + " → Convert money to another currency")
                print("6 = " + trans('banking', 'account_statement') + " → View transaction history")
                print("7 = " + trans('banking', 'daily_report') + "      → View today's transactions")
                print("8 = " + trans('banking', 'logout') + "            → Exit to main menu")

            choice = input(f"\n{trans('menu', 'choose')}: ").strip()

            if choice == "1":
                deposit(clients)
            elif choice == "2":
                withdraw(clients)
            elif choice == "3":
                transfer(clients)
            elif choice == "4":
                view_balance(clients)
            elif choice == "5":
                currency_exchange(clients)
            elif choice == "6":
                account_statement()
            elif choice == "7":
                tm.display_daily_report()
            elif choice == "8":
                if lang_manager.get_current_lang_code() == "ar":
                    print("👋 جاري تسجيل الخروج...")
                else:
                    print("👋 Logging out...")
                break
            else:
                print(trans('menu', 'invalid'))

        elif user["role"] == "client":
            if lang_manager.get_current_lang_code() == "ar":
                print("1 = " + trans('banking', 'view_balance') + "      → عرض رصيد حسابك")
                print("2 = " + trans('banking', 'account_statement') + " → عرض سجل معاملاتك")
                print("3 = " + trans('banking', 'change_password') + "   → تغيير كلمة المرور")
                print("4 = " + trans('banking', 'logout') + "            → العودة للقائمة الرئيسية")
            else:
                print("1 = " + trans('banking', 'view_balance') + "      → Check your account balance")
                print("2 = " + trans('banking', 'account_statement') + " → View your transaction history")
                print("3 = " + trans('banking', 'change_password') + "   → Change your login password")
                print("4 = " + trans('banking', 'logout') + "            → Exit to main menu")

            choice = input(f"\n{trans('menu', 'choose')}: ").strip()

            account = user["username"]
            client = find_client(clients, account)
            
            if choice == "1":
                if client:
                    print(f"\n💰 {trans('reports', 'statement')}")
                    print(f"   {trans('fields', 'account')}: {account}")
                    print(f"   {trans('fields', 'name')}: {client['name']}")
                    print(f"   {trans('fields', 'balance')}: {client['balance']:,.2f} {client['currency']}")
                else:
                    print(trans('messages', 'account_not_found'))
            elif choice == "2":
                tm.generate_account_statement(account, 30)
            elif choice == "3":
                change_client_password(user["username"])
            elif choice == "4":
                if lang_manager.get_current_lang_code() == "ar":
                    print("👋 جاري تسجيل الخروج...")
                else:
                    print("👋 Logging out...")
                break
            else:
                print(trans('menu', 'invalid'))

if __name__ == "__main__":
    # اختبار النظام
    if lang_manager.get_current_lang_code() == "ar":
        print("✅ نظام البنك جاهز!")
    else:
        print("✅ Banking module ready!")
    
    clients = load_clients()
    if lang_manager.get_current_lang_code() == "ar":
        print(f"تم تحميل {len(clients)} عميل")
    else:
        print(f"Loaded {len(clients)} clients")