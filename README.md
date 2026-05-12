# 🪴 KOBİ-Asistan: Yapay Zeka Destekli Müşteri ve Stok Ajanı

![KOBİ-Asistan Agentic AI Mimarisi](assets/arch-diagram.png)

## 📌 Problem
Küçük ve orta ölçekli e-ticaret işletmeleri (KOBİ'ler), günlerinin büyük bir bölümünü "Kargom nerede?", "Stokta ürün var mı?" gibi operasyonel ve tekrarlayan müşteri sorularını yanıtlamakla geçiriyor. Bu durum, işletme sahiplerinin asıl işlerine (büyüme ve satış) odaklanmalarını engelliyor.

## 💡 Çözüm ve Hedef Kitlemiz
**KOBİ-Asistan**, işletmelerin müşteri iletişimini otonom hale getiren bir **Agentic AI (Aksiyon Alabilen Yapay Zeka)** projesidir. Hedef kitlemiz, yerel kooperatifler, butik satıcılar ve e-ticaret siteleridir. Müşteriler doğal dille sorular sorar, yapay zeka asistanımız ise arka planda gerekli fonksiyonları tetikleyerek veritabanını okur ve anında gerçek verilerle yanıt verir.

## ⚙️ Sistem Mimarisi (Agentic AI)
Bu projede geleneksel bir chatbot veya karmaşık RAG sistemleri yerine, Google Gemini'ın **Function Calling (Araç Kullanımı)** yeteneği kullanılmıştır.

1. **Kullanıcı:** Web arayüzünden doğal dille sorusunu sorar (Örn: "Aloe Vera var mı?").
2. **FastAPI (Backend):** Mesajı alır ve Gemini'a iletir.
3. **Gemini Agent:** Cümleyi analiz eder, bağlamı anlar ve otonom olarak `get_stock_status()` Python fonksiyonunu tetiklemeye karar verir.
4. **Veri Katmanı:** Fonksiyon, `database.json` dosyasını okur ve sonucu ajana döndürür.
5. **Yanıt:** Ajan, aldığı ham veriyi insansı ve nazik bir metne çevirerek müşteriye iletir.

## 🚀 Nasıl Çalıştırılır?

Projenin hiçbir harici veritabanı kurulumuna ihtiyacı yoktur (MVP odaklı geliştirilmiştir).

**1. Gerekli kütüphaneleri kurun:**
pip install fastapi uvicorn google-generativeai pydantic

**2. API Anahtarınızı ekleyin:**
`main.py` dosyası içindeki `API_KEY` değişkenine kendi Google AI Studio anahtarınızı yazın.

**3. Sunucuyu başlatın:**
uvicorn main:app --reload

**4. Arayüze Erişin:**
Tarayıcınızdan `http://127.0.0.1:8000/` adresine giderek asistanla konuşmaya başlayabilirsiniz.