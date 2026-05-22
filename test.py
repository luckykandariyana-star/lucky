# Valentine Heart + Message in Python
import time

def valentine_heart_and_message():
    heart = [
        "  **     **  ",
        " ****   **** ",
        "****** ******",
        " *********** ",
        "  *********  ",
        "   *******   ",
        "    *****    ",
        "     ***     ",
        "      *      "
    ]
    
    # Animasi hati
    for line in heart:
        print(line)
        time.sleep(0.2)
    
    # Ucapan Valentine
    messages = [
        "\n❤️ Selamat Hari Valentine ❤️",
        "Kamu adalah alasan senyumku setiap hari.",
        "Semoga cinta kita selalu tumbuh indah 🌹",
        "Happy Valentine, NAYLAHHH!"
    ]
    
    for msg in messages:
        print(msg)
        time.sleep(1)

valentine_heart_and_message()