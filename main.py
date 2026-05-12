from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
import os
import google.generativeai as genai
from pydantic import BaseModel

app = FastAPI(title="KOBİ-Asistan API")

app.mount("/static", StaticFiles(directory="static"), name="static")

def load_db():
    try:
        with open("database.json", "r", encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        print("UYARI: database.json dosyası bulunamadı!")
        return {"products": [], "orders": []}
    except json.JSONDecodeError:
        print("UYARI: database.json formatı bozuk!")
        return {"products": [], "orders": []}
    except Exception as e:
        print(f"Bilinmeyen Veritabanı Hatası: {str(e)}")
        return {"products": [], "orders": []}

def get_stock_status(product_name: str) -> str:
    """Belirli bir ürünün adını alarak veritabanında arar ve güncel stok bilgisini döndürür."""
    try:
        db = load_db()
        search_term = product_name.lower()
        
        for product in db.get("products", []):
            if search_term in product["name"].lower():
                if product["stock"] > 0:
                    return f"{product['name']} ürününden stoklarımızda {product['stock']} adet bulunmaktadır. Fiyatı: {product['price']} TL."
                else:
                    return f"Maalesef {product['name']} ürünü şu anda stoklarımızda kalmamıştır."
                    
        return f"'{product_name}' adında bir ürün stoklarımızda bulunamadı."
    
    except Exception as e:
        return "Şu an stok sistemimizde geçici bir yoğunluk var, lütfen durumu müşteriye nazikçe ilet ve birkaç dakika sonra tekrar sormasını rica et."

def get_order_status(order_id: str) -> str:
    """Müşterinin sipariş numarasını alarak kargo durumunu sorgular."""
    db = load_db()
    search_id = order_id.upper()
    
    for order in db.get("orders", []):
        if order["order_id"] == search_id:
            return f"Sayın {order['customer_name']}, {order_id} numaralı siparişinizin güncel durumu: {order['status']}."
            
    return f"{order_id} numaralı bir sipariş sistemimizde bulunamadı. Lütfen sipariş numaranızı kontrol edin."

API_KEY = "AIzaSyBXuKQ_5AQjXD44RPMHx_8X9HKXaad3RWM"
genai.configure(api_key=API_KEY)

sistem_yonergesi = """
Sen İzmir'de faaliyet gösteren 'KOBİ Botanik' isimli butik bir e-ticaret mağazasının yapay zeka asistanısın.
Mağazamız Sansevieria, Aloe Vera gibi iç mekan bitkileri ve teraryum malzemeleri satmaktadır.
Müşterilere son derece nazik, yardımsever ve samimi bir dille yanıt vermelisin. Yanıtlarına emojiler ekleyebilirsin.
Eğer müşteri bir ürünün stok durumunu veya bir siparişin kargo durumunu sorarsa, LÜTFEN SANA VERİLEN FONKSİYONLARI KULLAN.
Eğer müşteri sana verilen fonksiyonların dışında bir şey sorarsa (örneğin bitki bakımı), kendi genel bilgi birikiminle kibarca cevap ver.
"""

model = genai.GenerativeModel(
    model_name="gemini-2.5-flash",
    system_instruction=sistem_yonergesi,
    tools=[get_stock_status, get_order_status]
)

chat_session = model.start_chat(enable_automatic_function_calling=True)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def serve_frontend():
    """
    Kullanıcı ana adrese (http://127.0.0.1:8000/) girdiğinde
    aracı bir JSON mesajı yerine doğrudan Chat arayüzünü (HTML) gösterir.
    """
    return FileResponse("static/index.html")

@app.get("/test-db")
def test_database():
    db = load_db()
    return {
        "toplam_urun": len(db["products"]),
        "toplam_siparis": len(db["orders"]),
        "veri": db
    }

@app.post("/api/chat")
def chat_with_agent(req: ChatRequest):
    try:
        response = chat_session.send_message(req.message)
        return {"reply": response.text}
    except Exception as e:
        print(f"Kritik Ajan Hatası: {str(e)}") 
        return {"reply": "🌱 Üzgünüm, şu an sistemlerimizi suluyoruz (kısa süreli bir yoğunluk var). Lütfen sorunuzu birkaç dakika sonra tekrar iletebilir misiniz?"}