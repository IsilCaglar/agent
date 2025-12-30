from PIL import Image, ImageDraw, ImageFont
import os

def create_form_pdf_and_jpg():
    # A4 Boyutları (Yaklaşık 150 DPI kalitesinde)
    WIDTH, HEIGHT = 1240, 1754
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    GRAY = (230, 230, 230)

    # Resmi oluştur
    img = Image.new('RGB', (WIDTH, HEIGHT), WHITE)
    draw = ImageDraw.Draw(img)

    # --- FONT AYARLARI ---
    try:
        # Windows standart fontları
        font_title = ImageFont.truetype("arialbd.ttf", 40)
        font_header = ImageFont.truetype("arialbd.ttf", 26)
        font_text = ImageFont.truetype("arial.ttf", 24)
        font_small = ImageFont.truetype("arial.ttf", 18)
    except IOError:
        # Font yoksa varsayılan
        font_title = ImageFont.load_default()
        font_header = ImageFont.load_default()
        font_text = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # --- BAŞLIK ---
    title1 = "DEMİR - ÇELİK SANAYİ"
    title2 = "PERSONEL İŞ BAŞVURU FORMU"
    
    # Başlığı ortala
    w1 = draw.textbbox((0, 0), title1, font=font_title)[2]
    draw.text(((WIDTH - w1)/2, 60), title1, fill=BLACK, font=font_title)
    
    w2 = draw.textbbox((0, 0), title2, font=font_title)[2]
    draw.text(((WIDTH - w2)/2, 110), title2, fill=BLACK, font=font_title)

    # Uyarı
    note = "(Lütfen formu eksiksiz doldurunuz)"
    wn = draw.textbbox((0, 0), note, font=font_small)[2]
    draw.text(((WIDTH - wn)/2, 165), note, fill=BLACK, font=font_small)

    # --- TABLO YAPISI ---
    start_y = 210
    row_h = 65
    margin = 50
    col1_w = 550 # Soru sütunu genişliği
    
    questions = [
        ("KİŞİSEL BİLGİLER", "HEADER"),
        ("Adınız Soyadınız", ""),
        ("TC Kimlik No", ""),
        ("Doğum Yeri ve Tarihi", ""),
        ("İkamet Adresi", ""),
        ("Cep Telefonu", ""),
        ("Kan Grubu / Medeni Hal", ""),
        
        ("MESLEKİ YETERLİLİK (DEMİR-ÇELİK)", "HEADER"),
        ("Başvurulan Bölüm", "(Kaynak / Döküm / Vinç / Bakım)"),
        ("MYK Yeterlilik Belgesi", "Var / Yok (Varsa Belge No)"),
        ("Ustalık / Kalfalık Belgesi", ""),
        ("Kullandığınız Ekipmanlar", "(Gazaltı, Pota, Gezer Vinç, CNC vb.)"),
        ("Ağır Sanayi Tecrübesi", "Var / Yok (Yıl?)"),
        ("En Son Çalışılan Firma", ""),
        
        ("SAĞLIK VE ÇALIŞMA ŞARTLARI", "HEADER"),
        ("Vardiyalı Çalışmaya Engel Durum", "Var / Yok"),
        ("Sıcaklık/Toz/Gürültü Hassasiyeti", "Var / Yok"),
        ("Yükseklik / Kapalı Alan Korkusu", "Var / Yok"),
        ("Kronik Rahatsızlık / Engel Durumu", "Var / Yok"),
        
        ("BEKLENTİLER", "HEADER"),
        ("Talep Edilen Ücret (Net)", ""),
        ("İşe Başlayabileceğiniz Tarih", "")
    ]

    current_y = start_y

    for q_text, placeholder in questions:
        if placeholder == "HEADER":
            # Gri Başlık Şeridi
            current_y += 15
            draw.rectangle([margin, current_y, WIDTH-margin, current_y+45], fill=GRAY, outline=BLACK)
            
            w_h = draw.textbbox((0, 0), q_text, font=font_header)[2]
            draw.text(((WIDTH - w_h)/2, current_y+10), q_text, fill=BLACK, font=font_header)
            current_y += 45
        else:
            # Soru Kutusu
            draw.rectangle([margin, current_y, margin+col1_w, current_y+row_h], outline=BLACK, width=2)
            # Dikey ortalama hesabı
            th = draw.textbbox((0, 0), q_text, font=font_text)[3] - draw.textbbox((0, 0), q_text, font=font_text)[1]
            draw.text((margin+15, current_y + (row_h-th)/2), q_text, fill=BLACK, font=font_text)
            
            # Cevap Kutusu
            draw.rectangle([margin+col1_w, current_y, WIDTH-margin, current_y+row_h], outline=BLACK, width=2)
            if placeholder:
                ph = draw.textbbox((0, 0), placeholder, font=font_small)[3] - draw.textbbox((0, 0), placeholder, font=font_small)[1]
                draw.text((margin+col1_w+15, current_y + (row_h-ph)/2), placeholder, fill=(120,120,120), font=font_small)
            
            current_y += row_h

    # --- İMZA BÖLÜMÜ ---
    sign_y = current_y + 80
    
    # Tarih Alanı
    draw.text((margin+80, sign_y), "TARİH", fill=BLACK, font=font_header)
    draw.text((margin+50, sign_y+50), "..... / ..... / 202...", fill=BLACK, font=font_text)
    
    # İmza Alanı
    sign_label = "AD SOYAD / İMZA"
    ws = draw.textbbox((0, 0), sign_label, font=font_header)[2]
    draw.text((WIDTH-margin-ws-80, sign_y), sign_label, fill=BLACK, font=font_header)
    
    dots = "............................."
    wd = draw.textbbox((0, 0), dots, font=font_text)[2]
    draw.text((WIDTH-margin-wd-50, sign_y+50), dots, fill=BLACK, font=font_text)

    # --- KAYDETME (JPG ve PDF) ---
    
    # 1. JPG Olarak Kaydet
    jpg_filename = "Demir_Celik_Formu.jpg"
    img.save(jpg_filename, "JPEG", quality=95)
    
    # 2. PDF Olarak Kaydet
    pdf_filename = "Demir_Celik_Formu.pdf"
    # PDF kaydederken resolution=100.0 vererek boyutun A4 gibi davranmasını sağlıyoruz
    img.save(pdf_filename, "PDF", resolution=100.0)

    print(f"İşlem tamam!")
    print(f"Görsel: {os.path.abspath(jpg_filename)}")
    print(f"PDF   : {os.path.abspath(pdf_filename)}")

if __name__ == "__main__":
    create_form_pdf_and_jpg()