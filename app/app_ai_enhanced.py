# -*- coding: utf-8 -*-
import gradio as gr
import tensorflow as tf
import numpy as np
from PIL import Image
import google.generativeai as genai
import os
import io
import base64
from dotenv import load_dotenv

# .env dosyasını yükle
load_dotenv()

# Model yüklemesi
model = tf.keras.models.load_model('gelistirilmis_model.keras')
class_names = ['akiec', 'bcc', 'bkl', 'df', 'mel', 'nv', 'vasc']

# Türkçe sınıf açıklamaları
lesion_map_turkish = {
    'akiec': {
        'tam_ad': 'Aktinik Keratoz',
        'aciklama': 'Güneşe maruz kalma sonucu oluşan, kanser öncesi bir lezyondur. Tedavi edilmezse cilt kanserine dönüşebilir.'
    },
    'bcc': {
        'tam_ad': 'Bazal Hücreli Karsinom',
        'aciklama': 'En yaygın görülen cilt kanseri türüdür. Genellikle yavaş büyür ve nadiren yayılır, ancak tedavi edilmesi gerekir.'
    },
    'bkl': {
        'tam_ad': 'İyi Huylu Keratoz',
        'aciklama': 'Genellikle yaşla birlikte ortaya çıkan, zararsız, pürüzlü yüzeyli cilt büyümeleridir. "Yaşlılık lekesi" olarak da bilinir.'
    },
    'df': {
        'tam_ad': 'Dermatofibrom',
        'aciklama': 'Derinin alt katmanlarında oluşan, genellikle zararsız, sert ve küçük bir yumrudur.'
    },
    'mel': {
        'tam_ad': 'Melanom',
        'aciklama': 'En ciddi cilt kanseri türüdür. Erken teşhis hayati önem taşır. Bu lezyonun bir dermatolog tarafından acilen görülmesi önerilir.'
    },
    'nv': {
        'tam_ad': 'Melanositik Nevüs (Yaygın Ben)',
        'aciklama': 'Genellikle zararsız olan, halk arasında "ben" olarak bilinen yaygın cilt lezyonlarıdır.'
    },
    'vasc': {
        'tam_ad': 'Vasküler Lezyon (Damarsal)',
        'aciklama': 'Kan damarlarının anormal bir şekilde büyümesiyle oluşan lezyonlardır. Çoğu zararsızdır (örneğin hemanjiyomlar).'
    }
}

# Gemini API konfigürasyonu
def setup_gemini():
    """Gemini API'yi yapılandır"""
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key or api_key == 'your_api_key_here':
        print(" GEMINI_API_KEY .env dosyasında bulunamadı!")
        print(" .env dosyasına gerçek API anahtarınızı ekleyin:")
        print("   GEMINI_API_KEY=your_actual_api_key_here")
        return None
    
    genai.configure(api_key=api_key)
    return genai.GenerativeModel('gemini-1.5-flash')

def image_to_base64(image):
    """PIL Image'ı base64 string'e çevir"""
    buffer = io.BytesIO()
    image.save(buffer, format='PNG')
    img_str = base64.b64encode(buffer.getvalue()).decode()
    return img_str

