# -*- coding: utf-8 -*-
# transactions_manager.py
import os
import json
from datetime import datetime, timedelta
from language_manager import lang_manager, trans

class TransactionManager:
    def __init__(self):
        self.transactions_file = "data/transactions.txt"
        self.transactions_json = "data/transactions.json"
        self.ensure_data_directory()
        self.initialize_transactions_file()
    
    def ensure_data_directory(self):
        """تأكد من وجود مجلد البيانات"""
        os.makedirs("data", exist_ok=True)
        os.makedirs("data/backups", exist_ok=True)
    
    def initialize_transactions_file(self):
        """تهيئة ملف المعاملات"""
        if not os.path.exists(self.transactions_file):
            header = """# ===========================================
# SMART BANKING SYSTEM - TRANSACTIONS LOG
# ===========================================
# Format: ID,Type,From,To,Amount,Currency,Description,Date,Time,Teller,Status
# Types: DEPOSIT, WITHDRAW, TRANSFER, EXCHANGE, FEE, INTEREST, OPENING
# Status: COMPLETED, PENDING, FAILED, CANCELLED
# ===========================================

# Opening balances for existing accounts
T001,OPENING,SYSTEM,1001,5300.00,YER,""" + ('"الرصيد الافتتاحي"' if lang_manager.get_current_lang_code() == "ar" else '"Initial account balance"') + """,2024-01-01,00:00:00,SYSTEM,COMPLETED
T002,OPENING,SYSTEM,1002,4000.00,YER,""" + ('"الرصيد الافتتاحي"' if lang_manager.get_current_lang_code() == "ar" else '"Initial account balance"') + """,2024-01-01,00:00:00,SYSTEM,COMPLETED
"""
            with open(self.transactions_file, "w", encoding="utf-8") as f:
                f.write(header)
            
            if lang_manager.get_current_lang_code() == "ar":
                print("✅ تم تهيئة ملف المعاملات")
            else:
                print("✅ Initialized transactions file")
    
    def get_next_id(self):
        """الحصول على المعرف التالي"""
        try:
            if os.path.exists(self.transactions_file):
                with open(self.transactions_file, "r", encoding="utf-8") as f:
                    lines = f.readlines()
                
                last_id = "T000"
                for line in lines:
                    line = line.strip()
                    if line and not line.startswith("#"):
                        parts = line.split(",")
                        if len(parts) > 0 and parts[0].startswith("T"):
                            last_id = parts[0]
                
                num = int(last_id[1:]) + 1
                return f"T{num:03d}"
            return "T001"
            
        except Exception as e:
            print(f"⚠️ {trans('messages', 'error')}: {e}")
            return "T001"
    
    def log_transaction(self, transaction_type, from_account, to_account, 
                       amount, currency, description="", teller="SYSTEM", status="COMPLETED"):
        """تسجيل معاملة جديدة"""
        try:
            transaction_id = self.get_next_id()
            now = datetime.now()
            date = now.strftime("%Y-%m-%d")
            time = now.strftime("%H:%M:%S")
            
            line = f"{transaction_id},{transaction_type},{from_account},{to_account},"
            line += f"{amount:.2f},{currency},{description},{date},{time},"
            line += f"{teller},{status}\n"
            
            with open(self.transactions_file, "a", encoding="utf-8") as f:
                f.write(line)
            
            self.save_to_json(transaction_id, transaction_type, from_account, to_account,
                            amount, currency, description, date, time, teller, status)
            
            if lang_manager.get_current_lang_code() == "ar":
                print(f"✅ تم تسجيل المعاملة {transaction_id}: {transaction_type} {amount} {currency}")
            else:
                print(f"✅ Transaction {transaction_id} logged: {transaction_type} {amount} {currency}")
            
            self.backup_transactions()
            
            return transaction_id
            
        except Exception as e:
            print(f"❌ {trans('messages', 'error')} logging transaction: {e}")
            return None
    
    def save_to_json(self, *args):
        """حفظ في JSON"""
        try:
            transaction = {
                "id": args[0],
                "type": args[1],
                "from": args[2],
                "to": args[3],
                "amount": args[4],
                "currency": args[5],
                "description": args[6],
                "date": args[7],
                "time": args[8],
                "teller": args[9],
                "status": args[10]
            }
            
            transactions = []
            if os.path.exists(self.transactions_json):
                with open(self.transactions_json, "r", encoding="utf-8") as f:
                    transactions = json.load(f)
            
            transactions.append(transaction)
            
            with open(self.transactions_json, "w", encoding="utf-8") as f:
                json.dump(transactions, f, indent=2, ensure_ascii=False)
                
        except Exception as e:
            print(f"⚠️ {trans('messages', 'error')} saving to JSON: {e}")
    
    def backup_transactions(self):
        """نسخ احتياطي"""
        try:
            if os.path.exists(self.transactions_file):
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                backup_file = f"data/backups/transactions_backup_{timestamp}.txt"
                
                with open(self.transactions_file, "r", encoding="utf-8") as source:
                    with open(backup_file, "w", encoding="utf-8") as target:
                        target.write(source.read())
                
                self.cleanup_old_backups()
                
        except Exception as e:
            print(f"⚠️ {trans('messages', 'error')} backup: {e}")
    
    def cleanup_old_backups(self, keep_last=10):
        """تنظيف النسخ القديمة"""
        try:
            backup_dir = "data/backups"
            if os.path.exists(backup_dir):
                backups = []
                for file in os.listdir(backup_dir):
                    if file.startswith("transactions_backup_") and file.endswith(".txt"):
                        filepath = os.path.join(backup_dir, file)
                        backups.append((filepath, os.path.getmtime(filepath)))
                
                backups.sort(key=lambda x: x[1])
                
                for i in range(len(backups) - keep_last):
                    os.remove(backups[i][0])
                    
        except Exception as e:
            print(f"⚠️ {trans('messages', 'error')} cleanup: {e}")
    
    def get_account_transactions(self, account_number, limit=20):
        """الحصول على معاملات حساب"""
        transactions = []
        try:
            if os.path.exists(self.transactions_file):
                with open(self.transactions_file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            parts = line.split(",")
                            if len(parts) >= 6:
                                if parts[2] == account_number or parts[3] == account_number:
                                    transaction = {
                                        "id": parts[0],
                                        "type": parts[1],
                                        "from": parts[2],
                                        "to": parts[3],
                                        "amount": float(parts[4]),
                                        "currency": parts[5],
                                        "description": parts[6] if len(parts) > 6 else "",
                                        "date": parts[7] if len(parts) > 7 else "",
                                        "time": parts[8] if len(parts) > 8 else "",
                                        "status": parts[10] if len(parts) > 10 else "COMPLETED",
                                        "direction": "OUT" if parts[2] == account_number else "IN"
                                    }
                                    transactions.append(transaction)
            
            transactions.sort(key=lambda x: (x["date"], x["time"]), reverse=True)
            return transactions[:limit]
            
        except Exception as e:
            print(f"❌ {trans('messages', 'error')} reading transactions: {e}")
            return []
    
    def generate_account_statement(self, account_number, days=30):
        """إنشاء كشف حساب"""
        try:
            cutoff_date = (datetime.now() - timedelta(days=days)).strftime("%Y-%m-%d")
            transactions = self.get_account_transactions(account_number, limit=100)
            
            filtered_transactions = []
            for t in transactions:
                if t["date"] >= cutoff_date:
                    filtered_transactions.append(t)
            
            if not filtered_transactions:
                if lang_manager.get_current_lang_code() == "ar":
                    print(f"📭 لا توجد معاملات للحساب {account_number} في آخر {days} يوم")
                else:
                    print(f"📭 No transactions found for account {account_number} in the last {days} days")
                return
            
            balance = 0
            opening_balance = 0
            
            for t in filtered_transactions:
                if t["type"] == "OPENING":
                    opening_balance = t["amount"]
                    balance = opening_balance
            
            print("\n" + "="*80)
            if lang_manager.get_current_lang_code() == "ar":
                print(f"🏦 كشف الحساب - {account_number}")
                print(f"📅 {trans('reports', 'period')}آخر {days} يوم (من {cutoff_date} إلى اليوم)")
            else:
                print(f"🏦 ACCOUNT STATEMENT - {account_number}")
                print(f"📅 {trans('reports', 'period')}Last {days} days (from {cutoff_date} to today)")
            
            print("="*80)
            
            if lang_manager.get_current_lang_code() == "ar":
                print(f"{trans('fields', 'date'):12} {trans('fields', 'time'):8} {trans('fields', 'type'):10} {trans('fields', 'description'):20} {trans('fields', 'amount'):>15} {trans('fields', 'balance'):>15}")
            else:
                print(f"{trans('fields', 'date'):12} {trans('fields', 'time'):8} {trans('fields', 'type'):10} {trans('fields', 'description'):20} {trans('fields', 'amount'):>15} {trans('fields', 'balance'):>15}")
            
            print("-"*80)
            
            for t in filtered_transactions:
                if t["type"] != "OPENING":
                    if t["direction"] == "IN":
                        balance += t["amount"]
                        amount_str = f"+{t['amount']:,.2f} {t['currency']}"
                    else:
                        balance -= t["amount"]
                        amount_str = f"-{t['amount']:,.2f} {t['currency']}"
                    
                    print(f"{t['date']:12} {t['time']:8} {t['type']:10} "
                          f"{t['description'][:20]:20} {amount_str:>15} {balance:>15,.2f}")
            
            print("="*80)
            
            if lang_manager.get_current_lang_code() == "ar":
                print(f"📊 {trans('reports', 'opening_balance')}: {opening_balance:,.2f} YER")
                print(f"💰 {trans('reports', 'current_balance')}: {balance:,.2f} YER")
                print(f"📈 {trans('reports', 'total_transactions')}: {len(filtered_transactions)}")
            else:
                print(f"📊 {trans('reports', 'opening_balance')}: {opening_balance:,.2f} YER")
                print(f"💰 {trans('reports', 'current_balance')}: {balance:,.2f} YER")
                print(f"📈 {trans('reports', 'total_transactions')}: {len(filtered_transactions)}")
            
            print("="*80)
            
        except Exception as e:
            print(f"❌ {trans('messages', 'error')} generating statement: {e}")
    
    def get_daily_summary(self, date=None):
        """ملخص يومي"""
        if date is None:
            date = datetime.now().strftime("%Y-%m-%d")
        
        summary = {
            "date": date,
            "total_deposits": 0,
            "total_withdrawals": 0,
            "total_transfers": 0,
            "total_exchange": 0,
            "transaction_count": 0,
            "deposits_count": 0,
            "withdrawals_count": 0,
            "top_transaction": {"amount": 0, "type": "", "account": ""}
        }
        
        try:
            if os.path.exists(self.transactions_file):
                with open(self.transactions_file, "r", encoding="utf-8") as f:
                    for line in f:
                        line = line.strip()
                        if line and not line.startswith("#"):
                            parts = line.split(",")
                            if len(parts) >= 8 and parts[7] == date and parts[10] == "COMPLETED":
                                summary["transaction_count"] += 1
                                amount = float(parts[4])
                                
                                if amount > summary["top_transaction"]["amount"]:
                                    summary["top_transaction"] = {
                                        "amount": amount,
                                        "type": parts[1],
                                        "account": parts[2] if parts[1] in ["WITHDRAW", "TRANSFER"] else parts[3]
                                    }
                                
                                if parts[1] == "DEPOSIT":
                                    summary["total_deposits"] += amount
                                    summary["deposits_count"] += 1
                                elif parts[1] == "WITHDRAW":
                                    summary["total_withdrawals"] += amount
                                    summary["withdrawals_count"] += 1
                                elif parts[1] == "TRANSFER":
                                    summary["total_transfers"] += amount
                                elif parts[1] == "EXCHANGE":
                                    summary["total_exchange"] += amount
            
            return summary
            
        except Exception as e:
            print(f"❌ {trans('messages', 'error')} generating daily summary: {e}")
            return summary
    
    def display_daily_report(self):
        """عرض التقرير اليومي"""
        summary = self.get_daily_summary()
        
        print("\n" + "="*60)
        print(trans('reports', 'daily'))
        print("="*60)
        
        if lang_manager.get_current_lang_code() == "ar":
            print(f"📅 التاريخ: {summary['date']}")
            print("-"*60)
            print(f"📈 إجمالي المعاملات: {summary['transaction_count']}")
            print(f"💰 إجمالي الإيداعات: {summary['total_deposits']:,.2f} YER ({summary['deposits_count']} معاملة)")
            print(f"💸 إجمالي السحوبات: {summary['total_withdrawals']:,.2f} YER ({summary['withdrawals_count']} معاملة)")
            print(f"🔄 إجمالي التحويلات: {summary['total_transfers']:,.2f} YER")
            print(f"💱 إجمالي الصرف: {summary['total_exchange']:,.2f} YER")
            
            if summary['top_transaction']['amount'] > 0:
                print(f"🏆 أكبر معاملة: {summary['top_transaction']['amount']:,.2f} YER")
                print(f"   النوع: {summary['top_transaction']['type']}")
                print(f"   الحساب: {summary['top_transaction']['account']}")
        else:
            print(f"📅 Date: {summary['date']}")
            print("-"*60)
            print(f"📈 Total Transactions: {summary['transaction_count']}")
            print(f"💰 Total Deposits: {summary['total_deposits']:,.2f} YER ({summary['deposits_count']} transactions)")
            print(f"💸 Total Withdrawals: {summary['total_withdrawals']:,.2f} YER ({summary['withdrawals_count']} transactions)")
            print(f"🔄 Total Transfers: {summary['total_transfers']:,.2f} YER")
            print(f"💱 Total Exchange: {summary['total_exchange']:,.2f} YER")
            
            if summary['top_transaction']['amount'] > 0:
                print(f"🏆 Largest Transaction: {summary['top_transaction']['amount']:,.2f} YER")
                print(f"   Type: {summary['top_transaction']['type']}")
                print(f"   Account: {summary['top_transaction']['account']}")
        
        print("="*60)

# دالة مساعدة
def log_quick_transaction(type, from_acc, to_acc, amount, currency="YER", desc=""):
    """تسجيل معاملة سريعة"""
    tm = TransactionManager()
    return tm.log_transaction(type, from_acc, to_acc, amount, currency, desc)

if __name__ == "__main__":
    # اختبار النظام
    tm = TransactionManager()
    
    if lang_manager.get_current_lang_code() == "ar":
        print("✅ نظام المعاملات جاهز!")
        tm.log_transaction("TEST", "TEST001", "TEST002", 100.00, "YER", "اختبار النظام")
        print("✅ تم تسجيل معاملة اختبارية بنجاح")
    else:
        print("✅ Transaction Manager ready!")
        tm.log_transaction("TEST", "TEST001", "TEST002", 100.00, "YER", "System test")
        print("✅ Test transaction logged successfully")