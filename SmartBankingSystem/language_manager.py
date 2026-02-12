# -*- coding: utf-8 -*-
# language_manager.py
import json
import os

class LanguageManager:
    def __init__(self, lang_code="ar"):
        self.languages = {}
        self.current_lang = lang_code
        self.load_all_languages()
    
    def load_all_languages(self):
        """تحميل جميع ملفات اللغة"""
        lang_dir = "data/languages"
        os.makedirs(lang_dir, exist_ok=True)
        
        # إنشاء ملفات اللغة الافتراضية إذا لم تكن موجودة
        self.create_default_language_files(lang_dir)
        
        # تحميل جميع اللغات
        for filename in os.listdir(lang_dir):
            if filename.endswith('.json'):
                lang_code = filename.replace('.json', '')
                file_path = os.path.join(lang_dir, filename)
                try:
                    with open(file_path, "r", encoding="utf-8") as f:
                        self.languages[lang_code] = json.load(f)
                except Exception as e:
                    print(f"❌ خطأ في تحميل اللغة {lang_code}: {e}")
    
    def create_default_language_files(self, lang_dir):
        """إنشاء ملفات اللغة الافتراضية"""
        
        # اللغة العربية
        arabic_translations = {
            "system": {
                "title": "🏦 النظام البنكي الذكي",
                "welcome": "مرحباً بكم في النظام البنكي الذكي",
                "subtitle": "آمن • سريع • موثوق",
                "features_title": "✨ مميزات النظام",
                "exit": "🚪 خروج من النظام",
                "goodbye": "👋 مع السلامة وأتمنى لكم يومًا سعيدًا!",
                "thank_you": "شكراً لاستخدامكم النظام البنكي الذكي!",
                "status": "🖥️  حالة النظام",
                "ready": "✅ جاهز",
                "missing": "❌ مفقود"
            },
            "menu": {
                "main": "📋 القائمة الرئيسية",
                "login": "1. 🔐 تسجيل الدخول لحسابك",
                "info": "2. ℹ️  معلومات النظام",
                "language": "3. 🌍 تغيير اللغة",
                "choose": "👉 اختر الخيار",
                "invalid": "❌ خيار غير صحيح",
                "back": "🔙 رجوع"
            },
            "auth": {
                "title": "🔐 تسجيل الدخول - النظام البنكي الذكي",
                "username": "👤 اسم المستخدم: ",
                "password": "🔑 كلمة المرور: ",
                "success": "✅ تم تسجيل الدخول بنجاح!",
                "failed": "❌ اسم المستخدم أو كلمة المرور غير صحيحة",
                "welcome": "مرحباً",
                "role": "الدور",
                "member_since": "عضو منذ",
                "required": "❌ اسم المستخدم وكلمة المرور مطلوبان"
            },
            "banking": {
                "welcome": "🏦 مرحباً",
                "select_operation": "اختر العملية بالرقم:",
                "deposit": "💰 إيداع أموال",
                "withdraw": "💸 سحب أموال",
                "transfer": "🔄 تحويل أموال",
                "view_balance": "📊 عرض الرصيد",
                "currency_exchange": "💱 صرف العملات",
                "account_statement": "📄 كشف حساب",
                "daily_report": "📊 التقرير اليومي",
                "logout": "👋 تسجيل الخروج",
                "manage_users": "👤 إدارة المستخدمين",
                "edit_rates": "💱 تعديل أسعار الصرف",
                "view_clients": "👥 عرض جميع العملاء",
                "system_log": "📋 سجل النظام",
                "change_password": "🔐 تغيير كلمة المرور"
            },
            "operations": {
                "deposit_title": "💰 عملية الإيداع",
                "withdraw_title": "💸 عملية السحب",
                "transfer_title": "🔄 عملية التحويل",
                "exchange_title": "💱 عملية الصرف",
                "enter_account": "أدخل رقم الحساب: ",
                "enter_amount": "أدخل المبلغ: ",
                "from_account": "أدخل رقم الحساب المرسل: ",
                "to_account": "أدخل رقم الحساب المستلم: ",
                "select_currency": "اختر العملة: ",
                "days": "عدد الأيام: ",
                "current_balance": "الرصيد الحالي: ",
                "new_balance": "الرصيد الجديد: ",
                "available": "المتاح: "
            },
            "messages": {
                "success": "✅ تمت العملية بنجاح",
                "error": "❌ خطأ",
                "amount_zero": "❌ المبلغ يجب أن يكون أكبر من صفر",
                "insufficient": "❌ الرصيد غير كافي",
                "account_not_found": "❌ الحساب غير موجود",
                "invalid_number": "❌ أدخل رقماً صحيحاً",
                "confirm": "هل أنت متأكد؟",
                "cancelled": "تم الإلغاء",
                "limit_exceeded": "❌ تجاوز الحد المسموح",
                "max_deposit": "الحد الأقصى للإيداع: ",
                "max_withdraw": "الحد الأقصى للسحب: ",
                "max_transfer": "الحد الأقصى للتحويل: "
            },
            "fields": {
                "account": "الحساب",
                "name": "الاسم",
                "balance": "الرصيد",
                "amount": "المبلغ",
                "currency": "العملة",
                "date": "التاريخ",
                "time": "الوقت",
                "description": "الوصف",
                "status": "الحالة",
                "type": "النوع",
                "from": "من",
                "to": "إلى"
            },
            "reports": {
                "statement": "📄 كشف الحساب",
                "daily": "📊 التقرير اليومي",
                "opening_balance": "الرصيد الافتتاحي",
                "current_balance": "الرصيد الحالي",
                "total_transactions": "إجمالي المعاملات",
                "total_deposits": "إجمالي الإيداعات",
                "total_withdrawals": "إجمالي السحوبات",
                "total_transfers": "إجمالي التحويلات",
                "largest_transaction": "🏆 أكبر معاملة",
                "period": "الفترة: "
            },
            "users": {
                "management": "👤 إدارة المستخدمين",
                "add_new": "إضافة مستخدم جديد",
                "view_all": "عرض جميع المستخدمين",
                "reset_password": "إعادة تعيين كلمة المرور",
                "enter_username": "أدخل اسم المستخدم: ",
                "enter_new_password": "أدخل كلمة المرور الجديدة: ",
                "confirm_password": "تأكيد كلمة المرور: ",
                "select_role": "اختر الدور: ",
                "user_added": "✅ تمت إضافة المستخدم بنجاح",
                "password_reset": "✅ تمت إعادة تعيين كلمة المرور",
                "user_exists": "❌ اسم المستخدم موجود مسبقاً",
                "password_mismatch": "❌ كلمات المرور غير متطابقة",
                "invalid_role": "❌ دور غير صحيح"
            },
            "currencies": {
                "YER": "ريال يمني",
                "USD": "دولار أمريكي",
                "SAR": "ريال سعودي",
                "EUR": "يورو",
                "AED": "درهم إماراتي",
                "exchange_rates": "💱 أسعار الصرف الحالية",
                "last_updated": "آخر تحديث: ",
                "conversion_examples": "💡 أمثلة للتحويل:"
            },
            "roles": {
                "admin": "مسؤول",
                "teller": "كاشير",
                "client": "عميل"
            }
        }
        
        # اللغة الإنجليزية
        english_translations = {
            "system": {
                "title": "🏦 Smart Banking System",
                "welcome": "Welcome to Smart Banking System",
                "subtitle": "Secure • Fast • Reliable",
                "features_title": "✨ System Features",
                "exit": "🚪 Exit the system",
                "goodbye": "👋 Goodbye and have a great day!",
                "thank_you": "Thank you for using Smart Banking System!",
                "status": "🖥️  System Status",
                "ready": "✅ Ready",
                "missing": "❌ Missing"
            },
            "menu": {
                "main": "📋 Main Menu",
                "login": "1. 🔐 Login to your account",
                "info": "2. ℹ️  System Information",
                "language": "3. 🌍 Change Language",
                "choose": "👉 Enter your choice",
                "invalid": "❌ Invalid choice",
                "back": "🔙 Back"
            },
            "auth": {
                "title": "🔐 System Login - Smart Banking",
                "username": "👤 Username: ",
                "password": "🔑 Password: ",
                "success": "✅ Login Successful!",
                "failed": "❌ Invalid username or password",
                "welcome": "Welcome",
                "role": "Role",
                "member_since": "Member since",
                "required": "❌ Username and password are required"
            },
            "banking": {
                "welcome": "🏦 Welcome",
                "select_operation": "Select an operation by number:",
                "deposit": "💰 Deposit Money",
                "withdraw": "💸 Withdraw Money",
                "transfer": "🔄 Transfer Money",
                "view_balance": "📊 View Balance",
                "currency_exchange": "💱 Currency Exchange",
                "account_statement": "📄 Account Statement",
                "daily_report": "📊 Daily Report",
                "logout": "👋 Logout",
                "manage_users": "👤 Manage Users",
                "edit_rates": "💱 Edit Exchange Rates",
                "view_clients": "👥 View All Clients",
                "system_log": "📋 System Log",
                "change_password": "🔐 Change Password"
            },
            "operations": {
                "deposit_title": "💰 Deposit Operation",
                "withdraw_title": "💸 Withdraw Operation",
                "transfer_title": "🔄 Transfer Operation",
                "exchange_title": "💱 Exchange Operation",
                "enter_account": "Enter account number: ",
                "enter_amount": "Enter amount: ",
                "from_account": "Enter sender account number: ",
                "to_account": "Enter receiver account number: ",
                "select_currency": "Select currency: ",
                "days": "Number of days: ",
                "current_balance": "Current balance: ",
                "new_balance": "New balance: ",
                "available": "Available: "
            },
            "messages": {
                "success": "✅ Operation Successful",
                "error": "❌ Error",
                "amount_zero": "❌ Amount must be greater than zero",
                "insufficient": "❌ Insufficient balance",
                "account_not_found": "❌ Account not found",
                "invalid_number": "❌ Enter a valid number",
                "confirm": "Are you sure?",
                "cancelled": "Cancelled",
                "limit_exceeded": "❌ Limit exceeded",
                "max_deposit": "Maximum deposit: ",
                "max_withdraw": "Maximum withdrawal: ",
                "max_transfer": "Maximum transfer: "
            },
            "fields": {
                "account": "Account",
                "name": "Name",
                "balance": "Balance",
                "amount": "Amount",
                "currency": "Currency",
                "date": "Date",
                "time": "Time",
                "description": "Description",
                "status": "Status",
                "type": "Type",
                "from": "From",
                "to": "To"
            },
            "reports": {
                "statement": "📄 Account Statement",
                "daily": "📊 Daily Report",
                "opening_balance": "Opening Balance",
                "current_balance": "Current Balance",
                "total_transactions": "Total Transactions",
                "total_deposits": "Total Deposits",
                "total_withdrawals": "Total Withdrawals",
                "total_transfers": "Total Transfers",
                "largest_transaction": "🏆 Largest Transaction",
                "period": "Period: "
            },
            "users": {
                "management": "👤 User Management",
                "add_new": "Add New User",
                "view_all": "View All Users",
                "reset_password": "Reset Password",
                "enter_username": "Enter username: ",
                "enter_new_password": "Enter new password: ",
                "confirm_password": "Confirm password: ",
                "select_role": "Select role: ",
                "user_added": "✅ User added successfully",
                "password_reset": "✅ Password reset successfully",
                "user_exists": "❌ Username already exists",
                "password_mismatch": "❌ Passwords don't match",
                "invalid_role": "❌ Invalid role"
            },
            "currencies": {
                "YER": "Yemeni Rial",
                "USD": "US Dollar",
                "SAR": "Saudi Riyal",
                "EUR": "Euro",
                "AED": "UAE Dirham",
                "exchange_rates": "💱 Current Exchange Rates",
                "last_updated": "Last updated: ",
                "conversion_examples": "💡 Conversion Examples:"
            },
            "roles": {
                "admin": "Admin",
                "teller": "Teller",
                "client": "Client"
            }
        }
        
        # حفظ ملفات اللغة
        arabic_file = os.path.join(lang_dir, "arabic.json")
        english_file = os.path.join(lang_dir, "english.json")
        
        if not os.path.exists(arabic_file):
            with open(arabic_file, "w", encoding="utf-8") as f:
                json.dump(arabic_translations, f, ensure_ascii=False, indent=2)
        
        if not os.path.exists(english_file):
            with open(english_file, "w", encoding="utf-8") as f:
                json.dump(english_translations, f, ensure_ascii=False, indent=2)
    
    def t(self, category, key, lang=None):
        """ترجمة مفتاح من فئة معينة"""
        if lang is None:
            lang = self.current_lang
        
        if lang in self.languages:
            if category in self.languages[lang] and key in self.languages[lang][category]:
                return self.languages[lang][category][key]
        
        # محاولة اللغة الإنجليزية كاحتياطي
        if lang != "english" and "english" in self.languages:
            if category in self.languages["english"] and key in self.languages["english"][category]:
                return self.languages["english"][category][key]
        
        # إذا فشل كل شيء، إرجاع المفتاح
        return f"{category}.{key}"
    
    def set_language(self, lang_code):
        """تغيير اللغة"""
        # تحويل الرمز إلى اسم الملف
        lang_map = {
            "ar": "arabic",
            "en": "english"
        }
        
        if lang_code in lang_map and lang_map[lang_code] in self.languages:
            self.current_lang = lang_map[lang_code]
            return True
        return False
    
    def get_current_lang_code(self):
        """الحصول على رمز اللغة الحالي"""
        if self.current_lang == "arabic":
            return "ar"
        elif self.current_lang == "english":
            return "en"
        return "ar"
    
    def display_language_selector(self):
        """عرض محدد اللغة"""
        print("\n" + "="*60)
        print("🌍 Language Selector / محدد اللغة")
        print("="*60)
        print("Please select your language / الرجاء اختيار لغتك:")
        print("-" * 60)
        print("1. 🇸🇦 العربية (Arabic)")
        print("2. 🇺🇸 English (الإنجليزية)")
        print("="*60)
        
        while True:
            choice = input("👉 Enter choice (1-2) / أدخل الخيار (1-2): ").strip()
            
            if choice == "1":
                self.set_language("ar")
                print("✅ تم اختيار اللغة العربية / Arabic language selected")
                return "ar"
            elif choice == "2":
                self.set_language("en")
                print("✅ English language selected / تم اختيار اللغة الإنجليزية")
                return "en"
            else:
                print("❌ Invalid choice / خيار غير صحيح")

# إنشاء نسخة عامة للاستخدام
lang_manager = LanguageManager()

# دالة مساعدة للترجمة السريعة
def trans(category, key, lang=None):
    """ترجمة سريعة"""
    return lang_manager.t(category, key, lang)

# دالة للاستخدام في input
def input_trans(category, key, lang=None):
    """input مع ترجمة"""
    return input(trans(category, key, lang))