from src.database.config import supabase

import bcrypt

def hash_pass(pwd):
    return bcrypt.hashpw(pwd.encode(), )


def check_teacher_exists(username):
    # check for unique usernames, return false when username is already taken 
    response = supabase.table("teachers").select("username").eq("username",username).execute()
    return len(response.data) > 0

def create_teacher(username, password, name):
    data = {"username": username, "password" : hash_pass(password), "name": name}
    response = supabase.table("teachers").insert(data).execute()
    return response.data