
import os
from dotenv import load_dotenv
import google.generativeai as genai
import gradio as gr
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


load_dotenv()
genai.configure(api_key=os.getenv('GOOGLE_API_KEY'))

KALORI_FILE = "meyve-kalori.txt" 
if not os.path.exists(KALORI_FILE):
    print(f"HATA: '{KALORI_FILE}' dosyası bulunamadı!")
    exit()

with open(KALORI_FILE, 'r', encoding='utf-8') as f:
    RAW_DATA = f.read()

DATA_CHUNKS = [chunk.strip() for chunk in RAW_DATA.split('\n\n') if chunk.strip()]


vectorizer = TfidfVectorizer()
CHUNK_VECTORS = vectorizer.fit_transform(DATA_CHUNKS)



def retrieve_context(query, top_k=2):
    """Sorguya en yakın olan veri setindeki parçaları bulur."""
    
    query_vector = vectorizer.transform([query])
    
  
    similarities = cosine_similarity(query_vector, CHUNK_VECTORS).flatten()
    

    top_indices = np.argsort(similarities)[-top_k:][::-1]
    
    context = "\n---\n".join([DATA_CHUNKS[i] for i in top_indices])
    return context


def chat_function(message, history):
    if not message or message.strip() == "":
        return "Lütfen bir mesaj yazın."
    
   
    context = retrieve_context(message)
    
   
    system_prompt = f"""
    Sen bir meyve kalori asistanısın. SADECE aşağıda verilen [BAĞLAM] içindeki bilgileri kullanarak yanıt ver.
    Eğer [BAĞLAM] içinde sorulan meyveye dair bilgi yoksa, 'Üzgünüm, bu meyvenin kalori bilgisi veri setime henüz eklenmedi.' diye yanıtla. Kendi genel bilgini KULLANMA.

    [BAĞLAM]:
    {context}
    """
    
    chat_history = []
    for human, assistant in history:
        if human and assistant:
            chat_history.append({"role": "user", "parts": [human]})
            chat_history.append({"role": "model", "parts": [assistant]})
            
   
    chat_history.append({"role": "user", "parts": [message.strip()]})

    try:
        model = genai.GenerativeModel(
            model_name='gemini-2.0-flash',
            system_instruction=system_prompt 
          
        )
        response = model.generate_content(chat_history)
        return response.text
    except Exception as e:
        return f"Üzgünüm, API çağrısında bir hata oluştu: {e}"

demo = gr.ChatInterface(
    fn=chat_function,
    title="🍎 Meyve Kalori Asistanı",
   
    examples=[
        "Ayva kalorisini söyle.",
         "Armut kalorisini söyle.",
        "Erik besin değerlerini anlat.",
        "Armut kalorisini söyle."
    ],
    theme="dark"
)



if __name__ == "__main__":
    demo.launch(share=False)