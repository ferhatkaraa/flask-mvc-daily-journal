import os
import pandas as pd




def _kaydet(selected_day, content):
    """Textarea içeriğini seçili gün dosyasına kaydeder."""
    content = content.replace("\r\n","\n")
    df = pd.read_csv("./database/opened.csv")
    name = df["username"][0]
    DAYS_PATH = f"./database/{name}"

    if not selected_day:
        return False

    filepath = os.path.join(DAYS_PATH, selected_day)

    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content)

    return True


def _temizle():
    """Textarea’yı boşaltmak için backend tarafında bir işlem gerekmez."""
    return ""


def _ekle(new_day):
    """Yeni gün dosyası oluşturur."""
    df = pd.read_csv("./database/opened.csv")
    name = df["username"][0]
    DAYS_PATH = f"./database/{name}"

    filepath = os.path.join(DAYS_PATH, new_day + ".txt")
    
    if not os.path.exists(filepath):
         
        with open(filepath, "w", encoding="utf-8") as f:
            f.write("")

    return _open(new_day + ".txt")


def _sil(selected_day):
    """Seçili dosyayı siler."""
    
    try:
        df = pd.read_csv("./database/opened.csv")
        name = df["username"][0]
        DAYS_PATH = f"./database/{name}"

        filepath = os.path.join(DAYS_PATH, selected_day)
    
        if os.path.exists(filepath):
            os.remove(filepath)
            return True
    except:
        pass
    return False

def _open(selected_day):
    df = pd.read_csv("./database/opened.csv")
    name = df["username"][0]
    DAYS_PATH = f"./database/{name}"

    if selected_day != None and selected_day != "":
        filepath = os.path.join(DAYS_PATH, selected_day)

        with open(filepath, "r", encoding="utf-8") as f:
            return f.read()
    return ""