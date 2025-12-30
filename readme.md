# Demir-Çelik: Otonom İK ve Disiplin Ajanı (AI Agent)

Bu proje, Google **Gemini 2.5 Pro** modellerini kullanarak geliştirilmiştir

![İş Başvuru Formu Analizi](tahsin.jpg)
*> **Not:** Yukarıdaki görseldeki el yazısı içeren form, gerçek kişisel verileri korumak ve AI modelini test etmek amacıyla tarafımca Python  Pillow kütüphanesi kullanılarak sentetik olarak oluşturulmuştur.*

## Projenin Amacı

Büyük ölçekli sanayi kuruluşlarında (Demir-Çelik vb.) İnsan Kaynakları ve İş Güvenliği süreçlerindeki insan hatasını minimize etmek. Ajan, sadece soruları cevaplamaz; yönetmelik maddeleri ile personel verilerini çapraz sorgulayarak **"Dedektif Modu"**nda risk analizi yapar.

## Temel Yetenekler

### 1. ReAct (Reasoning + Acting) Mimarisi

Agent, bir soruyu cevaplarken doğrudan tahminde bulunmaz. İnsan gibi düşünme adımlarını izler:

* **Thought:** "Önce personelin ceza puanına bakmalıyım, sonra yönetmelikteki ceza karşılığını bulmalıyım."
* **Action:** Veritabanı sorgusu (`query_employee_db`) veya Yönetmelik taraması (`search_regulations`).
* **Observation:** Elde ettiği veriyi yorumlar ve sonuca varır.

### 2. RAG (Retrieval-Augmented Generation) ile Mevzuat Hakimiyeti

Model, 25 maddelik kurgusal "TİTAN DEMİR-ÇELİK A.Ş. GENEL YÖNETİM, İK VE DİSİPLİN ANAYASASI"nı vektörel olarak tarar.

* *"Hafta sonu mesaisi kime ödenir?"* gibi sorularda Mavi Yaka/Beyaz Yaka ayrımını yönetmelikten öğrenip cevaplar.

### 3. Multimodal (Görsel) Analiz ve Risk Tespiti

Proje, **Gemini Vision (VLM)** yeteneklerini kullanarak fiziksel belgeleri okur ve yorumlar.

* **Senaryo:** Adayın el yazısı ile doldurduğu başvuru formunu okur.
* **Analiz:** Adayın başvurduğu pozisyon (Örn: Vinç Operatörü) ile sağlık beyanı (Örn: Diyabet) arasındaki ilişkiyi analiz eder.
* **Karar:** "Diyabet hastası birinin vinç kullanması İSG açısından RİSKLİDİR" sonucunu çıkarır.

---

## Örnek Senaryolar ve Akıl Yürütme (Reasoning)

Agent, aşağıdaki karmaşık durumları çözmek için çok adımlı düşünme protokollerini kullanır:

| Senaryo Tipi                                       | Örnek Soru (Prompt)                                                                   | Agent'ın Çözüm Yolu (Mantık Akışı)                                                                                                                                                                                                                                     |
| :------------------------------------------------- | :------------------------------------------------------------------------------------- | :----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **🕵️ Dedektif Modu (Gizli Hak Kontrolü)** | *"25 Aralık'ta Selin Çelik işe gelmedi ve izin bildirmedi. Değerlendir?"*        | 1. Personel DB'den Selin'in doğum tarihini çeker (25.12.1995).`<br>`2. Tarihlerin çakıştığını görür.`<br>`3. Yönetmelikteki "Doğum Günü İzni" maddesini bulur.`<br>`4. **Sonuç:** "Ceza verilemez, aksine 1.000 TL prim yatırılmalıdır." der. |
| **🔗 Zincirleme İhmal (Amir Sorumluluğu)** | *"Hasan Çekiç, personeli Osman Vinç'in baret takmadığını gördü ama sustu."* | 1.**Osman Vinç:** "KKD Kullanmama" suçundan 50 puan ceza alır.`<br>`2. **Hasan Çekiç:** Amir olduğu için yönetmelik dışı inisiyatifle "İhmal/Göz Yumma"dan 25 puan ceza alır.`<br>`3. İkisinin de fesih riskini ayrı ayrı hesaplar.           |
| **⚖️ Kavga ve Fesih Analizi**              | *"Ahmet ve Ali kavga etti. Kim kovulur?"*                                            | İki personelin mevcut puanlarına "Kavga Cezası (70 Puan)" ekler. Ahmet'in puanı 100'ü geçtiği için "Fesih", Ali 90'da kaldığı için "Son İhtar" kararı verir.                                                                                                     |
| **👁️ Görsel (VLM) Analizi**               | *İş Başvuru Formu Görseli*                                                       | Formdaki el yazısını okur. "Vinç Operatörü" başvurusu ile "Diyabet" hastalığını eşleştirir. "Şeker düşmesi riski vinçte ölümcüldür" diyerek**Red** önerisi verir.                                                                                  |

## Karşılaşılan Sorunlar ve Teknik Çözümler (Hallucination Handling)

Geliştirme sürecinde LLM'lerin sıkça yaptığı "Halüsinasyon" (gerçek olmayan bilgiyi uydurma) problemlerine karşı özel Python algoritmaları geliştirilmiştir:

### 1. "Observation" Uydurma Sorunu ve Çözümü

**Sorun:** Model, bir `Action` (Sorgu) çağrısı yaptıktan sonra durup gerçek veriyi beklemek yerine, sanki veritabanından cevap gelmiş gibi sahte bir `Observation` yazarak devam ediyordu.
**Çözüm:** `agent.py` içindeki döngüye **"Critical Scissor Logic"** (Makas Mantığı) eklendi.

```python
# Eğer model Action'dan sonra Observation uydurursa, metni oradan kesiyoruz:
if "Action:" in response and "Observation:" in response:
    response = response.split("Observation:")[0].strip()
```

## Dosya Yapısı

* `agent.ipynb`: Projenin ana beyni. Agent sınıfı, Tool tanımları ve RAG yapısı burada bulunur.
* `tahsin.jpg`: VLM testleri için Python ile oluşturulmuş sentetik başvuru formu.
* `requirements.txt`: Gerekli kütüphaneler.
