from database import get_db_connection
import schemas
import pymysql
from fastapi import APIRouter, Depends, HTTPException, status
import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


router = APIRouter(
    prefix="/users",
    tags=["Users"]
)

#علشان تسجل حساب

@router.post("/register", status_code=status.HTTP_201_CREATED)
def register_user(user_data: schemas.UserCreate, conn=Depends(get_db_connection)):
    cursor = conn.cursor()

    #علشان لو الاسم متكرر يفحص
    check_query = "SELECT username, email FROM users WHERE username = %s OR email = %s"
    cursor.execute(check_query, (user_data.username, user_data.email))
    existing_user = cursor.fetchone()

    if existing_user:
        if existing_user['username'] == user_data.username:
            raise HTTPException(
                status_code=400, detail="Username already registered")
        if existing_user['email'] == user_data.email:
            raise HTTPException(
                status_code=400, detail="Email already registered")

    #علشان يشفر الباسورد
    dummy_hashed_password = user_data.password + "fakehash"

    #علشان يدخل البيانات
    insert_query = """
    INSERT INTO users (username, full_name, email, phone, address, hashed_password)
    VALUES (%s, %s, %s, %s, %s, %s);
    """
    cursor.execute(insert_query, (
        user_data.username,
        user_data.full_name,
        user_data.email,
        user_data.phone,
        user_data.address,
        dummy_hashed_password
    ))

    conn.commit()  #للحفظ

    user_id = cursor.lastrowid
    cursor.close()

    return {
        "id": user_id,
        "username": user_data.username,
        "full_name": user_data.full_name,
        "email": user_data.email,
        "phone": user_data.phone,
        "address": user_data.address
    }


# 2. تسجيل الدخول 
@router.post("/login")
def login_user(login_data: schemas.UserLogin, conn=Depends(get_db_connection)):
    cursor = conn.cursor()

    #للبحث عن المستخدم في data
    query = "SELECT * FROM users WHERE username = %s"
    cursor.execute(query, (login_data.username,))
    user = cursor.fetchone()
    cursor.close()

    if not user:
        raise HTTPException(
            status_code=400, detail="اسم المستخدم أو كلمة المرور غير صحيحة")

#علشان يقارن الباسورد و يشوفو اذا كان صح
    if user['hashed_password'] != login_data.password + "fakehash":
        raise HTTPException(
            status_code=400, detail="اسم المستخدم أو كلمة المرور غير صحيحة")

    #علشان يرجع البيانات للفرونت 
    return {
        "message": "تم تسجيل الدخول بنجاح",
        "username": user['username'],
        "full_name": user['full_name']
    }
