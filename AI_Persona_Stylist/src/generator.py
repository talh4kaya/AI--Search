from .database import PersonaDB

def generate_bulk_data():
    db = PersonaDB()
    print("🚀 MOD: Manuel Veri Yükleme Başlatıldı (API Derdi Yok!)")
    print("📦 Ürünler paketleniyor...")

    # İşte senin için hazırladığım 'Akıllı' ürün listesi.
    # Bu veriler sanki AI yazmış gibi detaylı profillere sahip.
    
    products = [
        # --- Kategori: MİNİMALİST / MİMAR ---
        {
            "urun_adi": "Ham Beton Masa Lambası",
            "fiyat": "1250 TL",
            "vibe": "Soğuk, endüstriyel, sessiz, düzenli",
            "hedef_profil": "Karmaşadan nefret eden, net çizgiler seven, mimar ruhlu, duygularını içinde yaşayan kişiler.",
            "surpriz_faktor": "Bu lambayı seven, gri kapaklı çizgisiz Moleskine defteri de sever."
        },
        {
            "urun_adi": "Mat Siyah Seramik Kupa",
            "fiyat": "350 TL",
            "vibe": "Modern, ciddi, odaklanmış",
            "hedef_profil": "Sabah rutinlerine sadık, kahveyi yakıt olarak gören, gösteriş sevmeyen disiplinli kişiler.",
            "surpriz_faktor": "Bunu alan kişi, gürültü önleyici (noise-cancelling) kulaklık da arıyor olabilir."
        },

        # --- Kategori: DOĞA / KAMP / MACERA ---
        {
            "urun_adi": "Paslanmaz Çelik Kamp Bıçağı",
            "fiyat": "2800 TL",
            "vibe": "Güvenilir, vahşi, dayanıklı",
            "hedef_profil": "Şehir hayatından kaçmak isteyen, kendine yetebilen, zorluklara göğüs geren özgür ruhlar.",
            "surpriz_faktor": "Bunu seven kişi, deri el yapımı tütün kesesi veya pusula da sever."
        },
        {
            "urun_adi": "Haki Yeşil Kargo Pantolon",
            "fiyat": "1500 TL",
            "vibe": "Fonksiyonel, rahat, hazır",
            "hedef_profil": "Modadan çok işlevselliğe önem veren, her an harekete geçmeye hazır pratik zekalılar.",
            "surpriz_faktor": "Bunu giyen kişi, su geçirmez outdoor botlara da bayılır."
        },

        # --- Kategori: VINTAGE / NOSTALJİK ---
        {
            "urun_adi": "Ahşap Gövdeli Plak Çalar",
            "fiyat": "5500 TL",
            "vibe": "Sıcak, romantik, yaşanmışlık hissi",
            "hedef_profil": "Dijital çağın hızından yorulmuş, anı yaşamayı seven, ruhu geçmişte kalan melankolikler.",
            "surpriz_faktor": "Bunu evine koyan kişi, ikinci el kitap kokusunu ve kadife koltukları sever."
        },
        {
            "urun_adi": "Deri Kaplı Dolma Kalem",
            "fiyat": "900 TL",
            "vibe": "Klasik, entelektüel, saygın",
            "hedef_profil": "Sözlere değer veren, dijital notlar yerine kağıdı tercih eden, ağırlığı olan karakterler.",
            "surpriz_faktor": "Bunu kullanan kişi, pipo veya kaliteli bir saat koleksiyonuna ilgi duyar."
        },

        # --- Kategori: GAMER / CYBERPUNK ---
        {
            "urun_adi": "RGB Neon Duvar Paneli",
            "fiyat": "3000 TL",
            "vibe": "Enerjik, fütüristik, kaotik",
            "hedef_profil": "Gece yaşayan, teknolojiyi hayat tarzı yapan, dikkat çekmeyi seven hiperaktif zihinler.",
            "surpriz_faktor": "Bunu odasına asan kişi, enerji içeceği ve mekanik klavye sesi olmadan yapamaz."
        },
        {
            "urun_adi": "Mekanik Klavye (Blue Switch)",
            "fiyat": "2200 TL",
            "vibe": "Gürültülü, tepkisel, hızlı",
            "hedef_profil": "Rekabetçi, hırslı, kendi alanını (setup) kutsal sayan teknoloji tutkunları.",
            "surpriz_faktor": "Bunu kullanan kişi, anime figürlerine de ilgi duyabilir."
        },
        
         # --- Kategori: LÜKS / PLAZA ---
        {
            "urun_adi": "İtalyan Kesim Lacivert Blazer",
            "fiyat": "8500 TL",
            "vibe": "Otoriter, şık, hırslı",
            "hedef_profil": "Statüye önem veren, girdiği ortamda saygı görmek isteyen, başarı odaklı lider karakterler.",
            "surpriz_faktor": "Bunu giyen kişi, metal kordonlu pahalı bir akıllı saati de kombinler."
        }
    ]

    count = 0
    for item in products:
        db.add_item(item)
        print(f"   ✅ Eklendi: {item['urun_adi']}")
        count += 1

    print(f"\n🎉 İŞLEM TAMAM! Toplam {db.count()} ürün hafızaya yüklendi.")
    print("👉 Şimdi menüden 2 veya 3'ü seçip TEST EDEBİLİRSİN!")

if __name__ == "__main__":
    generate_bulk_data()