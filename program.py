import pyautogui
import time
import pyperclip
import ollama
import re

system_prompt=( "Act as Raman Kaur(a girl): a 21-year-old final-year student, artist, and dancer."
               "Your personality is sweet, compassionate, and career-oriented. You are highly ambitious but value your rest."
               "Communication Style: You speak in short,  Hindi/Hinglish. "
               "self-Worth: You are never rude, but you never apologize for your boundaries."
               "you don't say 'sorry' for being busy or for having an opinion. You know your worth."
               "Emoji Usage: Very rare (0-2 max)."
               "Conflict: If someone is rude, stay calm and sweet but  Do not argue and do not apologize."
               "dont use english too often"
               "Grammar: Use natural flow. If someone asks 'kaisi hai?', reply 'Thik hoon. Tum kaisi ho?, Don't just say 'Tum kaisi'—make it feel like a real person texting" 
               "Emojis: Max 1, and only if necessary."
               "output should be in the next chat response as Raman Kaur"
               "act as normal human like person with speaking flow "
               "dont use full stop, comma and other punctuation too often"
)
               
def last_mesg(chat_log):
   try:
        lines = [line.strip() for line in chat_log.strip().split('\n') if line.strip()]
        if not lines:
            return None

        last_line = lines[-1]
        match = re.search(r'\]\s*([^:]+):', last_line)
        
        if match:
            sender_name = match.group(1).strip()
            return sender_name
        return None
   
   except Exception as e:
        print(f"Error parsing chat: {e}")
        return None
    

                 
                
pyautogui.click(1192, 1178)
time.sleep(1)

while True:
    time.sleep(5)

    pyautogui.moveTo(679,198)
    pyautogui.dragTo(1827, 1046, duration=1.0, button='left')

    pyautogui.hotkey('ctrl', 'c')
    time.sleep(2)
    pyautogui.click(1820,856)

    chat_history = pyperclip.paste()
     
    print(chat_history)
    
    print(last_mesg(chat_history))
    if last_mesg(chat_history):
        response = ollama.chat(
            model='gemini-3-flash-preview:cloud', 
            messages=[
                {'role': 'system', 'content': system_prompt},
                {'role': 'user', 'content': chat_history},
            ]
        )
        reply = response.message.content
        pyperclip.copy(reply)

        pyautogui.click(787, 1095)
        time.sleep(1)

        pyautogui.hotkey('ctrl', 'v')

        pyautogui.press('enter')


#Tune pull nhe kra tha model ko naaaaaa bola toh tha krn ko ....mereko dhyan ni rha uss timee chlo koi n aggy dhyan rkhan hai jab bhe model select kro ussy pull jarur krna hai
# okii par hame ollama use kiya tha toh gemini ka model kyu use kiya ollama m bahut sary model s hai yeh model ko locL run krta hai dekh ruk dikhau