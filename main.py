import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests



engine = pyttsx3.init('sapi5')
engine.setProperty('volume', 1.0)
engine.setProperty('rate', 170)


def speak(text):
    engine.stop()
    engine.say(text)
    engine.runAndWait()


def processCommand(c):
    
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musiclibrary.music[song]
        webbrowser.open(link)
    elif "news" in c.lower():
        r = None
        try:
            newsapi = "904e09168f3847c98a7bf34a9a963b17"
            # Variable ka naam 'res' rakha hai taaki 'r' (recognizer) kharab na ho
            res = requests.get   (f"https://newsapi.org/v2/everything?q=technology&language=en&sortBy=publishedAt&apiKey={newsapi}") 

            
            if res.status_code == 200:
                data = res.json()
                articles = data.get('articles', [])
                print(f"Total News found: {len(articles)}") # Ye print ho raha hai ya nahi?
                
                for article in articles[:5]:
                    print(article['title'])
                    speak(article['title'])
            else:
                print(f"API issue. Status code: {res.status_code}")
                speak("Sir, API response nahi de rahi hai.")
        except Exception as news_err:
            print(f"News Fetching Error: {news_err}") # Ye batayega asli dukh kya hai
            speak("Sir, news fetch karne mein error aa raha hai.")
       

if __name__ == "__main__":
    speak("Initializing Jarvis....")
    while True:
        # Listen for the wake word "Jarvis"
        # obtain audio from the microphone
        r = sr.Recognizer()
         
        
        try:
            with sr.Microphone() as source:
                print("Listening...")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            word = r.recognize_google(audio)
            print("recognizing...")
            if(word.lower() == "jarvis"):
                speak("Ya")
                import time
                time.sleep(1.5) 
                r = sr.Recognizer()  # 👈 mic ko bolne ka time

                # Listen for command
                with sr.Microphone() as source:
                    print("Jarvis Active...")
                    audio = r.listen(source,timeout=5,phrase_time_limit=5)
                    command = r.recognize_google(audio)
                    print(command)

                    processCommand(command)


        except Exception as e:
         print(f"Pura Error ye hai: {e}") 
    # Agar 'UnknownValueError' aata hai, matlab Google ko kuch samajh nahi aaya