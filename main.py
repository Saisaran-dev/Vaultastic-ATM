import customtkinter
import pygame
import random
import os
import mysql.connector as ms
from tkinter import messagebox
import sys 
import time
pygame.init()
pygame.mixer.init()


"""Please Change The username and password in your MySQL connect statement in Line 18!"""
Card_Font = pygame.font.SysFont("Times New Roman", 20)

# Database connection
try:
    db = ms.connect(host="localhost", user="root", passwd="my@password", database="Vaultastic_ATM")
    mc = db.cursor()
except ms.Error as err:
    messagebox.showerror("Database Error", f"Error: {err}")
    sys.exit()

def Button_SFX():
    pygame.mixer.init()
    Button_Click_SFX = pygame.mixer.Sound("SFX\\Click button SFX.mp3")
    Button_Click_SFX.play()

def Exit():
    global WIN
    global Remove_Card
    global current_user
    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.init()
    pygame.mixer.init()
    pygame.mixer.music.load("SFX\\Remove.mp3")
    pygame.mixer.music.play()
    Remove_Card = pygame.image.load("Cards/Card_"+ current_user+".png")
    Remove_Card = pygame.transform.rotate(Remove_Card, 270)

    # Load other images and settings
    Slot = pygame.image.load("Card Generation\\Slot.png")
    Slot_Cut = pygame.image.load("Card Generation\\Slot Cut.png")
    Slot_width, Slot_height = Slot.get_size()
    Slot_redid = pygame.transform.scale(Slot_Cut, (302, 84))

    def draw_window():
        WIN.blit(Background,(0,0))
        WIN.blit(Slot, (300, 100))
        WIN.blit(Remove_Card, (card_rect.x, card_rect.y))
        WIN.blit(Slot_redid, (300, 70))
        pygame.display.update()

    def card_movement(keys_pressed):
        if keys_pressed[pygame.K_UP]:
            if card_rect.y >= 15 + Slot_height / 2 and card_rect.y >= 0:
                card_rect.y -= 1
        if keys_pressed[pygame.K_DOWN]:
            if card_rect.y <= HEIGHT:
                card_rect.y += 1

    def main():
        global card_rect
        card_rect = pygame.Rect((365,  15 + Slot_height / 2, Card_width, Card_height))
        clock = pygame.time.Clock()
        run = True
        while run:

            clock.tick(60)
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    run = False
                    pygame.quit()
                    sys.exit()

            if not (card_rect.y <= 120 + Slot_height / 2):
                pygame.mixer.music.stop()
                run = False
 
            keys_pressed = pygame.key.get_pressed()
            card_movement(keys_pressed)
            draw_window()   
        pygame.quit() 
        window.quit()
        window.destroy()
        sys.exit()
    main()
