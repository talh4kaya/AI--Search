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
        """
        item_data: {
            'urun_adi': '...', 
            'fiyat': '...', 
            'vibe': '...', 
            'hedef_profil': '...'
        }
        """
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