def get_ai_analysis(image, model_prediction, confidence):
    """Güven seviyesine göre akıllı prompt"""
    try:
        gemini_model = setup_gemini()
        if not gemini_model:
            return "❌ Gemini API anahtarı bulunamadı."
        
        img_base64 = image_to_base64(image)
        
        # Güven seviyesine göre prompt ayarla
        if confidence > 0.75:  # Yüksek güven
            confidence_note = f"Modelimiz %{confidence:.1f} güvenle {model_prediction} tanısı koydu. Bu yüksek bir güven seviyesi."
        elif confidence > 0.60:  # Orta güven  
            confidence_note = f"Modelimiz %{confidence:.1f} güvenle {model_prediction} tanısı koydu. Bu makul bir güven seviyesi."
        else:  # Düşük güven
            confidence_note = f"Modelimiz %{confidence:.1f} güvenle {model_prediction} tanısı koydu. Bu düşük bir güven seviyesi."
        
        prompt = f"""
        Bu cilt lezyonu görüntüsünü objektif olarak analiz et. 
        
        {confidence_note}
        
        Lütfen şunları yap:
        1. Görüntüdeki lezyonun görsel özelliklerini detaylı ve objektif analiz et
        2. Model tahminini değerlendir - destekleyen VE çelişen bulguları belirt
        3. Güven seviyesini dikkate alarak kullanıcıya dengeli öneriler sun
        4. Türkçe olarak, tıbbi olmayan, anlaşılır bir dilde yaz
        
        Format:
        🔍 **Görsel Analiz:**
        [Objektif görsel bulgular]
        
        📊 **Model Değerlendirmesi:**
        [Model tahmininin değerlendirmesi - hem güçlü hem zayıf yönler]
        
        💡 **Öneriler:**
        [Güven seviyesine uygun, dengeli öneriler]
        
        ⚠️ **Önemli:** Bu analiz tıbbi bir teşhis değildir. Herhangi bir endişeniz varsa mutlaka bir dermatolog ile görüşün.
        """
        
        response = gemini_model.generate_content([
            prompt,
            {"mime_type": "image/png", "data": img_base64}
        ])
        
        return response.text
        
    except Exception as e:
        return f"❌ AI analizi sırasında hata oluştu: {str(e)}"

def predict_image_with_ai(img):
    """Görüntüyü analiz et ve AI açıklaması ekle"""
    # Görüntüyü hazırla
    img_resized = img.resize((224, 224))
    img_array = tf.keras.preprocessing.image.img_to_array(img_resized)
    
    # BGR -> RGB dönüşümü (Hugging Face uyumluluğu için)
    img_array = img_array[..., ::-1]
    img_array = np.expand_dims(img_array, axis=0) / 255.0
    
    # Model tahmini
    predictions = model.predict(img_array, verbose=0)
    predicted_class_idx = np.argmax(predictions[0])
    confidence = predictions[0][predicted_class_idx]
    predicted_class = class_names[predicted_class_idx]
    
    # Model sonuçları
    model_results = {}
    for i, class_name in enumerate(class_names):
        model_results[f"{lesion_map_turkish[class_name]['tam_ad']}"] = float(predictions[0][i])
    
    # AI analizi
    ai_analysis = get_ai_analysis(img, lesion_map_turkish[predicted_class]['tam_ad'], confidence * 100)
    
    # Sonuçları birleştir
    result_text = f"""
     **Model Tahmini:** {lesion_map_turkish[predicted_class]['tam_ad']} (%{confidence*100:.1f} güven)
    
     **Açıklama:** {lesion_map_turkish[predicted_class]['aciklama']}
    
    ---
    
    {ai_analysis}
    """
    
    return model_results, result_text

# Gradio arayüzü
interface = gr.Interface(
    fn=predict_image_with_ai,
    inputs=gr.Image(type="pil", label="Cilt Lezyonu Görüntüsü"),
    outputs=[
        gr.Label(num_top_classes=3, label="Model Tahminleri"),
        gr.Textbox(label="AI Analizi ve Öneriler", lines=15)
    ],
    title=" SkinLens AI - Gelişmiş Cilt Lezyonu Analizi",
    description="""
    **Yapay Zeka Destekli Cilt Lezyonu Ön Tanı Sistemi**
    
    Bu sistem, gelişmiş makine öğrenmesi modeli ve Google Gemini AI kullanarak:
    - Cilt lezyonlarını 7 farklı kategoride sınıflandırır
    - Görsel analiz yapar ve özelleştirilmiş öneriler sunar
    - Model tahminlerini AI ile destekler
    
    ** ÖNEMLİ:** Bu araç tıbbi bir teşhis aracı değildir. Herhangi bir endişeniz varsa mutlaka bir dermatolog ile görüşün.
    
    ** Kurulum:** Gemini API anahtarınızı .env dosyasına GEMINI_API_KEY olarak ekleyin.
    """,
    examples=[
        # Örnek görüntüler buraya eklenebilir
    ],
    theme=gr.themes.Soft(),
    allow_flagging="never"
)

if __name__ == "__main__":
    print(" SkinLens AI başlatılıyor...")
    print(" Gemini API anahtarınızı .env dosyasına GEMINI_API_KEY olarak eklemeyi unutmayın!")
    interface.launch(share=False, server_name="0.0.0.0", server_port=7860)