def ATM():
    global window
    Done_Card.configure(state = "disabled")
    window = customtkinter.CTk()
    window.geometry("1000x1000")
    window.title("Vaultastic")
    

    Heading = customtkinter.CTkLabel(window, text="Vaultastic", font=("Times New Roman", 40, 'bold'))
    Heading.pack()

    def Home_Screen():
        Frame_Home_Screen = customtkinter.CTkFrame(master=window,width = 390,height = 300)
        Frame_Home_Screen.pack(pady=20)
        

    # ========================================================= Transaction History ===================================================================
        def Transaction_History():
            Button_SFX()
            Frame_Home_Screen.destroy()

            #Initial Choice Function

            def Search_TH():
                Button_SFX()
                Frame_Choice_TH.destroy()


                Frame_Search_Buttons_TH = customtkinter.CTkFrame(window)
                Frame_Search_Buttons_TH.pack(pady = 20)

                def Search_By_Date(): 
                    Button_SFX()
                    Frame_Search_Buttons_TH.destroy()

                    def Proceed():
                        Button_SFX()
                        Instruc_Frame.destroy()
                        def Done():
                            After_Date_Str = After_Date.get()
                            Before_Date_Str = Before_Date.get()
                            Frame_Date_Search_Button_TH.destroy()

                            Frame_Dummy_Date = customtkinter.CTkFrame(window)
                            Frame_Dummy_Date.pack(pady = 20)

                            Frame_SearchDate_TH = customtkinter.CTkScrollableFrame(Frame_Dummy_Date,width = 300)
                            Frame_SearchDate_TH.pack() 

                            Query_Date_TH = "select * from transactions where Cus_UsName = '{}'".format(current_user)
                            mc.execute(Query_Date_TH)

                            for Values in mc:
                                Date_String = str(Values[1])
                                date2 = Date_String[0:10]
                                Date_TH = "Date : " + Date_String[0:10]

                                if After_Date_Str < date2 and Before_Date_Str == "":

                                                    
                                    Time_SearchDate_TH = "Time : " + Date_String[11:19]
                                    Amount_SearchDate_TH = "Amount : " +str(Values[4])
                                    Type_SearchDate_TH = "Type : " +Values[3]

                                    Date_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text =  Date_TH )
                                    Time_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text =  Time_SearchDate_TH )
                                    Amount_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text =  str(Amount_SearchDate_TH ))
                                    Type_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text =  Type_SearchDate_TH )
                                    Seperator_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "=================================================")
                                    Date_SearchDate_Label_TH.pack()
                                    Time_SearchDate_Label_TH.pack()
                                    Amount_SearchDate_Label_TH.pack()
                                    Type_SearchDate_Label_TH.pack()
                                    Seperator_SearchDate_Label_TH.pack()

                                elif Before_Date_Str > date2 and After_Date_Str == "":
                                
                                
                                    Time_SearchDate_TH = Date_String[11:19]
                                    Amount_SearchDate_TH = Values[4]
                                    Type_SearchDate_TH = Values[3]

                                    Date_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Date : " + Date_TH )
                                    Time_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Time : " + Time_SearchDate_TH )
                                    Amount_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Amount : " + str(Amount_SearchDate_TH ))
                                    Type_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Type : " + Type_SearchDate_TH )
                                    Seperator_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "=================================================")
                                    Date_SearchDate_Label_TH.pack()
                                    Time_SearchDate_Label_TH.pack()
                                    Amount_SearchDate_Label_TH.pack()
                                    Type_SearchDate_Label_TH.pack()
                                    Seperator_SearchDate_Label_TH.pack()

                                elif After_Date_Str < date2 and Before_Date_Str > date2:

                                    Time_SearchDate_TH = Date_String[11:19]
                                    Amount_SearchDate_TH = Values[4]
                                    Type_SearchDate_TH = Values[3]

                                    Date_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Date : " + Date_TH )
                                    Time_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Time : " + Time_SearchDate_TH )
                                    Amount_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Amount : " + str(Amount_SearchDate_TH ))
                                    Type_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "Type : " + Type_SearchDate_TH )
                                    Seperator_SearchDate_Label_TH = customtkinter.CTkLabel(Frame_SearchDate_TH,text = "=================================================")
                                    Date_SearchDate_Label_TH.pack()
                                    Time_SearchDate_Label_TH.pack()
                                    Amount_SearchDate_Label_TH.pack()
                                    Type_SearchDate_Label_TH.pack()
                                    Seperator_SearchDate_Label_TH.pack()
                            def Go_Back():
                                Button_SFX()
                                Frame_Dummy_Date.destroy()
                                Home_Screen()
                            Go_Back_Type = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Go Back to Home screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                            Go_Back_Type.pack(pady = 20,padx = 20)


                        Frame_Date_Search_Button_TH = customtkinter.CTkFrame(window)
                        Frame_Date_Search_Button_TH.pack(pady = 20)

                        After_Date = customtkinter.CTkEntry(Frame_Date_Search_Button_TH,placeholder_text= "After Date",font=("Bodoni MT", 25))
                        Before_Date = customtkinter.CTkEntry(Frame_Date_Search_Button_TH,placeholder_text= "Before Date",font=("Bodoni MT", 25))
                        Done_Date = customtkinter.CTkButton(Frame_Date_Search_Button_TH,text = "Done",command= Done,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                        After_Date.pack()
                        Before_Date.pack(pady = 20)
                        Done_Date.pack()

                    
                        def Go_Back():
                            Button_SFX()
                            Frame_Date_Search_Button_TH.destroy()
                            Home_Screen()
                        Go_Back_Type = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Go Back to Home screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                        Go_Back_Type.pack(pady = 20,padx = 20)


                                
                    Instructions = """Instructions for Date Input Fields:

                    ->You are provided with two input fields: "From Date" and "To Date".

                                i)From Date: Enter a date in the format YYYY-MM-DD. The system will display results occurring after the specified date.

                                ii)To Date: Enter a date in the format YYYY-MM-DD. The system will display results occurring before the specified date.

                    ->Usage Guidelines:

                        If the "To Date" field is left empty, the system will only apply the "From Date" condition.

                        If the "From Date" field is left empty, the system will only apply the "To Date" condition.

                        If both fields are populated, the system will display results occurring between the specified "From Date" and "To Date".
                        
                        Please ensure all dates are entered in the YYYY-MM-DD format to ensure accurate results."""

                    Instruc_Frame = customtkinter.CTkFrame(window)
                    Instruc_Frame.pack(pady = 10)
                    Instruc_Label = customtkinter.CTkLabel(Instruc_Frame,text = Instructions,font = ("Times New Roman",20))
                    Instruc_Label.pack()
                    Instruc_Button = customtkinter.CTkButton(Instruc_Frame,text = "Proceed",command = Proceed,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                    Instruc_Button.pack(pady = 20)



                def Search_By_Type():
                    Button_SFX()
                    Frame_Search_Buttons_TH.destroy()

                    def Done_Type():
                        Type_Result = Search_By_Type_Entry.get()
                        Query_Type = "select * from transactions where Cus_UsName = '{}' and transaction_type = '{}'".format(current_user,Type_Result)
                        mc.execute(Query_Type)
                        Search_By_Type_Frame.destroy()

                        Frame_Dummy_Type = customtkinter.CTkFrame(window)
                        Frame_Scroll_Type = customtkinter.CTkScrollableFrame(Frame_Dummy_Type)
                        Frame_Dummy_Type.pack()
                        Frame_Scroll_Type.pack()

                        for Values in mc:
                            Date_Time_Str = str(Values[1])
                            Time_SearchType_TH = "Time : " + Date_Time_Str[11:19]
                            Date_SearchType_TH = "Date : " + Date_Time_Str[0:10]
                            Amount_SearchType_TH = "Amount : " +str(Values[4])
                            Type_SearchType_TH = "Type : " +Values[3]

                            Date_SearchType_Label_TH = customtkinter.CTkLabel(Frame_Scroll_Type,text =  Date_SearchType_TH )
                            Time_SearchType_Label_TH = customtkinter.CTkLabel(Frame_Scroll_Type,text =  Time_SearchType_TH )
                            Amount_SearchType_Label_TH = customtkinter.CTkLabel(Frame_Scroll_Type,text =  str(Amount_SearchType_TH ))
                            Type_SearchType_Label_TH = customtkinter.CTkLabel(Frame_Scroll_Type,text =  Type_SearchType_TH )
                            Seperator_SearchType_Label_TH = customtkinter.CTkLabel(Frame_Scroll_Type,text = "=================================================")
                            Date_SearchType_Label_TH.pack()
                            Time_SearchType_Label_TH.pack()
                            Amount_SearchType_Label_TH.pack()
                            Type_SearchType_Label_TH.pack()
                            Seperator_SearchType_Label_TH.pack()

                        def Go_Back():
                            Button_SFX()
                            Frame_Dummy_Type.destroy()
                            Home_Screen()
                        Go_Back_Type = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Go Back to Home screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                        Go_Back_Type.pack(pady = 20,padx = 20)



                    Search_By_Type_Frame = customtkinter.CTkFrame(window)
                    Search_By_Type_Frame.pack(pady = 20)

                    Search_By_Type_Entry = customtkinter.CTkEntry(Search_By_Type_Frame,placeholder_text= "Entry",font=("Bodoni MT", 25))
                    Search_By_Type_Label = customtkinter.CTkLabel(Search_By_Type_Frame,text = "Withdrawl or Deposit or Debit or Credit",font=("Times New Roman", 20, 'bold'))
                    Search_By_Type_Done_Button = customtkinter.CTkButton(Search_By_Type_Frame,text = "Done",command= Done_Type,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                    
                    Search_By_Type_Label.pack(padx = 20)
                    Search_By_Type_Entry.pack(pady = 20,padx = 20)
                    Search_By_Type_Done_Button.pack(padx = 20)

                    Exit_Type = customtkinter.CTkButton(Search_By_Type_Frame,text = "Exit",command=Exit,fg_color="red",hover_color="red",text_color="white")
                    Exit_Type.pack(padx = 20)


                Search_By_Date_Button = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Search By Date",command=Search_By_Date,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                Search_By_Type_Button = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Search By Type",command=Search_By_Type,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                Search_By_Date_Button.pack(pady = 20,padx = 20)
                Search_By_Type_Button.pack(padx = 20)

                def Go_Back():
                    Button_SFX()
                    Frame_Search_Buttons_TH.destroy()
                    Transaction_History()
                Go_Back_Type = customtkinter.CTkButton(Frame_Search_Buttons_TH,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                Go_Back_Type.pack(pady = 20,padx = 20)




            def Print_TH():
                Button_SFX()
                Frame_Choice_TH.destroy()

                Frame_Dummy = customtkinter.CTkFrame(window)
                Frame_Dummy.pack()

                Frame_Print_TH = customtkinter.CTkScrollableFrame(Frame_Dummy,width = 300)
                Frame_Print_TH.pack()

                Query_Print_TH = "select * from transactions where Cus_UsName = '{}'".format(current_user)
                mc.execute(Query_Print_TH)

                for Values in mc:

                    Date_Time_TH_String = str(Values[1])
                    Date_Print_TH = Date_Time_TH_String[0:10]
                    Time_Print_TH = Date_Time_TH_String[11:19]
                    Amount_Print_TH = Values[4]
                    Type_Print_TH = Values[3]

                    Date_Print_Label_TH = customtkinter.CTkLabel(Frame_Print_TH,text = "Date : " + Date_Print_TH )
                    Time_Print_Label_TH = customtkinter.CTkLabel(Frame_Print_TH,text = "Time : " + Time_Print_TH )
                    Amount_Print_Label_TH = customtkinter.CTkLabel(Frame_Print_TH,text = "Amount : " + str(Amount_Print_TH ))
                    Type_Print_Label_TH = customtkinter.CTkLabel(Frame_Print_TH,text = "Type : " + Type_Print_TH )
                    Seperator_Print_Label_TH = customtkinter.CTkLabel(Frame_Print_TH,text = "=================================================")
                    Date_Print_Label_TH.pack()
                    Time_Print_Label_TH.pack()
                    Amount_Print_Label_TH.pack()
                    Type_Print_Label_TH.pack()
                    Seperator_Print_Label_TH.pack()

                
                def Go_Back():
                    Button_SFX()
                    Frame_Dummy.destroy()
                    Go_Back_Print.destroy()
                    Home_Screen()
                Go_Back_Print = customtkinter.CTkButton(window,text = "Go Back to Home Screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                Go_Back_Print.pack(padx = 10)  



                    

            #Initial_Choice
            Frame_Choice_TH = customtkinter.CTkFrame(window)
            Frame_Choice_TH.pack()

            Search_TH_Button = customtkinter.CTkButton(Frame_Choice_TH,text = "Search",command= Search_TH,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
            Search_TH_Button.pack(padx = 10,side = "left")

            Print_TH_Button = customtkinter.CTkButton(Frame_Choice_TH,text = "Print",command= Print_TH,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
            Print_TH_Button.pack(padx = 10,side = "left")    
            
            def Go_Back():
                Button_SFX()
                Frame_Choice_TH.destroy()
                Home_Screen()
            Go_Back_Type = customtkinter.CTkButton(Frame_Choice_TH,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
            Go_Back_Type.pack(padx = 10)  

    # ========================================================= Transaction History ===================================================================

    # ========================================================= Money Transfer ========================================================================
        def Money_Transfer():

            Button_SFX()

            Frame_Home_Screen.destroy()

            def Send():
                Button_SFX()
                TType_Send = "Debit"
                TType_Recevie = "Credit"

                MT_Amount = Entry_Amount_MT.get()
                MT_User = Entry_MT.get()
                frame_MT.destroy()

                Query_NEBalance = "select * from customers where Cus_UsName = '{}'".format(current_user)
                mc.execute(Query_NEBalance)
                for x in mc:
                    if int(MT_Amount) > x[1]:
                        frame_MT.destroy()
                        Frame_Warning = customtkinter.CTkFrame(window)
                        Frame_Warning.pack()
                        Warn_Label = customtkinter.CTkLabel(Frame_Warning, text="Insufficient Balance", font=("Times New Roman", 25, 'bold'), text_color="Red")
                        Warn_Label.pack()
                        def Go_Back():
                            Frame_Warning.destroy()
                            Money_Transfer()
                        Go_Back_Type = customtkinter.CTkButton(Frame_Warning,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                        Go_Back_Type.pack(pady = 20)
                        return  

                Query_IUser = "select * from customers where Cus_UsName = '{}'".format(MT_User)
                mc.execute(Query_IUser)
                Output_IUser = mc.fetchone()

                if Output_IUser:
                    Query_Recevie = "update customers set Cus_Balance = Cus_Balance + {} where Cus_UsName = '{}' ".format(MT_Amount, MT_User)
                    mc.execute(Query_Recevie)
                    db.commit()

                    Query_Send = "update customers set Cus_Balance = Cus_Balance - {} where Cus_UsName = '{}' ".format(MT_Amount, current_user)
                    mc.execute(Query_Send)
                    db.commit()

                    Query_Send_Update = "insert into transactions(Cus_UsName,transaction_type,trans_money,trans_Recevier) values('{}','{}',{},'{}')".format(current_user, TType_Send, MT_Amount,MT_User)
                    mc.execute(Query_Send_Update)
                    db.commit()


                    Query_Send_Update = "insert into transactions(trans_Recevier,transaction_type,trans_money,Cus_UsName) values('{}','{}',{},'{}')".format(current_user, TType_Recevie, MT_Amount,MT_User)
                    mc.execute(Query_Send_Update)
                    db.commit()


                    frame_Send = customtkinter.CTkFrame(window)
                    frame_Send.pack()

                    Transaction_Done = customtkinter.CTkLabel(frame_Send, text="Transaction successfully Done", font=("Times New Roman", 25, 'bold'), text_color="Green")
                    Transaction_Done.pack()

                    pygame.mixer.init()
                    Transaction_Done_SFX = pygame.mixer.Sound("SFX\\Transaction Done SFX.mp3")
                    Transaction_Done_SFX.play()
                    

            
                    Exit_MoneyTransfer = customtkinter.CTkButton(frame_Send,text = "Exit",command=Exit,fg_color="red",hover_color="red",text_color="white")
                    Exit_MoneyTransfer.pack(pady = 20)
                else:
                    frame_MT.destroy()
                    frame_IUser = customtkinter.CTkFrame(window)
                    frame_IUser.pack()
                    Label_Nope_IUser = customtkinter.CTkLabel(frame_IUser, text="User " + MT_User + " NOT found", font=("Times New Roman", 25, 'bold'), text_color="Red")
                    Label_Nope_IUser.pack()
                    def Go_Back():
                        frame_IUser.destroy()
                        Money_Transfer()
                    Go_Back_Type = customtkinter.CTkButton(frame_IUser,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                    Go_Back_Type.pack(pady = 20)
                    return  


            frame_MT = customtkinter.CTkFrame(window)
            frame_MT.pack()

            Entry_MT = customtkinter.CTkEntry(frame_MT, placeholder_text="Receiver", font=("Bodoni MT", 25))
            Entry_MT.pack(padx = 10)

            Entry_Amount_MT = customtkinter.CTkEntry(frame_MT, placeholder_text="Amount", font=("Bodoni MT", 25))
            Entry_Amount_MT.pack(pady = 20,padx = 10)

            Button_MT = customtkinter.CTkButton(frame_MT, text="Send", command=Send, corner_radius=32, fg_color="#FFD700", hover_color="#FFD700", text_color="black")
            Button_MT.pack(padx = 10)

            def Go_Back():
                Button_SFX()
                frame_MT.destroy()
                Home_Screen()
            Go_Back_Type = customtkinter.CTkButton(frame_MT,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
            Go_Back_Type.pack(pady = 20)

    # ========================================================= Money Transfer ========================================================================

    #==========================================================  ATM =========================================================================

        def Withdraw_Deposit():
            Button_SFX()
            Frame_Home_Screen.destroy()
            Frame_ATM = customtkinter.CTkFrame(window)
            Frame_ATM.pack()

            def withdrawl():
                Button_SFX()
                Frame_ATM.destroy()
                Frame_Withdrawl = customtkinter.CTkFrame(window)
                Frame_Withdrawl.pack()

                def Withdrawl_Func():
                    Button_SFX()
                    Amount = int(Withdrawl_Amount.get())
                    if Amount % 500 != 0 :
                        Label_500 = customtkinter.CTkLabel(Frame_Withdrawl,text = "Sorry This ATM Right now can only \nProduce 500 Rupee notes",
                                                           font=("Times New Roman", 25, 'bold'),text_color= "#FFBF00")
                        Label_500.pack()
                    else:
                        Frame_Withdrawl.destroy()
                        Q = "select * from customers where Cus_UsName = '{}'".format(current_user)
                        mc.execute(Q)
                        for x in mc:
                            print()
                        if Amount > x[1]:
                            Frame_Withdrawl.destroy()
                            Frame_Warning = customtkinter.CTkFrame(window)
                            Frame_Warning.pack()
                            Warn_Label = customtkinter.CTkLabel(Frame_Warning,text = "InSufficiant Balance",font=("Times New Roman", 25, 'bold'), text_color="Red")
                            Warn_Label.pack()
                            def Exit_func():
                                Frame_Warning.destroy()
                                withdrawl()

                            Go_Back_Withdraw = customtkinter.CTkButton(Frame_Warning,text = "Go Back",command = Exit_func,corner_radius=32,
                                                fg_color="#FFD700",
                                                hover_color="#FFD700",
                                                text_color="black")
                            Go_Back_Withdraw.pack(pady = 20)

                        else:
                            TType = "Withdrawl"
                            Recevie_user = "Self"
                            Query_Withdraw = "update customers set Cus_Balance = Cus_Balance - {} where Cus_UsName = '{}'".format(Amount,current_user)
                            mc.execute(Query_Withdraw)
                            db.commit()

                            Q2 = "insert into transactions(Cus_UsName,transaction_type,trans_money,trans_Recevier) values('{}','{}',{},'{}')".format(current_user,TType,Amount,Recevie_user)
                            mc.execute(Q2)
                            db.commit()


                            Bye_Label = customtkinter.CTkLabel(window,text = "Transaction Successful",font=("Times New Roman", 25, 'bold'),text_color="#FFD700")
                            Bye_Label.pack(pady = 20)
                            def Withdraw_Money():
                                
                                WHITE = (255,255,255)
                                pygame.init()
                                pygame.display.set_caption("ATM Money Dispenser")
                                
                                # Load and scale images
                                WD_Slot = pygame.image.load("ATM/Withdraw slot.jpg")
                                WD_Slot = pygame.transform.scale(WD_Slot, (400, 200))
                                FH_Rs = pygame.image.load("ATM/500-Rupee-Note.jpg")
                                FH_Rs = pygame.transform.scale(FH_Rs, (300, 150))
                                #FH_Rs = pygame.transform.rotate(FH_Rs,90)
                                Rup_width,Rup_height = FH_Rs.get_size()

                                # Initial settings
                                def Money_Remove():
                                    global WIN
                                    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
                                    pygame.init()
                                    pygame.mixer.init()
                                    Cash_SFX = pygame.mixer.Sound("SFX\\Cash Sound.mp3")
                                    Cash_SFX.play()
                                    time.sleep(4)
                                    pygame.mixer.init()
                                    Arrow_Down_SFX = pygame.mixer.Sound("SFX\\Withdraw SFX.mp3")
                                    Arrow_Down_SFX.play()
                                    

        
                                    WD_Slot_Cut = pygame.image.load("ATM\\WD_Slot Cut.jpg")
                                    WD_Slot_Cut = pygame.transform.scale(WD_Slot_Cut, (400, 110))
                                    Slot_width, Slot_height = WD_Slot.get_size()


                                    def draw_window():
                                        y =  0
                                        WIN.fill(WHITE)
                                        WIN.blit(WD_Slot, (250, 100))
                                        def Print(y):
                                            for num in range(Amount//500):
                                                WIN.blit(FH_Rs, (Rup_rect.x, Rup_rect.y + y))
                                                y += 20
                                        Print(y)
                                        WIN.blit(WD_Slot_Cut, (250, 70))
                                        pygame.display.update()

                                    def card_movement(keys_pressed):
                                        if keys_pressed[pygame.K_UP]:
                                            if Rup_rect.y >= 15 + Slot_height / 2 and Rup_rect.y >= 0:
                                                Rup_rect.y -= 1
                                        if keys_pressed[pygame.K_DOWN]:
                                            Rup_rect.y += 1

                                    def main():
                                        global Rup_rect
                                        Rup_rect = pygame.Rect((305,  15 + Slot_height / 2, Rup_width,Rup_height))
                                        clock = pygame.time.Clock()
                                        run = True
                                        while run:

                                            clock.tick(60)
                                            for event in pygame.event.get():
                                                if event.type == pygame.QUIT:
                                                    run = False
                                                    pygame.quit()
                                                    sys.exit()

                                            if not (Rup_rect.y <= 120 + Slot_height / 2):
                                                pygame.mixer.music.stop()
                                                run = False
                                
                                            keys_pressed = pygame.key.get_pressed()
                                            card_movement(keys_pressed)
                                            draw_window()   
                                        pygame.quit() 
                                        
                                    main()
                                Money_Remove()
                            Withdraw_Money()
                            
                            Exit_Withdraw = customtkinter.CTkButton(window,text = "Exit",command=Exit,fg_color="red",hover_color="red",text_color="white")
                            Exit_Withdraw.pack(pady = 20)   

                Withdrawl_Amount = customtkinter.CTkEntry(Frame_Withdrawl,placeholder_text="Amount",font=("Bodoni MT", 25))
                Withdrawl_Amount.pack(pady = 20,padx = 20)

                Withdrawl_Submit = customtkinter.CTkButton(Frame_Withdrawl,text = "Submit",command = Withdrawl_Func,corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black")
                Withdrawl_Submit.pack(pady = 20,padx = 20)
                def Go_Back():
                    Button_SFX()
                    Frame_Withdrawl.destroy()
                    Withdraw_Deposit()
                Go_Back_Withdraw2 = customtkinter.CTkButton(Frame_Withdrawl,text = "Go Back",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                Go_Back_Withdraw2.pack(pady = 20,padx = 20)

            def deposit():
                Button_SFX()
                Frame_ATM.destroy()
                
                WHITE = (255,255,255)
                pygame.init()
                pygame.display.set_caption("ATM Money Dispenser")
                
                # Load and scale images
                Add_Button = pygame.image.load("ATM\\ADD Button.png")
                Remove_Button = pygame.image.load("ATM\\REMOVE Button.png")
                Add_Button = pygame.transform.scale(Add_Button,(150,150))
                Remove_Button = pygame.transform.scale(Remove_Button,(150,150))

                Add_Rect = pygame.Rect((10,340,150,150))
                Remove_Rect = pygame.Rect((740,340,150,150))

                WD_Slot = pygame.image.load("ATM/Deposit Slot.jpg")
                WD_Slot = pygame.transform.scale(WD_Slot, (400, 200))
                FH_Rs = pygame.image.load("ATM/500-Rupee-Note.jpg")
                FH_Rs = pygame.transform.scale(FH_Rs, (300, 150))
                #FH_Rs = pygame.transform.rotate(FH_Rs,90)
                Rup_width,Rup_height = FH_Rs.get_size()

                # Initial settings
                def Money_Add():
                    global WIN
                    WIN = pygame.display.set_mode((WIDTH, HEIGHT))
                    pygame.init()
                    pygame.mixer.init()
                    Arrow_Down_SFX = pygame.mixer.Sound("SFX\\Deposit SFX.mp3")
                    Arrow_Down_SFX.play()

                
                    WD_Slot_Cut = pygame.image.load("ATM\\WD_Slot Cut.jpg")
                    WD_Slot_Cut = pygame.transform.scale(WD_Slot_Cut, (400, 110))
                    Slot_width, Slot_height = WD_Slot.get_size()

        
                    def draw_window(Amount):
                        y =  0
                        WIN.fill(WHITE)
                        
                        WIN.blit(WD_Slot, (250, 100))
                        def Print(y):
                            #if (Amount//500) > 5:
                                #img = Card_Font.render("Can Only Deposit upto 2500",True,(0,0,0))
                                #WIN.blit(img, (250, 10))
                            #else:
                            for num in range(Amount//500):
                                WIN.blit(FH_Rs, (Rup_rect.x, Rup_rect.y + y))
                                y += 20
                        Print(y)
                        WIN.blit(WD_Slot_Cut, (250, 70))
                        WIN.blit(Add_Button,(10,340))
                        WIN.blit(Remove_Button,(740,340))
                        pygame.display.update()

                    def card_movement(keys_pressed):
                        if keys_pressed[pygame.K_UP]:
                            if Rup_rect.y >= 15 + Slot_height / 2 and Rup_rect.y >= 0:
                                Rup_rect.y -= 1
                        if keys_pressed[pygame.K_DOWN]:
                            Rup_rect.y += 1

                    def main():
                        global Rup_rect
                        global Amount
                        Amount = 0
                        Rup_rect = pygame.Rect((305, Slot_height / 2 + 200, Rup_width,Rup_height))
                        clock = pygame.time.Clock()
                        run = True
                        while run:

                            clock.tick(60)
                            for event in pygame.event.get():
                                if event.type == pygame.QUIT:
                                    run = False
                                    pygame.quit()
                                    sys.exit()

                                if event.type == pygame.MOUSEBUTTONDOWN:
                                    if Add_Rect.collidepoint(event.pos):
                                        Amount += 500
                                        
                                    elif Remove_Rect.collidepoint(event.pos):
                                        Amount -= 500
                                        
                            One_Note = 38
                            if Rup_rect.y <= One_Note + Slot_height / 2:
                                for x in range(5):
                                    Rup_rect.y -= 10
                                run = False
                                Cash_SFX = pygame.mixer.Sound("SFX\\Cash Sound.mp3")
                                Cash_SFX.play()
                                time.sleep(4)
                                pygame.mixer.init()
                
                            keys_pressed = pygame.key.get_pressed()
                            card_movement(keys_pressed)
                            draw_window(Amount)   
                        pygame.quit()
                        
                    main()
                Money_Add()
            

        
                TType = "Deposit"
                Query_Deposit = "update customers set Cus_Balance = Cus_Balance +{} where Cus_UsName = '{}'".format(Amount,current_user)
                mc.execute(Query_Deposit)
                db.commit()

                Q2 = "insert into transactions(Cus_UsName,transaction_type,trans_money) values('{}','{}',{})".format(current_user,TType,Amount)
                mc.execute(Q2)
                db.commit()


  
                Bye2_Label = customtkinter.CTkLabel(window,text = "Transaction Successful",font=("Times New Roman", 25, 'bold'),text_color="#FFD700")
                Bye2_Label.pack(pady = 20)     
                Exit_Withdraw = customtkinter.CTkButton(window,text = "Exit",command=Exit,fg_color="red",hover_color="red",text_color="white")
                Exit_Withdraw.pack(pady = 20)      
                
                
                

            Withdraw_Button = customtkinter.CTkButton(Frame_ATM,text = 'Withdrawl',command = withdrawl,corner_radius=32,
                                                fg_color="#FFD700",
                                                hover_color="#FFD700",
                                                text_color="black")
            Withdraw_Button.pack(pady = 20)

            Deposit_Button = customtkinter.CTkButton(Frame_ATM,text = 'Deposit',command = deposit,corner_radius=32,
                                                fg_color="#FFD700",
                                                hover_color="#FFD700",
                                                text_color="black")
            Deposit_Button.pack(pady = 10)
            def Go_Back():
                Button_SFX()
                Frame_ATM.destroy()
                Home_Screen()
            Go_Back_Type = customtkinter.CTkButton(Frame_ATM,text = "Go Back to Home_Screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
            Go_Back_Type.pack(pady = 20)
            
    #==========================================================  ATM  =========================================================================

    #==========================================================  Check Balance  =========================================================================
        def Check_Balance():
            Button_SFX()
            Frame_Home_Screen.destroy()

            def Check_Pin():
                
                Button_SFX()
                cPass = Entry_Password.get()

                Frame_Balance.destroy()
                Check_Button.destroy()

                
                Frame_Check = customtkinter.CTkFrame(window)
                Frame_Check.pack(pady = 50,padx = 20)

                Q_execute = "SELECT * FROM customers WHERE Cus_Passwd= {} and Cus_UsName = '{}'".format(cPass,current_user)
                mc.execute(Q_execute)
                result = mc.fetchone()
                for x in mc:
                    pass
                
                if result:
                    Query_Check_Balance = "SELECT Cus_Balance FROM customers WHERE Cus_UsName = %s"
                    mc.execute(Query_Check_Balance, (current_user,))
                    bal1 = mc.fetchone()
                    for x in bal1:
                        Balance = bal1[0]
                        CB_Label = customtkinter.CTkLabel(Frame_Check,text = "Current Balance: " + str(Balance),font = ("Times New Roman",30))
                        CB_Label.pack(padx = 20 ,pady = 20)
                    def Go_Back():
                        Button_SFX()
                        Frame_Check.destroy()
                        Home_Screen()
                    Go_Back_Type = customtkinter.CTkButton(Frame_Check,text = "Go Back to Home Screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                    Go_Back_Type.pack(padx = 20 ,pady = 20)

                else:
                    Check_Button.destroy()
                    Label_Nope = customtkinter.CTkLabel(master=Frame_Check,
                                                        text="Sorry UPI Pin is Incorrect",
                                                        font=("Times New Roman", 25, 'bold'), text_color="Red")
                    Label_Nope.pack(pady=30,padx = 20)
                    def Go_Back():
                        Button_SFX()
                        Frame_Check.destroy()
                        Check_Balance()
                    Go_Back_Type = customtkinter.CTkButton(Frame_Check,text = "Retry",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
                    Go_Back_Type.pack(pady = 20)                


            Frame_Balance = customtkinter.CTkFrame(window)
            Frame_Balance.pack(pady = 50)

            Entry_Password = customtkinter.CTkEntry(Frame_Balance, placeholder_text="UPI Pin",
                                                font=("Bodoni MT", 25), show='*')  
            Entry_Password.pack(pady=20, padx=60)

            Check_Button = customtkinter.CTkButton(Frame_Balance, text="Check", command=Check_Pin,
                                                    corner_radius=32,
                                                    fg_color="#FFD700",
                                                    hover_color="#FFD700",
                                                    text_color="black")
            Check_Button.pack(pady=10, padx=0)
            def Go_Back():
                Button_SFX()
                Frame_Balance.destroy()
                Home_Screen()
            Go_Back_Type = customtkinter.CTkButton(Frame_Balance,text = "Go Back to Home_Screen",command=Go_Back,fg_color="red",hover_color="red",text_color="white")
            Go_Back_Type.pack(pady = 20)

            
    #==========================================================  Check Balance  =========================================================================

    #=================================================Change Pin=========================================================
        def Pin_Change():
            Button_SFX()
            Frame_Home_Screen.destroy()  
            def Change():
                Button_SFX()
                Pin_Changed = Entry_Pin.get()
                Frame_PinChange.destroy()
                Q_Change = "update customers set Cus_Passwd = '{}' where Cus_UsName = '{}'".format(Pin_Changed,current_user)
                mc.execute(Q_Change)
                db.commit()
                Done_Label = customtkinter.CTkLabel(window,text = "Successfully Changed!",font=("Times New Roman", 25, 'bold'))
                Done_Label.pack()
                def Go_back():
                    Button_SFX()
                    Done_Label.destroy()
                    Exit_PinChange.destroy()
                    Home_Screen()
                Exit_PinChange = customtkinter.CTkButton(window,text = "Go Back to Home_Screen",command=Go_back,fg_color="red",hover_color="red",text_color="white")
                Exit_PinChange.pack(pady = 20)     
            Frame_PinChange = customtkinter.CTkFrame(window)
            Frame_PinChange.pack(pady = 20)
            Entry_Pin = customtkinter.CTkEntry(Frame_PinChange,placeholder_text= "New UPI Pin",font=("Bodoni MT", 25))
            Entry_Pin.pack(pady = 20)
            Sub_Button = customtkinter.CTkButton(Frame_PinChange,text = "Change ",command= Change,
                                                corner_radius=32,
                                                fg_color="#FFD700",
                                                hover_color="#FFD700",
                                                text_color="black")
            Sub_Button.pack(pady = 20)       
        
    #=================================================My Profile=========================================================

    #=================================================Home_Screen Buttons======================================================
        MT_Button = customtkinter.CTkButton(master=Frame_Home_Screen, text="Money Transfer",corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black",
                                            command = Money_Transfer )
        TH_Button = customtkinter.CTkButton(master=Frame_Home_Screen, text="Bank Statement",corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black",
                                            command= Transaction_History)
        Balance_Button = customtkinter.CTkButton(master=Frame_Home_Screen, text="Balance Enquiry",corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black",
                                            command=Check_Balance)
        ATM_Button = customtkinter.CTkButton(master=Frame_Home_Screen, text="Withdraw or Deposit",corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black",
                                            command= Withdraw_Deposit)
        My_Profile_Button = customtkinter.CTkButton(Frame_Home_Screen,text='Change Pin',corner_radius=32,
                                            fg_color="#FFD700",
                                            hover_color="#FFD700",
                                            text_color="black",
                                            command= Pin_Change)
        Exit_Button = customtkinter.CTkButton(Frame_Home_Screen,text='Exit',fg_color="red",hover_color="red",text_color="white",command= Exit)
        


        MT_Button.place(x = 125,y=40)
        Balance_Button.place(x =30,y = 112)
        ATM_Button.place(x = 220,y=112)
        My_Profile_Button.place(x = 30,y=178)
        TH_Button.place(x = 220,y=178)
        Exit_Button.place(x= 125,y=244)

    Home_Screen()
    window.mainloop()
    # =========================================================Home_Screen System For Sign Up===================================================================


# Initialize Pygame
pygame.init()
pygame.font.init()

# Screen dimensions and setup
WIDTH, HEIGHT = 900, 500

pygame.display.set_caption("Insert Your Card")

# Colors
Steel = (117, 119, 123)
Black = (0, 0, 0)
White = (255, 255, 255)

Card_Insert_SFX = pygame.mixer.Sound("SFX\\Card Inserted Sound.mp3")
Button_Click_SFX = pygame.mixer.Sound("SFX\\Click button SFX.mp3")

# Load images
try:
    Card = pygame.image.load("Card Generation\\Card.jpg")
    Chip = pygame.image.load("Card Generation\\Chip.png")
    Background = pygame.image.load("Card Generation\\Background.jpg")
except pygame.error as e:
    messagebox.showerror("Image Loading Error", f"Error loading images: {e}")
    sys.exit()

Card = pygame.transform.scale(Card, (285, 177))
Background = pygame.transform.scale(Background, (WIDTH, HEIGHT))
Chip = pygame.transform.rotate(pygame.transform.scale(Chip, (20, 30)), 90)
Card_width, Card_height = Card.get_size()

# Font setup


# Main window setup
root = customtkinter.CTk()
root.title("Card Generator")
root.geometry("400x300")

def draw_text_to_surface(surface, text, x, y):
    img = Card_Font.render(text, True, White)
    surface.blit(img, (x, y))

def save_card(username,cAccNum):

    # Create a new surface with the card image
    card_surface = pygame.Surface((Card_width, Card_height))
    card_surface.blit(Card, (0, 0))
    bank_name = "Vaultastic"

    # Add the text to the card surface
    text_x, text_y = 20, 20
    draw_text_to_surface(card_surface, cAccNum, text_x, text_y + 60)
    draw_text_to_surface(card_surface, bank_name, 0, 0)
    draw_text_to_surface(card_surface,"Rupay",text_x + 175 ,text_y + 110)
    draw_text_to_surface(card_surface,"Debit Card",text_x + 175 ,text_y + 135)
    draw_text_to_surface(card_surface,current_user,text_x,text_y + 110)
    card_surface.blit(Chip, (20, text_y + 30))

    # Ensure unique filename and save the card surface to a file
    base_filename = "Card"
    extension = ".png"
    os.makedirs("Cards", exist_ok=True)
    filename = f"Cards/{base_filename}_{username}{extension}"
    pygame.image.save(card_surface, filename)

    # Insert card into database
    Q_insert = "Insert into customers(Cus_AccNum,Cus_Passwd,Cus_UsName) values('{}','{}','{}')".format(cAccNum,cPass,current_user)
    mc.execute(Q_insert)
    db.commit()

    # Load and rotate the saved card image
    Insert_Card = pygame.image.load(filename)
    Insert_Card = pygame.transform.rotate(Insert_Card, 270)
    
    return Insert_Card

def yes():
    global Done_Card
    Button_Click_SFX.play()
    Frame1.destroy()
    def Insert():
        
        global current_user
        current_user = username_entry.get()
        
        Button_Click_SFX.play()
        global WIN
        global Insert_Card
        
        pygame.init()
        try:
            Insert_Card = pygame.image.load("Cards/Card_"+ current_user+".png")
            Insert_Card = pygame.transform.rotate(Insert_Card, 270)
        except:
            Label_Invail1 = customtkinter.CTkLabel(Frame_Yes,text = "Wrong Username",text_color= "#FFBF00",font=("Times New Roman", 20, 'bold'))
            Label_Invail1.pack()
        else:
            
               
            
            WIN = pygame.display.set_mode((WIDTH, HEIGHT))
        # Load other images and settings
            Slot = pygame.image.load("Card Generation\\Slot.png")
            Slot_Cut = pygame.image.load("Card Generation\\Slot Cut.png")
            Slot_width, Slot_height = Slot.get_size()
            Slot_redid = pygame.transform.scale(Slot_Cut, (302, 84))

            def draw_window():
                WIN.blit(Background,(0,0))
                WIN.blit(Slot, (300, 100))
                WIN.blit(Insert_Card, (card_rect.x, card_rect.y))
                WIN.blit(Slot_redid, (300, 70))
                pygame.display.update()

            def card_movement(keys_pressed):
                if keys_pressed[pygame.K_UP]:
                    if card_rect.y >= 15 + Slot_height / 2 and card_rect.y >= 0:
                        card_rect.y -= 1
                        
                if keys_pressed[pygame.K_DOWN]:
                    if card_rect.y <= HEIGHT:
                        card_rect.y += 1
                        

            def main():
                global card_rect
                card_rect = pygame.Rect((365, 300, Card_width, Card_height))
                clock = pygame.time.Clock()
                run = True
                pygame.mixer.init()
                Arrow_Up_SFX = pygame.mixer.Sound("SFX\\Up Card SFX.mp3")
                Arrow_Up_SFX.play()
                while run:
                    clock.tick(60)
                    for event in pygame.event.get():
                        if event.type == pygame.QUIT:
                            run = False
                            pygame.quit()
                            sys.exit()
                    if card_rect.y <= 15 + Slot_height / 2:
                        Card_Insert_SFX.play()
                        run = False
                    keys_pressed = pygame.key.get_pressed()
                    card_movement(keys_pressed)
                    draw_window()
            main()
            time.sleep(1)
            pygame.quit()
            pygame.mixer.init()

            Welcome_SFX = pygame.mixer.Sound("SFX\\Welcome.mp3")
            Welcome_SFX.play()
            ATM()
            

            
    Frame_Yes = customtkinter.CTkFrame(root)
    Frame_Yes.pack()
    username_entry = customtkinter.CTkEntry(Frame_Yes,placeholder_text="Username",font=("Bodoni MT", 25))
    username_entry.pack(pady=5)
    Done_Card = customtkinter.CTkButton(Frame_Yes,text = "Insert Your Card",command=Insert,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
    Done_Card.pack(pady = 5)

    

def generate():
    Button_Click_SFX.play()
    Frame1.destroy()
    global current_user

    def Generate():
        Button_Click_SFX.play()
        global current_user
        global cAccNum
        global cPass
        current_user = username_entry.get()
        
        q_add = "select * from customers where Cus_UsName = '{}'".format(current_user)
        mc.execute(q_add)
        result = mc.fetchone()
        if result is not None:
            Frame_Yes.destroy()
            def Retry():
                Label_InVaild.destroy()
                Retry_Button.destroy()
                generate()
                
            Label_InVaild = customtkinter.CTkLabel(root,text = "Username Not Avaiable \n This Can occur if someone already have the same username",
                                                   font=("Times New Roman", 20, 'bold'))
            Label_InVaild.pack(pady = 20,padx = 10)
            Retry_Button = customtkinter.CTkButton(root,text = "Retry",command= Retry,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
            Retry_Button.pack(pady = 10)
           
        else:
            
            cPass = pin_entry.get()
            cAccNum = ''
            for num in range(16):
                numb = str(random.randrange(0,9))
                cAccNum += numb
                
            try:
                int(cPass)
            except:
                Frame_Yes.destroy()
                def Retry1():
                    Label_Pass.destroy()
                    Retry_Button.destroy()
                    generate()
                Label_Pass = customtkinter.CTkLabel(root,text = "Only 4 Digit Password",font=("Times New Roman", 20, 'bold'),text_color="#FFBF00")
                Label_Pass.pack()
                Retry_Button = customtkinter.CTkButton(root,text = "Retry",command= Retry1,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                Retry_Button.pack(pady = 10)
            else:    
                if int(cPass) < 1000 or int(cPass) > 9999:
                    Label_Pass = customtkinter.CTkLabel(Frame_Yes,text = "Only 4 Digit Password and \nFirst digit should not be 0",font=("Times New Roman", 20, 'bold'),text_color="#FFBF00")
                    Label_Pass.pack()
                else:
                    Frame_Yes.destroy()

                    if not current_user:
                        messagebox.showwarning("Input Error", "Please enter your name.")
                        return
                    
                    save_card(current_user,cAccNum)
                    Frame2 = customtkinter.CTkFrame(root)
                    Label2 = customtkinter.CTkLabel(Frame2, text="Card Successfully Generated",font=("Times New Roman", 25, 'bold'))
                    def Go_Yes():
                        Frame2.destroy()
                        yes()
                    Atm_Button = customtkinter.CTkButton(Frame2, text="Use ATM", command=Go_Yes,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
                    
                    Frame2.pack(pady=20)
                    Label2.pack(pady=5)
                    Atm_Button.pack(pady=5)
                    

    Frame_Yes = customtkinter.CTkFrame(root)
    Frame_Yes.pack()
    username_entry = customtkinter.CTkEntry(Frame_Yes,placeholder_text="Username",font=("Bodoni MT", 25))
    username_entry.pack(pady=5)
    pin_entry = customtkinter.CTkEntry(Frame_Yes,placeholder_text="Set Your UPI Pin",font=("Bodoni MT", 25))
    pin_entry.pack(pady=5)
    Done_Card = customtkinter.CTkButton(Frame_Yes,text = "Generate Your Card",command=Generate,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
    Done_Card.pack(pady = 5)



Frame1 = customtkinter.CTkFrame(root)
Frame1.pack(pady=20)


Label2 = customtkinter.CTkLabel(Frame1, text="Do you have a debit card?",font=("Times New Roman", 25, 'bold'))
Yes_Button = customtkinter.CTkButton(Frame1, text="Yes", command=yes,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")
Generate_Button = customtkinter.CTkButton(Frame1, text="Generate", command=generate,corner_radius=32,fg_color="#FFD700",hover_color="#FFD700",text_color="black")


Label2.pack(pady=10,padx = 10)
Yes_Button.pack(pady=5)
Generate_Button.pack(pady=5)

root.mainloop()


