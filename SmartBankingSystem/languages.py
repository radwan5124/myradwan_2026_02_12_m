# -*- coding: utf-8 -*-
# languages.py
import json
import os

class LanguageManager:
    def __init__(self):
        self.languages = {}
        self.current_lang = "ar"  # اللغة الافتراضية: العربية
        self.load_languages()
    
    def load_languages(self):
        """تحميل ملفات اللغة"""
        try:
            # اللغة العربية
            arabic_translations = {
                # نظام المصادقة
                "login_title": "🔐 تسجيل الدخول - النظام البنكي الذكي",
                "username": "👤 اسم المستخدم: ",
                "password": "🔑 كلمة المرور: ",
                "login_success": "✅ تم تسجيل الدخول بنجاح!",
                "welcome": "مرحباً",
                "role": "الدور",
                "login_failed": "❌ اسم المستخدم أو كلمة المرور غير صحيحة",
                
                # القوائم الرئيسية
                "main_menu": "📋 القائمة الرئيسية",
                "login_option": "1. 🔐 تسجيل الدخول لحسابك",
                "system_info": "2. ℹ️  معلومات النظام",
                "exit_system": "3. 🚪 خروج من النظام",
                "choose_option": "👉 اختر الخيار (1-3): ",
                "invalid_choice": "❌ خيار غير صحيح",
                
                # العمليات البنكية
                "deposit": "💰 إيداع أموال",
                "withdraw": "💸 سحب أموال",
                "transfer": "🔄 تحويل أموال",
                "view_balance": "📊 عرض الرصيد",
                "currency_exchange": "💱 صرف العملات",
                "account_statement": "📄 كشف حساب",
                "daily_report": "📊 التقرير اليومي",
                "logout": "👋 تسجيل الخروج",
                
                # رسائل الأخطاء
                "amount_required": "❌ المبلغ يجب أن يكون أكبر من صفر",
                "insufficient_balance": "❌ الرصيد غير كافي",
                "account_not_found": "❌ الحساب غير موجود",
                "invalid_number": "❌ أدخل رقماً صحيحاً",
                
                # رسائل النجاح
                "success": "✅ تمت العملية بنجاح",
                "transaction_logged": "✅ تم تسجيل المعاملة",
                "balance_updated": "✅ تم تحديث الرصيد",
                
                # العناوين
                "smart_banking": "🏦 النظام البنكي الذكي",
                "secure_fast_reliable": "آمن • سريع • موثوق",
                "features": "✨ مميزات النظام",
                
                # الأدوار
                "admin": "مسؤول",
                "teller": "كاشير",
                "client": "عميل",
                
                # العملات
                "yer": "ريال يمني",
                "usd": "دولار أمريكي",
                "sar": "ريال سعودي",
                "eur": "يورو",
                
                # الحقول
                "account_number": "رقم الحساب",
                "account_name": "اسم الحساب",
                "current_balance": "الرصيد الحالي",
                "amount": "المبلغ",
                "currency": "العملة",
                "date": "التاريخ",
                "time": "الوقت",
                "description": "الوصف",
                "status": "الحالة",
                
                # التقارير
                "transaction_history": "📋 سجل المعاملات",
                "opening_balance": "الرصيد الافتتاحي",
                "total_transactions": "إجمالي المعاملات",
                "daily_summary": "📊 الملخص اليومي",
                "total_deposits": "إجمالي الإيداعات",
                "total_withdrawals": "إجمالي السحوبات",
                "total_transfers": "إجمالي التحويلات",
            }
            
            # اللغة الإنجليزية
            english_translations = {
                key: key.replace("_", " ").title() for key in arabic_translations.keys()
            }
            # تعديل بعض الترجمات يدوياً
            english_translations.update({
                "login_title": "🔐 System Login - Smart Banking",
                "smart_banking": "🏦 Smart Banking System",
                "secure_fast_reliable": "Secure • Fast • Reliable",
            })
            
            self.languages = {
                "ar": arabic_translations,
                "en": english_translations
            }
            
            # حفظ اللغات في ملفات
            self.save_languages_to_files()
            
        except Exception as e:
            print(f"❌ Error loading languages: {e}")
    
    def save_languages_to_files(self):
        """حفظ الترجمات في ملفات JSON"""
        os.makedirs("data/languages", exist_ok=True)
        
        for lang_code, translations in self.languages.items():
            file_path = f"data/languages/{lang_code}.json"
            with open(file_path, "w", encoding="utf-8") as f:
                json.dump(translations, f, ensure_ascii=False, indent=2)
    
    def t(self, key, lang=None):
        """ترجمة مفتاح إلى اللغة المطلوبة"""
        if lang is None:
            lang = self.current_lang
        
        if lang in self.languages and key in self.languages[lang]:
            return self.languages[lang][key]
        elif "en" in self.languages and key in self.languages["en"]:
            return self.languages["en"][key]
        else:
            return key  # إرجاع المفتاح نفسه إذا لم توجد ترجمة
    
    def set_language(self, lang_code):
        """تغيير اللغة الحالية"""
        if lang_code in self.languages:
            self.current_lang = lang_code
            return True
        return False
    
    def get_available_languages(self):
        """الحصول على اللغات المتاحة"""
        return list(self.languages.keys())
    
    def display_language_menu(self):
        """عرض قائمة اختيار اللغة"""
        print("\n" + "="*50)
        print("🌍 اختر اللغة / Select Language")
        print("="*50)
        print("1. العربية (Arabic)")
        print("2. English")
        print("="*50)
        
        choice = input("👉 اختر / Choose (1-2): ").strip()
        
        if choice == "1":
            self.set_language("ar")
            print("✅ تم اختيار اللغة العربية")
        elif choice == "2":
            self.set_language("en")
            print("✅ English language selected")
        else:
            print("⚠️  سيتم استخدام اللغة الافتراضية (العربية)")
    
    def get_current_language_name(self):
        """الحصول على اسم اللغة الحالية"""
        names = {
            "ar": "العربية",
            "en": "English"
        }
        return names.get(self.current_lang, "Unknown")

# إنشاء كائن مدير اللغة عالمياً
lang_manager = LanguageManager()