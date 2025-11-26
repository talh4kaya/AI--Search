import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

# Eğer anahtar yoksa hata vermesin, None dönsün (Güvenlik)
if api_key:
    genai.configure(api_key=api_key)
    # Model seçimini otomatik yapan yapı
    try:
        model = genai.GenerativeModel('gemini-1.5-flash')
    except:
        model = genai.GenerativeModel('gemini-1.5-flash-latest')

def analyze_user_input(image_path=None, text_input=None):
    """
    Kullanıcının girdisinden 'Ruh Hali' ve 'Kişilik' analizi yapar.
    """
    # Prompt'u daha keskin ve tamamen Türkçe sonuç verecek şekilde güncelledik
    prompt = """
    Sen dünyanın en iyi stil ve karakter analistisin. 
    Sana verilen görsele veya metne bakarak kullanıcının derinlemesine profilini çıkar.
    
    Lütfen cevabı şu formatta ve SADECE TÜRKÇE olarak ver:
    
    "🧐 Analiz: [Buraya kullanıcının psikolojik durumunu, zevklerini ve estetik algısını 2-3 cümle ile özetle.]"
    "✨ Vibe: [Tek kelimelik 3-4 anahtar kelime. Örn: Minimalist, Melankolik, Lüks]"
    
    ÖNEMLİ: Sadece 'mavi kazak' deme. O kazağı giyen kişinin ruh halini anlat.
    """
    
    try:
        if image_path:
            sample_file = genai.upload_file(path=image_path, display_name="User Image")
            response = model.generate_content([sample_file, prompt])
        else:
            response = model.generate_content([text_input, prompt])
            
        return response.text
    except Exception as e:
        return f"Analiz sırasında bir hata oluştu: {str(e)}"