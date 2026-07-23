import subprocess
import sys
import time
import mysql.connector as sql


user1 = ''
pass1 = ''

def Database():
    global user1, pass1
    user1 = input("Enter the username of Your MySQL:")
    pass1 = input("Enter the password of Your MySQL:")
    db = sql.connect(host='localhost', user=user1, passwd=pass1)
    Cur = db.cursor()


    Cur.execute('create database if not exists Vaultastic_ATM')
    print("Success")

def Tables():
    db = sql.connect(host='localhost', user=user1, passwd=pass1, database='Vaultastic_ATM')
    Cur = db.cursor()

    Cur.execute("CREATE TABLE if not exists transactions (\
        transcation_id INT AUTO_INCREMENT PRIMARY KEY,\
        Date_Time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,\
        Cus_UsName VARCHAR(70),\
        transaction_type ENUM('Withdrawl','Deposit','Debit','Credit','Other'),\
        trans_Money INT,trans_Recevier varchar(70))")
    print("Transactions table created successfully")

 
    Cur.execute("CREATE TABLE if not exists customers (\
        Cus_AccNum BIGINT,\
        Cus_Balance INT DEFAULT 0,\
        Cus_Passwd char(4),\
        Cus_UsName VARCHAR(70) PRIMARY KEY)")
    print("Customers table created successfully")


def Install(module_name):
    try:
        output = subprocess.check_output(['pip', 'install', module_name], stderr=subprocess.STDOUT)
        output_str = output.decode('utf-8')
        if 'Requirement already satisfied' in output_str:
            print(f"{module_name} is already installed.")
        else:
            print(f"Successfully installed {module_name}")
    except Exception as e:
        print(f"Failed to install {module_name}. Error: {str(e)}")
def download():
    module_name2 = 'customtkinter'
    module_name3 = 'pygame'
    tasks = 4
    x = 1
    while x <= tasks:
        if x == 1:
            Install(module_name2)
        elif x == 2:
            Install(module_name3)
        elif x == 3:
            print("Creating the Database...")
            Database()  # Create the database
        elif x == 4:
            print("Creating the tables...")
            Tables()  # Create the tables

        x += 1
        print()

download()




