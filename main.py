from PIL import ImageFont, Image, ImageDraw
import os
from tkinter import Tk, Button
from tkinter import filedialog

folder= ""

#################################### function #####################################

def browse_folder():
    directory= filedialog.askdirectory()
    if directory:
        global folder
        folder += directory

def confirm():
    window.destroy()

####################################### Tk ########################################

window= Tk()
window.config(padx= 100, pady= 100, bg= "#62f7f5")

button= Button(text= "browse folder", command= browse_folder)
button.pack()
button_confirm= Button(text= "Confirm", command= confirm)
button_confirm.pack()

window.mainloop()

################################### create image ####################################

def create_img(fol, name):
    image_path= fr"{fol}\{name}"
    font_path= "./font/BergstenaScript_PERSONAL_USE_ONLY.otf"
    fills= [(0, 120, 8), (0, 168, 8), (0, 226, 8)]
    first_img= Image.open(image_path)
    img= first_img.resize((1280, 720))
    draw= ImageDraw.Draw(img)
    font= ImageFont.truetype(font_path, size= 40)
    draw.text((80, 30), text= "Good wishes", fill= fills[0], font= font)
    draw.text((130, 70), text= "from", fill= fills[1], font= font)
    draw.text((60, 120), text= "Mohammad", fill= fills[2], font= font)
    img.save(rf"C:\Users\hakim\Desktop\images\{name}")

#########################################################################################

files= os.listdir(folder)
image_files= [file for file in files if file.lower().endswith((".jpeg", ".jpg", ".png"))]
for image in image_files:
    create_img(folder, image)



