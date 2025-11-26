import os
import time
from src.database import PersonaDB
from src.generator import generate_bulk_data
from src.brain import analyze_user_input
from colorama import Fore, Style, init

# Renkleri sıfırla
init(autoreset=True)

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def main():
    db = PersonaDB()
    
    while True:
        clear_screen()
        print(Fore.MAGENTA + Style.BRIGHT + """
    ╔════════════════════════════════════════════╗
    ║        AI PERSONA STYLIST v1.0             ║
    ║   Kişilik Analizli Alışveriş Asistanı      ║
    ╚════════════════════════════════════════════╝
        """)
        
        print(Fore.CYAN + f"   📂 Veritabanındaki Ürün Sayısı: {db.count()}")
        print(Fore.WHITE + "   ------------------------------------------")
        print(Fore.YELLOW + "   1. 🏭 Sistemi Sıfırla ve Ürünleri Yükle")
        print(Fore.YELLOW + "   2. 📸 Fotoğraf ile Stil Analizi")
        print(Fore.YELLOW + "   3. ✍️  Sohbet ile Kişilik Analizi")
        print(Fore.RED +    "   4. ❌ Çıkış")
        print(Fore.WHITE + "   ------------------------------------------")
        
        secim = input(Fore.GREEN + "   Seçiminiz: ")
        
        if secim == '1':
            print(Fore.WHITE + "\n   Veritabanı hazırlanıyor...")
            generate_bulk_data()
            input(Fore.WHITE + "\n   Devam etmek için Enter'a bas...")
            
        elif secim == '2':
            img_path = input(Fore.WHITE + "\n   🖼️  Resim dosyasının yolunu yapıştırın: ").strip('"').strip("'")
            if os.path.exists(img_path):
                print(Fore.CYAN + "\n   🧠 Yapay Zeka fotoğrafı inceliyor...")
                analiz = analyze_user_input(image_path=img_path)
                print(Fore.MAGENTA + f"\n{analiz}\n")
                
                print(Fore.GREEN + "   🔎 Bu ruha uygun parçalar aranıyor...")
                # Vibe analizi uzun metin olduğu için veritabanında aratıyoruz
                results = db.search_by_vibe(analiz, n_results=3)
                print_results(results)
            else:
                print(Fore.RED + "\n   ❌ Dosya bulunamadı!")
            input(Fore.WHITE + "\n   Ana menü için Enter'a bas...")

        elif secim == '3':
            text = input(Fore.WHITE + "\n   💬 Kendini, sevdiğin bir şeyi veya hayalindeki ortamı anlat: ")
            print(Fore.CYAN + "\n   🧠 Yapay Zeka seni analiz ediyor...")
            analiz = analyze_user_input(text_input=text)
            print(Fore.MAGENTA + f"\n{analiz}\n")
            
            print(Fore.GREEN + "   🔎 Bu ruha uygun parçalar aranıyor...")
            results = db.search_by_vibe(analiz, n_results=3)
            print_results(results)
            input(Fore.WHITE + "\n   Ana menü için Enter'a bas...")

        elif secim == '4':
            print(Fore.CYAN + "\n   Görüşmek üzere! 👋")
            break

def print_results(results):
    ids = results['ids'][0]
    metadatas = results['metadatas'][0]
    
    if not ids:
        print(Fore.RED + "   ⚠️ Hiç uygun ürün bulunamadı.")
        return

    print(Fore.WHITE + "\n   👇 SANA ÖZEL SEÇTİKLERİMİZ 👇")
    for i in range(len(ids)):
        meta = metadatas[i]
        print(Fore.WHITE + "   " + "." * 40)
        print(Fore.CYAN + f"   🏆 {meta['urun_adi']}")
        print(Fore.YELLOW + f"      💰 {meta['fiyat']}")
        print(Fore.WHITE + f"      🧘 {meta['vibe']}")
        print(Fore.GREEN + f"      🎯 {meta['hedef_profil']}")
        print(Fore.MAGENTA + f"      🎁 Sürpriz: {meta.get('surpriz_faktor', 'Yok')}")

if __name__ == "__main__":
    main()