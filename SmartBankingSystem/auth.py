# -*- coding: utf-8 -*-
import hashlib
import os
from datetime import datetime
from language_manager import lang_manager, trans, input_trans

def hash_password(password):
    """تشفير كلمة المرور باستخدام SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def create_default_users():
    """إنشاء مستخدمين افتراضيين إذا لم يكونوا موجودين"""
    os.makedirs("data", exist_ok=True)
    
    if not os.path.exists("data/users.txt"):
        users = [
            f"admin,{hash_password('admin123')},admin,{datetime.now().strftime('%Y-%m-%d')}",
            f"teller1,{hash_password('teller123')},teller,{datetime.now().strftime('%Y-%m-%d')}",
            f"teller2,{hash_password('teller456')},teller,{datetime.now().strftime('%Y-%m-%d')}",
            f"client1,{hash_password('client123')},client,{datetime.now().strftime('%Y-%m-%d')}",
            f"client2,{hash_password('client456')},client,{datetime.now().strftime('%Y-%m-%d')}"
        ]
        
        with open("data/users.txt", "w", encoding="utf-8") as f:
            f.write("\n".join(users))
        
        if lang_manager.get_current_lang_code() == "ar":
            print("✅ تم إنشاء المستخدمين الافتراضيين بكلمات مرور مشفرة")
        else:
            print("✅ Created default users with encrypted passwords")

def encrypt_existing_data():
    """تشفير البيانات القديمة إذا كانت غير مشفرة"""
    try:
        if os.path.exists("data/users.txt"):
            with open("data/users.txt", "r", encoding="utf-8") as f:
                lines = f.readlines()
            
            updated_lines = []
            for line in lines:
                line = line.strip()
                if line:
                    parts = line.split(",")
                    if len(parts) >= 3:
                        username, password, role = parts[0], parts[1], parts[2]
                        
                        # إذا كانت كلمة المرور غير مشفرة
                        if len(password) < 64 and password.isdigit():
                            hashed = hash_password(password)
                            if len(parts) == 3:
                                updated_lines.append(f"{username},{hashed},{role},{datetime.now().strftime('%Y-%m-%d')}")
                            else:
                                updated_lines.append(f"{username},{hashed},{role},{parts[3]}")
                        else:
                            updated_lines.append(line)
            
            with open("data/users.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(updated_lines))
            
            if lang_manager.get_current_lang_code() == "ar":
                print("✅ تم تشفير كلمات المرور القديمة")
            else:
                print("✅ Encrypted existing passwords")
            
    except Exception as e:
        if lang_manager.get_current_lang_code() == "ar":
            print(f"⚠️  تحذير: {e}")
        else:
            print(f"⚠️  Warning: {e}")

def log_activity(action, username, details=""):
    """تسجيل نشاط المستخدم"""
    try:
        os.makedirs("data/logs", exist_ok=True)
        log_file = "data/logs/activity.log"
        
        log_entry = f"{datetime.now().strftime('%Y-%m-%d %H:%M:%S')},{action},{username},{details}\n"
        
        with open(log_file, "a", encoding="utf-8") as f:
            f.write(log_entry)
            
    except Exception as e:
        if lang_manager.get_current_lang_code() == "ar":
            print(f"⚠️  فشل في تسجيل النشاط: {e}")
        else:
            print(f"⚠️  Failed to log activity: {e}")

def login():
    """تسجيل الدخول مع دعم متعدد اللغات"""
    create_default_users()
    encrypt_existing_data()
    
    print("\n" + "="*50)
    print(trans('auth', 'title'))
    print("="*50)

    username = input_trans('auth', 'username')
    password = input_trans('auth', 'password')
    
    if not username or not password:
        print(trans('auth', 'required'))
        log_activity("LOGIN_FAILED_EMPTY", username or "Unknown", "Empty credentials")
        return None
    
    hashed_password = hash_password(password)
    
    try:
        with open("data/users.txt", "r", encoding="utf-8") as file:
            users = file.readlines()
        
        for line in users:
            line = line.strip()
            if line:
                user_data = line.split(",")
                if len(user_data) >= 3:
                    if username == user_data[0] and hashed_password == user_data[1]:
                        role = user_data[2]
                        join_date = user_data[3] if len(user_data) > 3 else trans('auth', 'member_since')
                        
                        print("\n" + "="*50)
                        print(trans('auth', 'success'))
                        
                        if lang_manager.get_current_lang_code() == "ar":
                            print(f"   {trans('auth', 'welcome')}: {username}")
                            print(f"   {trans('auth', 'role')}: {trans('roles', role)}")
                            print(f"   {trans('auth', 'member_since')}: {join_date}")
                        else:
                            print(f"   {trans('auth', 'welcome')}: {username}")
                            print(f"   {trans('auth', 'role')}: {role}")
                            print(f"   {trans('auth', 'member_since')}: {join_date}")
                        
                        print("="*50)
                        
                        log_activity("LOGIN_SUCCESS", username, f"Logged in as {role}")
                        return {"username": username, "role": role}
        
        print(f"\n{trans('auth', 'failed')}")
        log_activity("LOGIN_FAILED", username, "Invalid credentials")
        return None
        
    except FileNotFoundError:
        if lang_manager.get_current_lang_code() == "ar":
            print("❌ ملف المستخدمين غير موجود. جاري إنشاء الملفات الافتراضية...")
        else:
            print("❌ Users file not found. Creating default files...")
        
        create_default_users()
        return login()

def change_password(username, old_password, new_password):
    """تغيير كلمة المرور"""
    try:
        with open("data/users.txt", "r", encoding="utf-8") as f:
            lines = f.readlines()
        
        updated = False
        updated_lines = []
        
        for line in lines:
            line = line.strip()
            if line:
                parts = line.split(",")
                if len(parts) >= 3:
                    if parts[0] == username and hash_password(old_password) == parts[1]:
                        new_hashed = hash_password(new_password)
                        if len(parts) == 3:
                            updated_lines.append(f"{parts[0]},{new_hashed},{parts[2]}")
                        else:
                            updated_lines.append(f"{parts[0]},{new_hashed},{parts[2]},{parts[3]}")
                        updated = True
                        log_activity("PASSWORD_CHANGE", username, "Password changed successfully")
                    else:
                        updated_lines.append(line)
        
        if updated:
            with open("data/users.txt", "w", encoding="utf-8") as f:
                f.write("\n".join(updated_lines))
            return True
        else:
            return False
            
    except Exception as e:
        print(f"❌ {trans('messages', 'error')}: {e}")
        return False