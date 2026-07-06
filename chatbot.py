import pyautogui
import pyperclip
import time
import webbrowser
from response import reply

link = "https://web.whatsapp.com/" 

webbrowser.open(link)
time.sleep(7)

pyautogui.click(337,489)
time.sleep(4)

while True:
    pyautogui.moveTo(1871,1093,duration=0.5)
    time.sleep(0.3)
   
    pyautogui.dragTo(686,256 , duration=1, button="left")
    pyautogui.hotkey("ctrl","c")
    time.sleep(1)
   
    pyautogui.click(1142,1150)
    time.sleep(0.4)
   
    clipboard = pyperclip.paste()

    try :
        lines = clipboard.splitlines()
        last_line = lines[-1]
    
    except IndexError:
        time.sleep(1)
        continue
    
    prompt = ( f'''
    The following is a WhatsApp conversation.

    {clipboard}

    Reply exactly as Tejas Patil would in a casual WhatsApp chat neatly.
    Keep the reply concise.
    Do not over explain or add any extra text.
    Return only the WhatsApp text message .
    If the reply would require knowledge of Tejas's personal schedule, 
    availability, plans, or preferences that are not explicitly stated in the conversation, 
    do not guess. Instead, reply that you will check or ask a clarifying question.
    ''')
    if "Trivikram45" in last_line:
                
        response = reply(prompt)
        pyperclip.copy(response)

        pyautogui.hotkey("ctrl","v")
        pyautogui.hotkey("Enter")
        
    else :
        time.sleep(7)           