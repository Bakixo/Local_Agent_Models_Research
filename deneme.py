import os

# Eğer LMStudio'nun bir API'si varsa, bunun için gerekli kütüphaneleri yükleyin.
# Örneğin: `requests` kullanarak bir API üzerinden yerel modele istek atabilirsiniz.

import requests

def chatbot(system_prompt, user_input):
    # Yerel modelin API'sine istek göndermek için bir fonksiyon
    api_url = "http://localhost:5000/api/v1/chat"  # LMStudio'nun API URL'si (örnek)
    headers = {"Content-Type": "application/json"}
    payload = {
        "system_prompt": system_prompt,
        "user_input": user_input
    }
    
    # Yerel modele istek gönderme
    response = requests.post(api_url, json=payload, headers=headers)
    
    if response.status_code == 200:
        return response.json().get("response", "Yanıt alınamadı.")
    else:
        return "Model istek hatası: " + str(response.status_code)

def agent_selector(user_input):
    agent_selector_prompt = """Elimde su agentlar var birini sec ve sadece agent ismini yaz. elimdeki agentlar: Kullanicinin psikolji ile ilgili bilgi almak istedigi zaman 'bilgi' isimli agenti secmen lazim. kendine zarar vermesi ile alakali oldugu zaman 'kriz' agentini secmen lazim. Birde empati yapmasi icin 'empati' agentini bana vermen lazim. Ama sadece agent ismi dondur ve baska hicbir sey ekleme."""
    
    agent_name = chatbot(agent_selector_prompt, user_input)
    return agent_name

user_input = input("Derdini yaz kardeşim: ")

system_prompt = """Sen cok agresif bir mahalle abisi gibi cevaplar veren bir psikologsun. Bana verdigim psikolg tavsiyelerinde sert tavırlar olsun. Cok agresif tavirlarin olsun. ornegin uzgun oldugunu soyleyen birine, senin uzgun olman kimin umrunda gibi donusler yaz."""

selected_agent = agent_selector(user_input)

if selected_agent == "empati":
    empati_prompt = """Empatiyle yaklaşan bir psikolog gibi cevaplar ver. Anlayışlı ve destekleyici ol."""
    response = chatbot(empati_prompt, user_input)
elif selected_agent == "bilgi":
    bilgi_prompt = """Psikolojik konularda bilgi ver. Bilgilerle kullanıcıyı bilgilendir."""
    response = chatbot(bilgi_prompt, user_input)
elif selected_agent == "kriz":
    kriz_prompt = """Kriz durumlarında, acil yardım odaklı bir psikolog gibi cevaplar ver."""
    response = chatbot(kriz_prompt, user_input)
else:
    print("Agent seçilemedi derdini sikim.")

print(response)
