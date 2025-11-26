import os

project_name = "AI_Persona_Stylist"

# ---------------------------------------------------------
# 1. DOSYA İÇERİKLERİ (Kodları buraya gömüyoruz)
# ---------------------------------------------------------

# .gitignore
gitignore_content = """
venv/
__pycache__/
.env
chroma_db/
*.png
*.jpg
*.jpeg
"""

# requirements.txt
requirements_content = """
google-generativeai
python-dotenv
chromadb
colorama
"""

# .env (Şablon)
env_content = """
GOOGLE_API_KEY=BURAYA_API_KEY_YAZ
"""

# src/database.py (Hafıza)
database_code = """
import chromadb
from chromadb.utils import embedding_functions
import os
import uuid

class PersonaDB:
    def __init__(self):
        db_path = os.path.join(os.getcwd(), "chroma_db")
        self.client = chromadb.PersistentClient(path=db_path)
        self.embedding_fn = embedding_functions.SentenceTransformerEmbeddingFunction(model_name="all-MiniLM-L6-v2")
        self.collection = self.client.get_or_create_collection(
            name="lifestyle_collection",
            embedding_function=self.embedding_fn
        )

    def add_item(self, item_data):
        \"\"\"
        item_data: {
            'urun_adi': '...', 
            'fiyat': '...', 
            'vibe': '...', 
            'hedef_profil': '...'
        }
        \"\"\"
        # Sır: Sadece ürün adını değil, tüm psikolojik profili vektöre çeviriyoruz.
        # Böylece 'Melankolik' arayınca 'Gri Kupa' çıkabiliyor.
        vector_text = f"Ürün: {item_data['urun_adi']}. Vibe: {item_data['vibe']}. Hedef Profil: {item_data['hedef_profil']}"
        
        self.collection.add(
            documents=[vector_text],
            metadatas=[item_data],
            ids=[str(uuid.uuid4())]
        )

    def search_by_vibe(self, vibe_description, n_results=3):
        results = self.collection.query(
            query_texts=[vibe_description],
            n_results=n_results
        )
        return results
    
    def count(self):
        return self.collection.count()
    
    def reset_db(self):
        try:
            self.client.delete_collection("lifestyle_collection")
            print("Veritabanı sıfırlandı.")
        except:
            pass
"""

# src/generator.py (Veri Fabrikası)
generator_code = """
import google.generativeai as genai
import json
import os
import time
from dotenv import load_dotenv
from .database import PersonaDB

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

def generate_bulk_data():
    db = PersonaDB()
    
    # Farklı kişilik tipleri belirleyelim ki veritabanı zengin olsun
    archetypes = [
        "Minimalist, İskandinav tarzı seven, sakin mimar",
        "Cyberpunk, neon seven, teknoloji tutkunu gamer",
        "Doğa aşığı, kampçı, organik yaşamı seven gezgin",
        "Eski İstanbul beyefendisi/hanımefendisi, vintage sever, nostaljik",
        "Lüks seven, marka takıntılı, gösterişli plaza çalışanı",
        "Sanatçı ruhlu, bohem, renkli ve dağınık seven ressam"
    ]

    print(f"🏭 Veri Fabrikası Çalışıyor... Hedef: {len(archetypes) * 5} Ürün")

    for persona in archetypes:
        print(f"   ↳ Şu profil için ürünler üretiliyor: {persona}...")
        
        prompt = f\"\"\"
        Sen uzman bir ürün tasarımcısı ve psikologsun.
        Şu kişi profili için 5 adet benzersiz, nokta atışı ürün uydur: "{persona}"
        
        Sadece kıyafet olmasın! Aksesuar, ev eşyası, hobi malzemesi de olsun.
        
        Çıktıyı SADECE şu JSON formatında ver:
        [
            {{
                "urun_adi": "Ürün Adı",
                "fiyat": "Tahmini Fiyat",
                "vibe": "Ürünün hissettirdiği duygu (Örn: Soğuk, kaotik, huzurlu)",
                "hedef_profil": "Bu ürünü kim neden sever detaylı psikolojik analiz",
                "surpriz_faktor": "Bu ürünü alan başka neyi sever? (Alakasız bir kategori öner)"
            }}
        ]
        \"\"\"
        
        try:
            response = model.generate_content(prompt)
            clean_json = response.text.replace("```json", "").replace("```", "").strip()
            items = json.loads(clean_json)
            
            for item in items:
                db.add_item(item)
                print(f"      ✅ Eklendi: {item['urun_adi']}")
            
            time.sleep(1) # API limitine takılmamak için bekleme
            
        except Exception as e:
            print(f"      ❌ Hata: {str(e)}")

    print(f"\\n🎉 Veritabanı doldu! Toplam Ürün: {db.count()}")
"""

