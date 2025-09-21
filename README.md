# SkinLens - AI Destekli Cilt Lezyonu Analizi

> Modern makine öğrenmesi teknolojileri ile cilt lezyonlarının otomatik sınıflandırılması

## 🌐 Canlı Demo
[![Hugging Face Spaces](https://img.shields.io/badge/%F0%9F%A4%97%20Hugging%20Face-Spaces-blue)](https://huggingface.co/spaces/bogusbeyza/SkinLens)

**Hemen Deneyin:** [https://huggingface.co/spaces/bogusbeyza/SkinLens](https://huggingface.co/spaces/bogusbeyza/SkinLens)

## Proje Hakkında

SkinLens, cilt lezyonlarını analiz eden ve 7 farklı lezyon türünü sınıflandırabilen AI destekli bir uygulamadır. HAM10000 veri seti kullanılarak eğitilmiş MobileNetV2 tabanlı deep learning modeli ile %62.46 doğruluk oranı elde edilmiştir.

## Özellikler

- **7 Farklı Lezyon Türü:** Melanom, Bazal Hücreli Karsinom, Aktinik Keratoz ve daha fazlası
- **Kolay Kullanım:** Gradio tabanlı web arayüzü
- **AI Destekli Açıklamalar:** Google Gemini entegrasyonu ile detaylı analizler
- **Türkçe Destekli:** Tam Türkçe arayüz ve açıklamalar
- **Hızlı Sonuçlar:** MobileNetV2 ile optimize edilmiş performans

## Sınıflandırılabilen Lezyon Türleri

| Kısaltma | Tam Adı | Açıklama |
|----------|---------|----------|
| `mel` | Melanom | En ciddi cilt kanseri türü |
| `bcc` | Bazal Hücreli Karsinom | En yaygın cilt kanseri |
| `akiec` | Aktinik Keratoz | Kanser öncesi lezyon |
| `bkl` | İyi Huylu Keratoz | Yaşlılık lekesi |
| `df` | Dermatofibrom | Zararsız cilt yumrusu |
| `nv` | Melanositik Nevüs | Benign ben |
| `vasc` | Vasküler Lezyon | Kan damarı lezyonu |

## Lokal Kurulum

```bash
# 1. Bağımlılıkları kurun
pip install -r app/requirements.txt

# 2. Model dosyasını app/ klasörüne yerleştirin
# gelistirilmis_model.keras

# 3. API anahtarını yapılandırın
cp env.example .env
# .env dosyasında: GEMINI_API_KEY=your_actual_api_key_here

# 4. Uygulamayı başlatın
cd app
python app_ai_enhanced.py

# 5. Tarayıcınızda açın
# http://localhost:7860
```

**Lokal Versiyonun Avantajları:**
- Google Gemini AI ile gelişmiş görüntü analizi
- Model tahminlerinin AI destekli değerlendirmesi  
- Güven seviyesine göre özelleştirilmiş öneriler
- Objektif görsel bulgular ve dengeli öneriler

**🔑 API Key:** [Google AI Studio](https://makersuite.google.com/app/apikey)

**🌐 Uygulama Adresi:** Başlatıldıktan sonra [http://localhost:7860](http://localhost:7860) adresinde erişilebilir

## Model Performansı

- **Doğruluk Oranı:** %62.46
- **Model Boyutu:** 9.7 MB
- **Eğitim Veri Seti:** HAM10000 (10,000+ görüntü)
- **Mimari:** MobileNetV2 (Transfer Learning)

## Model Detayları

Model eğitimi ve performans metrikleri hakkında detaylı bilgi için:
- [Model Eğitimi](docs/MODEL_TRAINING.md)
- [Sonuçlar ve Analiz](docs/RESULTS.md)
- [Jupyter Notebook](notebooks/model_comparison.ipynb)

## ⚠️ Önemli Uyarı

**BU UYGULAMA SADECE EĞİTİM AMAÇLIDIR!**

- Kesinlikle tıbbi teşhis yerine geçmez
- Şüpheli lezyonlar için mutlaka dermatolog konsültasyonu alın
- Sonuçlar referans amaçlıdır, kesin teşhis için uzman görüşü gereklidir

## Teknoloji Stack

- **Framework:** TensorFlow/Keras
- **UI:** Gradio
- **AI Integration:** Google Gemini
- **Data Processing:** NumPy, Pandas, PIL
- **Visualization:** Matplotlib, Seaborn

## 📁 Proje Yapısı

```
SkinLens/
├── app/
│   ├── app_ai_enhanced.py  # 🚀 AI destekli ana uygulama
│   └── requirements.txt    # App bağımlılıkları
├── docs/
│   ├── MODEL_TRAINING.md   # Model eğitimi detayları
│   └── RESULTS.md          # Performans sonuçları
├── notebooks/
│   ├── model_comparison.ipynb  # Model karşılaştırması
│   └── SkinAnalyz.ipynb       # Veri analizi
├── env.example            # Google API key örneği
├── .gitignore             # Git ignore kuralları
├── LICENSE                # MIT Lisansı
└── README.md              
```



## 📄 Lisans

Bu proje eğitim amaçlı geliştirilmiştir. Tıbbi kullanım için uygun değildir.
