# -*- coding: utf-8 -*-
import os
from datetime import datetime
from language_manager import lang_manager, trans

# تحميل أسعار الصرف من الملف
def load_exchange_rates():
    """تحميل أسعار الصرف مع القيم الافتراضية"""
    rates = {}
    
    # القيم الافتراضية
    default_rates = {
        "YER": 1.0,      # الريال اليمني
        "USD": 250.0,    # الدولار الأمريكي
        "SAR": 66.0,     # الريال السعودي
        "EUR": 270.0,    # اليورو
        "AED": 68.0,     # الدرهم الإماراتي
        "QAR": 68.5,     # الريال القطري
        "KWD": 815.0,    # الدينار الكويتي
        "OMR": 650.0,    # الريال العماني
        "GBP": 320.0     # الجنيه الإسترليني
    }
    
    if os.path.exists("data/exchange_rates.txt"):
        try:
            with open("data/exchange_rates.txt", "r", encoding="utf-8") as f:
                lines = f.readlines()
                for line in lines:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        parts = line.split(",")
                        if len(parts) == 2:
                            currency, value = parts
                            rates[currency.upper()] = float(value)
            
            if "YER" not in rates:
                rates["YER"] = 1.0
                
        except Exception as e:
            print(f"⚠️ {trans('messages', 'error')}: {e}")
            rates = default_rates
    else:
        rates = default_rates
        save_exchange_rates(rates)
    
    return rates

def save_exchange_rates(rates):
    """حفظ أسعار الصرف في الملف"""
    try:
        os.makedirs("data", exist_ok=True)
        
        content = f"""# {trans('currencies', 'exchange_rates')} - {trans('currencies', 'last_updated')}{datetime.now().strftime('%Y-%m-%d %H:%M')}
# Format: Currency,Rate (Rate = YER per 1 unit of currency)
# {trans('currencies', 'conversion_examples')}: USD,250 means 1 USD = 250 YER

"""
        for currency, rate in sorted(rates.items()):
            content += f"{currency},{rate}\n"
        
        with open("data/exchange_rates.txt", "w", encoding="utf-8") as f:
            f.write(content)
        
        if lang_manager.get_current_lang_code() == "ar":
            print("✅ تم حفظ أسعار الصرف بنجاح")
        else:
            print("✅ Exchange rates saved successfully")
        
    except Exception as e:
        print(f"❌ {trans('messages', 'error')}: {e}")

# تحويل المبلغ بين عملتين
def convert_currency(amount, from_currency, to_currency, rates=None):
    """تحويل العملات"""
    if rates is None:
        rates = load_exchange_rates()
    
    from_currency = from_currency.upper()
    to_currency = to_currency.upper()
    
    if from_currency not in rates:
        if lang_manager.get_current_lang_code() == "ar":
            print(f"❌ العملة غير موجودة: {from_currency}")
        else:
            print(f"❌ Currency not found: {from_currency}")
        
        available = ', '.join(sorted(rates.keys()))
        if lang_manager.get_current_lang_code() == "ar":
            print(f"   العملات المتاحة: {available}")
        else:
            print(f"   Available currencies: {available}")
        
        return None
    
    if to_currency not in rates:
        if lang_manager.get_current_lang_code() == "ar":
            print(f"❌ العملة غير موجودة: {to_currency}")
        else:
            print(f"❌ Currency not found: {to_currency}")
        
        available = ', '.join(sorted(rates.keys()))
        if lang_manager.get_current_lang_code() == "ar":
            print(f"   العملات المتاحة: {available}")
        else:
            print(f"   Available currencies: {available}")
        
        return None
    
    if amount <= 0:
        print(trans('messages', 'amount_zero'))
        return None
    
    # التحويل
    amount_in_yer = amount * rates[from_currency]
    converted_amount = amount_in_yer / rates[to_currency]
    
    return converted_amount

def display_exchange_rates():
    """عرض أسعار الصرف"""
    rates = load_exchange_rates()
    
    print("\n" + "="*50)
    print(trans('currencies', 'exchange_rates'))
    print("="*50)
    print(f"{trans('currencies', 'last_updated')}{datetime.now().strftime('%Y-%m-%d %H:%M')}")
    print("="*50)
    
    # ترتيب حسب القيمة
    sorted_rates = sorted(rates.items(), key=lambda x: x[1] if x[0] != "YER" else 0, reverse=True)
    
    if lang_manager.get_current_lang_code() == "ar":
        print(f"\n{'العملة':10} {'السعر (ريال)':15} {'السعر المعكوس':15}")
        print("-"*40)
        
        for currency, rate in sorted_rates:
            if currency != "YER":
                inverse_rate = 1 / rate if rate != 0 else 0
                currency_name = trans('currencies', currency) if currency in ['YER', 'USD', 'SAR', 'EUR', 'AED'] else currency
                print(f"{currency_name:10} {rate:<15.4f} 1 {currency} = {inverse_rate:.4f} YER")
            else:
                print(f"{trans('currencies', 'YER'):10} {rate:<15.4f} العملة الأساسية")
    else:
        print(f"\n{'Currency':10} {'Rate (YER)':15} {'Inverse Rate':15}")
        print("-"*40)
        
        for currency, rate in sorted_rates:
            if currency != "YER":
                inverse_rate = 1 / rate if rate != 0 else 0
                print(f"{currency:10} {rate:<15.4f} 1 {currency} = {inverse_rate:.4f} YER")
            else:
                print(f"{currency:10} {rate:<15.4f} Base Currency")
    
    print("="*50)
    
    # أمثلة التحويل
    print(f"\n{trans('currencies', 'conversion_examples')}:")
    print("-"*30)
    
    examples = [
        (100, "USD", "YER"),
        (1000, "YER", "USD"),
        (500, "SAR", "YER"),
        (10000, "YER", "EUR")
    ]
    
    for amount, from_curr, to_curr in examples:
        if from_curr in rates and to_curr in rates:
            result = convert_currency(amount, from_curr, to_curr, rates)
            if result:
                print(f"{amount:,.0f} {from_curr} = {result:,.2f} {to_curr}")

def calculate_exchange_fee(amount, currency="YER"):
    """حساب رسوم الصرف"""
    fee_rate = 0.005  # 0.5%
    fee = amount * fee_rate
    
    if lang_manager.get_current_lang_code() == "ar":
        return fee, f"رسوم الصرف (0.5%): {fee:,.2f} {currency}"
    else:
        return fee, f"Exchange fee (0.5%): {fee:,.2f} {currency}"

if __name__ == "__main__":
    # اختبار النظام
    if lang_manager.get_current_lang_code() == "ar":
        print("✅ نظام الصرف جاهز!")
    else:
        print("✅ Exchange module ready!")
    
    rates = load_exchange_rates()
    
    if lang_manager.get_current_lang_code() == "ar":
        print(f"تم تحميل {len(rates)} عملة")
    else:
        print(f"Loaded {len(rates)} currencies")
    
    display_exchange_rates()