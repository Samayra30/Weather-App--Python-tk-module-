from tkinter import *
from tkinter import ttk
import requests

def data_get():
   city = city_name.get()
   data = requests.get("https://api.openweathermap.org/data/2.5/weather?q="+city+"&appid=f4c0beb9cb626bd972c75f2860e70bee").json()
   w_label1.config(text=data["weather"][0]["main"])
   wd_label1.config(text=data["weather"][0]["description"])
   t_label1.config(text=str(data["main"]["temp"]-273.15))
   per_label1.config(text=data["main"]["pressure"])

win = Tk()
win.title("My Weather App")
win.config(bg = "lightblue")
win.geometry("500x550")

name_label = Label(win,text = "SkyCast",font = ("Arial",30,"bold"))
name_label.place(x=25,y=50,height=60,width=450)

list_name = states_of_india = [
    "Andhra Pradesh",
    "Arunachal Pradesh",
    "Assam",
    "Bihar",
    "Chhattisgarh",
    "Goa",
    "Gujarat",
    "Haryana",
    "Himachal Pradesh",
    "Jharkhand",
    "Karnataka",
    "Kerala",
    "Madhya Pradesh",
    "Maharashtra",
    "Manipur",
    "Meghalaya",
    "Mizoram",
    "Nagaland",
    "Odisha",
    "Punjab",
    "Rajasthan",
    "Sikkim",
    "Tamil Nadu",
    "Telangana",
    "Tripura",
    "Uttar Pradesh",
    "Uttarakhand",
    "West Bengal"
]

city_name=StringVar()
com = ttk.Combobox(win,text="",values=list_name,font = ("Arial",20,"bold"),textvariable=city_name)
com.place(x=25,y=120,height=50,width=450)



w_label = Label(win,text = "Current Weather",font = ("Arial",15))
w_label.place(x=25,y=260,height=40,width=210)
w_label1 = Label(win,text = "",font = ("Arial",15))
w_label1.place(x=250,y=260,height=40,width=210)


wd_label = Label(win,text = "Weather Description",font = ("Arial",15))
wd_label.place(x=25,y=330,height=40,width=210)
wd_label1 = Label(win,text = "",font = ("Arial",15))
wd_label1.place(x=250,y=330,height=40,width=210)

t_label = Label(win,text = "Temperature",font = ("Arial",15))
t_label.place(x=25,y=400,height=40,width=210)
t_label1 = Label(win,text = "",font = ("Arial",15))
t_label1.place(x=250,y=400,height=40,width=210)

per_label = Label(win,text = "Pressure",font = ("Arial",15))
per_label.place(x=25,y=470,height=40,width=210)
per_label1 = Label(win,text = "",font = ("Arial",15))
per_label1.place(x=250,y=470,height=40,width=210)

done_button = Button(win,text="Done",font = ("Arial",20,"bold"),command=data_get)
done_button.place(y=190,x=200,height=50,width=100)
win.mainloop()