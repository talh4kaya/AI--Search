import google.generativeai as genai
import os
from dotenv import load_dotenv

# 1. API Anahtarını Yükle
load_dotenv()
api_key = os.getenv("GOOGLE_API_KEY")

if not api_key:
    print("❌ HATA: .env dosyasında API Key bulunamadı!")
    exit()

print(f"🔑 API Key yüklendi. Google sunucularına bağlanılıyor...")
genai.configure(api_key=api_key)

try:
    # 2. Senin hesabının kullanabildiği TÜM modelleri listele
    print("📡 Mevcut modeller listeleniyor...")
    available_models = []
    for m in genai.list_models():
        if 'generateContent' in m.supported_generation_methods:
            # Model isminin başındaki 'models/' kısmını temizle
            clean_name = m.name.replace("models/", "")
            available_models.append(clean_name)

    print(f"✅ Hesabının izin verdiği modeller: {available_models}")

    # 3. En uygun modeli seç (Öncelik: Flash > Pro > 1.0)
    selected_model = None
    
    # Öncelik sırası
    priority_list = [
        "gemini-1.5-flash",
        "gemini-1.5-flash-001",
        "gemini-1.5-pro",
        "gemini-pro",
        "gemini-1.0-pro"
    ]

    # Listeden eşleşen ilkini bul
    for p in priority_list:
        if p in available_models:
            selected_model = p
            break
            
    # Eğer listedekilerden hiçbiri yoksa, eldeki ilk modeli al
    if not selected_model and available_models:
        selected_model = available_models[0]

    if selected_model:
        print(f"\n🎯 SEÇİLEN ÇALIŞAN MODEL: '{selected_model}'")
        
        # 4. Dosyaları güncelle
        target_files = ["src/generator.py", "src/brain.py"]
        # Değiştirilecek hatalı isimler
        bad_names = ["gemini-1.5-flash-latest", "gemini-1.5-flash"]
        
        for file_path in target_files:
            if os.path.exists(file_path):
                with open(file_path, "r", encoding="utf-8") as f:
                    content = f.read()
                
                # Eski hatalı isimleri yenisiyle değiştir
                new_content = content
                for bad in bad_names:
                    new_content = new_content.replace(bad, selected_model)
                
                # Eğer replace çalışmadıysa (isim farklıysa), manuel satır bulma yapalım
                if selected_model not in new_content:
                     # 'genai.GenerativeModel(' ile başlayan satırı bulup yenisini yazalım
                     lines = new_content.splitlines()
                     for i, line in enumerate(lines):
                         if "genai.GenerativeModel(" in line:
                             lines[i] = f"model = genai.GenerativeModel('{selected_model}')"
                     new_content = "\n".join(lines)

                with open(file_path, "w", encoding="utf-8") as f:
                    f.write(new_content)
                print(f"🛠️  Dosya güncellendi: {file_path}")
        
        print("\n✨ TAMİR TAMAMLANDI! Şimdi tekrar 'python -m src.main' çalıştır.")
        
    else:
        print("❌ HATA: Hesabın için uygun hiç model bulunamadı. API Key'ini kontrol et.")

except Exception as e:
    print(f"❌ BEKLENMEYEN HATA: {e}")