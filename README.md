# 📝 YbBlog - Django Blog Sitesi

Modern ve kullanıcı dostu bir blog sitesi. Django framework'ü kullanılarak geliştirilmiştir.

## 🌟 Özellikler

- ✅ **Kullanıcı Yönetimi**: Kayıt ol, giriş yap, çıkış yap
- ✅ **Makale Yönetimi**: Makale oluştur, düzenle, sil, listele
- ✅ **Zengin Metin Editörü**: CKEditor ile gelişmiş makale yazma
- ✅ **Yorum Sistemi**: Makalelere yorum yapabilme
- ✅ **Resim Yükleme**: Makale resimlerini yükleme ve görüntüleme
- ✅ **Arama Özelliği**: Makale başlıklarında arama
- ✅ **Responsive Tasarım**: Bootstrap ile mobil uyumlu arayüz
- ✅ **Kullanıcı Dashboard'u**: Kişisel makale yönetim paneli

## 🛠️ Teknolojiler

- **Backend**: Django 4.2+
- **Frontend**: Bootstrap 4, HTML5, CSS3, JavaScript
- **Veritabanı**: SQLite (geliştirme için)
- **Ek Kütüphaneler**:
  - django-crispy-forms (form stillendirme)
  - django-ckeditor (zengin metin editörü)
  - django-cleanup (otomatik dosya temizleme)

## 📦 Kurulum

### Gereksinimler
- Python 3.8+
- pip

### Adım Adım Kurulum

1. **Projeyi klonlayın**
   ```bash
   git clone https://github.com/KULLANICI_ADINIZ/django-blog-projesi.git
   cd django-blog-projesi
   ```

2. **Virtual environment oluşturun**
   ```bash
   python -m venv venv
   
   # Windows için:
   venv\Scripts\activate
   
   # macOS/Linux için:
   source venv/bin/activate
   ```

3. **Gerekli paketleri yükleyin**
   ```bash
   pip install -r requirements.txt
   ```

4. **Veritabanı migration'larını çalıştırın**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

5. **Süper kullanıcı oluşturun (isteğe bağlı)**
   ```bash
   python manage.py createsuperuser
   ```

6. **Static dosyaları toplayın**
   ```bash
   python manage.py collectstatic
   ```

7. **Sunucuyu başlatın**
   ```bash
   python manage.py runserver
   ```

8. **Tarayıcıda açın**: http://127.0.0.1:8000/

## 📁 Proje Yapısı

```
blog/
├── article/                 # Makale uygulaması
│   ├── models.py           # Article ve Comment modelleri
│   ├── views.py            # Makale view'ları
│   ├── forms.py            # Makale formları
│   └── urls.py             # Makale URL'leri
├── user/                    # Kullanıcı uygulaması
│   ├── views.py            # Kullanıcı view'ları
│   ├── forms.py            # Giriş ve kayıt formları
│   └── urls.py             # Kullanıcı URL'leri
├── templates/               # HTML şablonları
│   ├── layout.html         # Ana layout
│   ├── index.html          # Ana sayfa
│   ├── articles.html       # Makale listesi
│   ├── detail.html         # Makale detay
│   └── include/            # Ortak bileşenler
├── static/                  # CSS, JS, resim dosyaları
├── media/                   # Yüklenen dosyalar
├── manage.py               # Django yönetim scripti
└── requirements.txt        # Python bağımlılıkları
```

## 🚀 Kullanım

### Yeni Makale Oluşturma
1. Siteye kayıt olun veya giriş yapın
2. "Kontrol Paneli" sekmesine gidin
3. "Makale Ekle" butonuna tıklayın
4. Makale başlığı, içerik ve resim ekleyin
5. "Oluştur" butonuna tıklayın

### Makale Düzenleme
1. Kontrol panelinden makalenizi bulun
2. "Düzenle" butonuna tıklayın
3. Değişiklikleri yapın ve kaydedin

### Yorum Yapma
1. Herhangi bir makale detay sayfasına gidin
2. Sayfanın altındaki yorum formunu doldurun
3. "Yorum Yap" butonuna tıklayın

## 🔧 Yapılandırma

### Ayarlar (settings.py)
- **Dil**: Türkçe (`LANGUAGE_CODE = 'tr'`)
- **Zaman Dilimi**: İstanbul (`TIME_ZONE = 'Europe/Istanbul'`)
- **Debug**: Geliştirme ortamında True, production'da False olmalı

### Medya Dosyaları
- Yüklenen dosyalar `media/` klasöründe saklanır
- Makale resimleri `media/article/` altında saklanır

## 🔒 Güvenlik Notları

⚠️ **Production için önemli değişiklikler:**

1. `settings.py` dosyasında:
   - `DEBUG = False` yapın
   - `SECRET_KEY`'i değiştirin
   - `ALLOWED_HOSTS` listesini güncelleyin

2. Güvenli veritabanı kullanın (PostgreSQL önerilir)

3. HTTPS kullanın

## 🤝 Katkıda Bulunma

1. Bu projeyi fork edin
2. Yeni bir branch oluşturun (`git checkout -b feature/yeni-ozellik`)
3. Değişikliklerinizi commit edin (`git commit -am 'Yeni özellik: açıklama'`)
4. Branch'inizi push edin (`git push origin feature/yeni-ozellik`)
5. Pull Request oluşturun

## 📝 Lisans

Bu proje MIT lisansı altında lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

## 🐛 Bilinen Sorunlar

- Büyük dosya yüklemelerinde timeout oluşabilir
- Pagination henüz eklenmemiş
- Email bildirimleri mevcut değil

## 🔮 Gelecek Özellikler

- [ ] Kategori sistemi
- [ ] Email bildirimleri
- [ ] Sosyal medya paylaşımı
- [ ] Gelişmiş arama filtreleri
- [ ] Kullanıcı profil sayfaları
- [ ] REST API
- [ ] Çoklu dil desteği

## 📞 İletişim

Herhangi bir sorunuz veya öneriniz varsa lütfen issue açın veya benimle iletişime geçin.

---

⭐ Eğer bu proje işinize yaradıysa, lütfen yıldızlamayı unutmayın!