# src/brain.py (Analiz Merkezi)
brain_code = """
import google.generativeai as genai
import os
from dotenv import load_dotenv

load_dotenv()
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
model = genai.GenerativeModel('gemini-1.5-flash')

def analyze_user_input(image_path=None, text_input=None):
    \"\"\"
    Kullanıcının girdisinden 'Ruh Hali' ve 'Kişilik' analizi yapar.
    \"\"\"
    prompt = \"\"\"
    Sen dedektif gibi çalışan bir stil ve karakter analistisin.
    Girdiğim veriye (resim veya yazı) bakarak bu kullanıcının derinlemesine profilini çıkar.
    
    Bana şu formatta tek bir paragraf metin ver:
    "Kullanıcının estetik algısı [X], değer verdiği şeyler [Y], psikolojik durumu [Z]. Bu kişi [A] tarzı nesnelerden hoşlanır."
    
    ÖNEMLİ: Sadece 'mavi kazak' deme. 'Mavi rengin huzuruna ihtiyaç duyan, konforuna düşkün, karmaşadan kaçan biri' gibi analiz et.
    \"\"\"
    
    try:
        if image_path:
            sample_file = genai.upload_file(path=image_path, display_name="User Image")
            response = model.generate_content([sample_file, prompt])
        else:
            response = model.generate_content([text_input, prompt])
            
        return response.text
    except Exception as e:
        return f"Analiz Hatası: {str(e)}"
"""

# src/main.py (Test Aracı)
main_code = """
import os
from src.database import PersonaDB
from src.generator import generate_bulk_data
from src.brain import analyze_user_input
from colorama import Fore, Style, init

init(autoreset=True)

def main():
    print(Fore.CYAN + "========================================")
    print(Fore.CYAN + "   AI SHOPPING ASSISTANT - TEST MODU    ")
    print(Fore.CYAN + "========================================")
    
    db = PersonaDB()
    
    while True:
        print(Fore.YELLOW + "\\nNE YAPMAK İSTERSİN?")
        print("1. 🏭 Veritabanını Doldur (Arkadaşların için veri üret)")
        print("2. 📸 Resim ile Profil Analizi Yap ve Ürün Öner")
        print("3. ✍️  Yazı ile Profil Analizi Yap ve Ürün Öner")
        print("4. 📊 Veritabanı Durumu")
        print("5. ❌ Çıkış")
        
        secim = input("Seçiminiz (1-5): ")
        
        if secim == '1':
            generate_bulk_data()
            
        elif secim == '2':
            img_path = input("Resim yolunu sürükleyip bırakın (örn: test.jpg): ").strip('"').strip("'")
            if os.path.exists(img_path):
                print(Fore.GREEN + "\\n🧠 Resim Analiz Ediliyor...")
                analiz = analyze_user_input(image_path=img_path)
                print(Fore.MAGENTA + f"ANALİZ SONUCU: {analiz}\\n")
                
                print(Fore.GREEN + "🔎 Bu kişiliğe uygun ürünler aranıyor...")
                results = db.search_by_vibe(analiz, n_results=3)
                
                print_results(results)
            else:
                print(Fore.RED + "Dosya bulunamadı!")

        elif secim == '3':
            text = input("Kullanıcı kendini nasıl tarif ediyor? (veya sevdiği bir şey): ")
            print(Fore.GREEN + "\\n🧠 Metin Analiz Ediliyor...")
            analiz = analyze_user_input(text_input=text)
            print(Fore.MAGENTA + f"ANALİZ SONUCU: {analiz}\\n")
            
            print(Fore.GREEN + "🔎 Bu kişiliğe uygun ürünler aranıyor...")
            results = db.search_by_vibe(analiz, n_results=3)
            
            print_results(results)

        elif secim == '4':
            print(f"Şu an hafızada {db.count()} adet akıllı ürün var.")
            
        elif secim == '5':
            break

def print_results(results):
    print(Fore.WHITE + "------------------------------------------------")
    ids = results['ids'][0]
    metadatas = results['metadatas'][0]
    
    for i in range(len(ids)):
        meta = metadatas[i]
        print(Fore.CYAN + f"🏆 ÖNERİ {i+1}: {meta['urun_adi']}")
        print(Fore.YELLOW + f"   💰 Fiyat: {meta['fiyat']}")
        print(f"   🧘 Vibe: {meta['vibe']}")
        print(f"   🎯 Neden Uydu?: {meta['hedef_profil']}")
        print(Fore.RED + f"   🎁 Sürpriz Bağlantı: {meta['surpriz_faktor']}")
        print(Fore.WHITE + "------------------------------------------------")

if __name__ == "__main__":
    main()
"""

# ---------------------------------------------------------
# 2. DOSYA OLUŞTURUCU FONKSİYON
# ---------------------------------------------------------
def create_project_structure():
    if not os.path.exists(project_name):
        os.makedirs(project_name)
    
    # Klasörler
    os.makedirs(os.path.join(project_name, "src"), exist_ok=True)
    
    # Dosyaları yaz
    files = {
        ".gitignore": gitignore_content,
        "requirements.txt": requirements_content,
        ".env": env_content,
        "src/__init__.py": "",
        "src/database.py": database_code,
        "src/generator.py": generator_code,
        "src/brain.py": brain_code,
        "src/main.py": main_code
    }
    
    for filename, content in files.items():
        path = os.path.join(project_name, filename)
        with open(path, "w", encoding="utf-8") as f:
            f.write(content.strip())
            print(f"✅ Oluşturuldu: {path}")

    print(f"\n🚀 PROJE HAZIR! Şimdi şu adımları izle:")
    print(f"1. cd {project_name}")
    print("2. .env dosyasını aç ve API KEY'ini yapıştır.")
    print("3. python -m venv venv")
    print("4. venv etkinleştirme komutunu gir (Windows: venv\\Scripts\\activate)")
    print("5. pip install -r requirements.txt")
    print("6. python -m src.main")

if __name__ == "__main__":
    create_project_structure()