from tkinter import *
def Train():
    """GUI"""
    import tkinter as tk
    import numpy as np
    import pandas as pd

    from sklearn.decomposition import PCA
    from sklearn.preprocessing import LabelEncoder

    root = tk.Tk()

    root.geometry("800x850+250+5")
    root.title("Machine Learning Based Predicting animal disease ")
    root.configure(background="deeppink4")
    
    anorexia = tk.IntVar()
    abdominalpain = tk.IntVar()
    anaemia = tk.IntVar()
    acetone = tk.IntVar()
    aggression = tk.IntVar()
    coughing = tk.IntVar()
    discomfort = tk.IntVar()
    dehydration= tk.IntVar()
    fever= tk.IntVar()
    jaundice = tk.IntVar()
    swelling = tk.IntVar()
    saliva = tk.IntVar()
    vomiting = tk.IntVar()
    weakness=tk.IntVar()
   
    
    #===================================================================================================================
    def Detect():
        e1= anorexia.get()
        print(e1)
        e2=abdominalpain.get()
        print(e2)
        e3= anaemia.get()
        print(e3)
        e4=acetone.get()
        print(e4)
        e5=aggression.get()
        print(e5)
        e6=coughing.get()
        print(e6)
        e7=discomfort.get()
        print(e7)
        e8=dehydration.get()
        print(e8)
        e9=fever.get()
        print(e9)
        e10=jaundice.get()
        print(e10)
        e11=swelling.get()
        print(e11)
        e12=saliva.get()
        print(e12)
        e13=vomiting.get()
        print(e13)
        e14=weakness.get()
        print(e14)
        
        
        #########################################################################################
        
        from joblib import dump , load
        a1=load('SVM_model.joblib')
        v= a1.predict([[e1, e2, e3, e4, e5, e6, e7, e8, e9,e10, e11, e12, e13, e14]])
        print(v)
        if v[0]==1:
            print("mastitis")
            yes = tk.Label(root,text="mastitis",background="green",foreground="white",font=('times', 20, ' bold '),width=19)
            yes.place(x=600,y=500)
                     
        elif v[0]==2:
            print("blackleg")
            no = tk.Label(root, text="blackleg", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
            
        elif v[0]==3:
            print("bloat")
            no = tk.Label(root, text="bloat", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==4:
            print("coccidiosis")
            no = tk.Label(root, text="coccidiosis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==5:
            print("cryptosporidiosis")
            no = tk.Label(root, text="cryptosporidiosis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==6:
            print("displaced_abomasum")
            no = tk.Label(root, text="displaced_abomasum", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==7:
            print("gut_worms")
            no = tk.Label(root, text="gut_worms", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==8:
            print("listeriosis")
            no = tk.Label(root, text="listeriosis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==9:
            print("liver_fluke")
            no = tk.Label(root, text="liver_fluke", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==10:
            print("necrotic_enteritis")
            no = tk.Label(root, text="necrotic_enteritis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==11:
            print("peri_weaning_diarrhoea")
            no = tk.Label(root, text="peri_weaning_diarrhoea", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==12:
            print("rift_valley_fever")
            no = tk.Label(root, text="rift_valley_fever", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==13:
            print("rumen_acidosis")
            no = tk.Label(root, text="rumen_acidosis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==14:
            print("traumatic_reticulitis")
            no = tk.Label(root, text="traumatic_reticulitis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
            
        elif v[0]==15:
            print("calf_diphtheria")
            no = tk.Label(root, text="calf_diphtheria", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==16:
            print("foot_rot")
            no = tk.Label(root, text="foot_rot", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==17:
            print("foot_and_mouth")
            no = tk.Label(root, text="foot_and_mouth", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==18:
            print("ragwort_poisoning")
            no = tk.Label(root, text="ragwort_poisoning", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==19:
            print("wooden_tongue")
            no = tk.Label(root, text="wooden_tongue", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==20:
            print("infectious_bovine_rhinotracheitis")
            no = tk.Label(root, text="infectious_bovine_rhinotracheitis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==21:
            print("acetonaemia")
            no = tk.Label(root, text="acetonaemia", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==22:
            print("fatty_liver_syndrome")
            no = tk.Label(root, text="fatty_liver_syndrome", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==23:
            print("calf_pneumonia")
            no = tk.Label(root, text="calf_pneumonia", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==24:
            print("schmallen_berg_virus")
            no = tk.Label(root, text="schmallen_berg_virus", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        elif v[0]==25:
            print("trypanosomosis")
            no = tk.Label(root, text="trypanosomosis", background="green", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
        
           
        else:
            print("fog_fever")
            no = tk.Label(root, text="fog_fever", background="red", foreground="white",font=('times', 20, ' bold '),width=19)
            no.place(x=600, y=500)
            


    l1=tk.Label(root,text="anorexia",background="olive",font=('times', 20, ' bold '),width=15)
    l1.place(x=5,y=5)
    anorexia=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=anorexia)
    anorexia.place(x=400,y=1)

    l2=tk.Label(root,text="abdominalpain",background="olive",font=('times', 20, ' bold '),width=15)
    l2.place(x=5,y=50)
    abdominalpain=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=abdominalpain)
    abdominalpain.place(x=400,y=50)

    l3=tk.Label(root,text="anaemia",background="olive",font=('times', 20, ' bold '),width=15)
    l3.place(x=5,y=100)
    anaemia=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=anaemia)
    anaemia.place(x=400,y=100)
    
    l4=tk.Label(root,text="acetone",background="olive",font=('times', 20, ' bold '),width=15)
    l4.place(x=5,y=150)
    acetone=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=acetone)
    acetone.place(x=400,y=160)

    l5=tk.Label(root,text="aggression",background="olive",font=('times', 20, ' bold '),width=15)
    l5.place(x=5,y=200)
    aggression=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=aggression)
    aggression.place(x=400,y=200)

    l6=tk.Label(root,text="coughing",background="olive",font=('times', 20, ' bold '),width=15)
    l6.place(x=5,y=250)
    coughing=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=coughing)
    coughing.place(x=400,y=250)

    l7=tk.Label(root,text="discomfort",background="olive",font=('times', 20, ' bold '),width=15)
    l7.place(x=5,y=300)
    discomfort=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=discomfort)
    discomfort.place(x=400,y=300)

    l8=tk.Label(root,text="dehydration",background="olive",font=('times', 20, ' bold '),width=15)
    l8.place(x=5,y=350)
    dehydration=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=dehydration)
    dehydration.place(x=400,y=350)

    l9=tk.Label(root,text="fever",background="olive",font=('times', 20, ' bold '),width=15)
    l9.place(x=5,y=400)
    fever=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=fever)
    fever.place(x=400,y=400)

    l10=tk.Label(root,text="jaundice",background="olive",font=('times', 20, ' bold '),width=15)
    l10.place(x=5,y=450)
    jaundice=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=jaundice)
    jaundice.place(x=400,y=450)

    l11=tk.Label(root,text="swelling",background="olive",font=('times', 20, ' bold '),width=15)
    l11.place(x=5,y=500)
    swelling=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=swelling)
    swelling.place(x=400,y=500)

    l12=tk.Label(root,text="saliva",background="olive",font=('times', 20, ' bold '),width=15)
    l12.place(x=5,y=550)
    saliva=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=saliva)
    saliva.place(x=400,y=550)

    l13=tk.Label(root,text="vomiting",background="olive",font=('times', 20, ' bold '),width=15)
    l13.place(x=5,y=600)
    vomiting=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=vomiting)
    vomiting.place(x=400,y=600)
    
    l14=tk.Label(root,text="weakness",background="olive",font=('times', 20, ' bold '),width=15)
    l14.place(x=5,y=600)
    weakness=tk.Entry(root,bd=2,width=5,font=("TkDefaultFont", 20),textvar=weakness)
    weakness.place(x=400,y=600)


    
    
    button1 = tk.Button(root,text="Submit",command=Detect,font=('times', 20, ' bold '),width=10)
    button1.place(x=650,y=400)


    root.mainloop()

Train()