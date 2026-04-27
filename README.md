# MyDaily - Kişisel Günlük Uygulaması

MyDaily, kullanıcıların günlüklerini dijital ortamda tutmalarını sağlayan Flask tabanlı bir web uygulamasıdır. Kullanıcılar kayıt olup kişisel günlüklerini oluşturabilir, düzenleyebilir ve yönetebilirler.

## 🚀 Özellikler

- **Kullanıcı Kimlik Doğrulama**: Kayıt olma, giriş yapma ve şifremi unuttum fonksiyonları
- **Günlük Yönetimi**: Günlük oluşturma, düzenleme, silme ve görüntüleme
- **Tarih Bazlı Organizasyon**: Günlükleri tarihe göre düzenleme
- **Profil Ayarları**: Kullanıcı bilgilerini güncelleme (isim, soyisim, kullanıcı adı, e-posta, şifre)
- **Oturum Yönetimi**: Güvenli oturum açma/kapatma
- **Veri Tabanı**: CSV dosyaları ile basit ve etkili veri depolama

## 📋 Gereksinimler

- Python 3.7+
- Flask
- Pandas
- Modern bir web tarayıcısı

## 🛠️ Kurulum

1. Depoyu klonlayın:
```bash
git clone <repository-url>
cd mydaily
```

2. Gerekli kütüphaneleri yükleyin:
```bash
pip install flask pandas
```

3. Uygulamayı çalıştırın:
```bash
python -m mydaily.manage
```

## 📁 Proje Yapısı

```
mydaily/
├── mydaily/
│   ├── __init__.py          # Paket başlangıç dosyası
│   ├── app.py               # Ana uygulama modülü
│   ├── manage.py            # Flask uygulaması ve route'lar
│   ├── controllers/         # İş mantığı ve veri işlemleri
│   │   ├── __init__.py
│   │   ├── auth.py          # Kimlik doğrulama işlemleri
│   │   ├── butons.py        # Günlük buton işlemleri
│   │   ├── mail.py          # E-posta gönderme
│   │   └── sms.py           # SMS gönderme
│   ├── models/              # Veri modelleri
│   │   ├── __init__.py
│   │   ├── auth.py          # Kullanıcı modeli
│   │   └── ctypt.py         # Şifreleme işlemleri
│   ├── views/               # Flask Blueprint'leri ve route'lar
│   │   ├── __init__.py
│   │   ├── auth.py          # Giriş/kayıt sayfaları
│   │   └── content.py       # Ana içerik ve ayarlar sayfaları
│   ├── templates/           # HTML şablonları
│   │   ├── auth.html        # Giriş/kayıt formu
│   │   ├── content.html     # Ana içerik sayfası
│   │   └── settings.html    # Ayarlar sayfası
│   ├── static/              # Statik dosyalar (CSS, JS, resimler)
│   └── database/            # Veri tabanı dosyaları
└── README.md                # Bu dosya
```

## 🔧 Kullanım

### Kayıt Olma
1. Uygulamayı başlattıktan sonra açılan sayfada e-posta, isim, soyisim ve şifre bilgilerinizi girin
2. "Kayıt Ol" butonuna tıklayarak hesabınızı oluşturun

### Giriş Yapma
- Kullanıcı adı veya e-posta adresiniz ile şifrenizi kullanarak giriş yapabilirsiniz

### Günlük İşlemleri
- **Yeni Günlük**: Tarih seçip "Ekle" butonuna tıklayın
- **Günlük Açma**: Listeden günlük seçip "Aç" butonuna tıklayın
- **Kaydetme**: Yaptığınız değişiklikleri "Kaydet" butonuyla kaydedin
- **Silme**: Seçili günlüğü "Sil" butonuyla kaldırın

### Ayarlar
- "Ayarlar" butonuna tıklayarak kişisel bilgilerinizi güncelleyebilirsiniz
- İsim, soyisim, kullanıcı adı, e-posta ve şifre değişiklikleri yapılabilir

## 🗂️ Veri Tabanı Yapısı

Uygulama CSV dosyalarını veri tabanı olarak kullanır:

- `database/auth.csv`: Kullanıcı kimlik doğrulama bilgileri
- `database/opened.csv`: Aktif oturum bilgileri
- `database/{username}/`: Her kullanıcı için oluşturulan günlük dosyaları

## 🔒 Güvenlik

- Şifreler veri tabanında saklanır
- Oturum yönetimi ile güvenli erişim kontrolü
- Şifremi unuttum fonksiyonu ile geçici şifre gönderimi

## 🤝 Katkıda Bulunma

1. Depoyu fork'layın
2. Yeni bir özellik dalı oluşturun (`git checkout -b feature/new-feature`)
3. Değişikliklerinizi yapın ve commit'leyin
4. Dalınıza push'layın (`git push origin feature/new-feature`)
5. Bir Pull Request oluşturun

## 📄 Lisans

Bu proje MIT Lisansı altında dağıtılmaktadır.

## 📞 İletişim

Proje hakkında sorularınız veya önerileriniz için lütfen iletişime geçin.

---

**MyDaily** - Günlüklerinizi dijital dünyada tutmanın en kolay yolu!
