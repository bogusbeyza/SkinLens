# 🔬 Model Eğitimi Süreci

## 📊 Veri Seti
- **Kaynak:** HAM10000 (Human Against Machine with 10000 training images)
- **Kaggle:** https://www.kaggle.com/datasets/kmader/skin-cancer-mnist-ham10000
- **Sınıf Sayısı:** 7 farklı cilt lezyonu türü
- **Eğitim/Test:** 8012/2003 görüntü

## 🎯 Model Mimarisi
- **Base Model:** MobileNetV2 (ImageNet pretrained)
- **Transfer Learning:** İki aşamalı eğitim
- **Input Size:** 224x224x3
- **Output:** 7 sınıf (softmax)

## ⚙️ Eğitim Parametreleri
- **Optimizer:** Adam
- **Learning Rate:** 0.001 → 0.00001 (fine-tuning)
- **Batch Size:** 32
- **Epochs:** 10 (warm-up) + 10 (fine-tuning)
- **Class Weights:** Balanced (dengesiz veri için)

## 📈 Sonuçlar
- **Validation Accuracy:** %62.46
- **Best Epoch:** 3 (warm-up aşaması)
- **Model Size:** 9.7 MB

## 🔧 Data Augmentation
- Rotation: ±20°
- Width/Height shift: ±10%
- Zoom: ±10%
- Horizontal flip: Enabled
- Normalization: 0-1 scaling

## 🎭 Sınıf Dağılımı
| Sınıf | Açıklama | Görüntü Sayısı |
|-------|----------|----------------|
| nv    | Melanositik Nevüs | ~6000 |
| mel   | Melanom | ~1100 |
| bkl   | İyi Huylu Keratoz | ~1000 |
| bcc   | Bazal Hücreli Karsinom | ~500 |
| akiec | Aktinik Keratoz | ~300 |
| vasc  | Vasküler Lezyon | ~150 |
| df    | Dermatofibrom | ~100 |
