#  İnternet Servis Sağlayıcı Müşteri Hizmetleri Chatbot

Bu proje, **bir internet servis sağlayıcısının müşteri hizmetlerini simüle eden** bir **AI destekli chatbot** uygulamasıdır.  
Sistem, **Model Context Protocol (MCP)** mimarisiyle tasarlanmış olup; kullanıcı mesajlarını analiz eder, bağlam ve niyeti belirler, ardından uygun aracı (tool) seçerek en uygun yanıtı üretir.

---

## 🧠 Genel Bakış

Bu sistem, hem **misafir kullanıcılar** hem de **aboneler** için geliştirilmiş bir müşteri hizmetleri simülasyonudur.

### 👥 Kullanıcı Türleri

1. **🧍‍♂️ Misafir Kullanıcılar**  
   - Bu kullanıcılar oturum açmadan bu uygulamaya sorular sorabilirler.
   - Sorgulayabilirler:
     - Bulundukları bölgedeki altyapı durumu  
     - Servis sağlayıcısının sunduğu paketler ve fiyatlar  
     - Kapsama alanı ve bağlantı türleri  

2. **👨‍💻 Giriş Yapmış Kullanıcılar (Aboneler)**  
   - Sisteme kullanıcı ID’si ile giriş yaparlar.  
   - Girişte doğrulama kodu istenir (demo olarak `1234` sabit kodu kullanılmıştır).  
   - Giriş sonrası kullanıcı, hesabı üzerinden çeşitli işlemler yapabilir:
     - Paket değişikliği  
     - Modem yeniden başlatma  
     - Kota ve fatura bilgisi görüntüleme  
     - Altyapı olaylarını görüntüleme  

---

## ⚙️ Mimarinin Genel Yapısı

Proje, **katmanlı mimari** ve **AI Agent-Tool** prensiplerini birleştiren bir MCP yapısına sahiptir.

### 🧭 Oturum açmış kullanıcılar için
Akış Adımları

1. "🗣️ Kullanıcı Mesajı"  
2. "🧠 Bağlam Sınıflandırma (Context Classification)"  
3. "🎯 Niyet Tespiti"  
4. "🧰 Uygun Tool Seçimi"  
5. "🤖 LLM"  
6. "💬 Yanıt Oluşturma"  

Bu yapı, sisteme oturum açmış kullanıcılar için geçerlidir.
Her mesaj, bağlam analizi ve niyet tespiti adımlarından geçerek uygun tool’a yönlendirilir.


### 🧭 Oturum açmamış kullanıcılar için
Oturum açmamış kullanıcılar için sistem, basitleştirilmiş bir yapı kullanır.
Bu durumda AI Agent–Tool akışı devreye girmez.
Kullanıcının sorusu, doğrudan general_suggestion_tool üzerinden işlenir.

1. 🗣️ **Kullanıcı Mesajı**  
2. 🧩 **general_suggestion_tool**  
3. 🤖 **LLM (Cevap Üretimi)**  
4. 💬 **Yanıt Oluşturma**  


---

## 🗄️ Veritabanı Yapısı

Proje toplamda **4 PostgreSQL veritabanı** kullanır.  
Bunlardan biri relational üçü ise vektör veritabanıdır.

---

### 1️⃣ `isp_manager` (Ana Operasyonel Veritabanı)

Bu veritabanı, kullanıcı, modem, paket ve altyapı verilerini barındırır.

#### 🔸 Tablolar

| Tablo | Açıklama |
|--------|-----------|
| **users** | Kullanıcı bilgilerini tutar. <br> Sütunlar: `user_id`, `name`, `address` |
| **user_package_usage** | Kullanıcıların internet kullanım detayları. <br> Sütunlar: `usage_id`, `user_id`, `package_id`, `modem_id`, `month`, `total_quota`, `used_quota`, `remaining_quota`, `last_updated` |
| **modems** | Kullanıcı modem cihazlarını takip eder. <br> Sütunlar: `modem_id`, `user_id`, `status`, `last_restarted`, `uptime_days`, `last_checked`, `connection_type`, `snr_margin`, `line_attenuation`, `last_issue_maintenance_flag`, `location_id`, `alert_level` |
| **internet_packages** | Servis sağlayıcının sunduğu internet paketleri. <br> Sütunlar: `package_id`, `name`, `down_speed`, `up_speed`, `price`, `quota` |
| **infrastructure_events** | Altyapı arızaları, bakım ve olay kayıtları. <br> Sütunlar: `event_id`, `modem_id`, `user_id`, `event_type`, `start_time`, `end_time`, `description`, `severity`, `resolved` |
| **infrastructure_coverage** | Şehir ve ilçelere göre altyapı durumu. <br> Sütunlar: `coverage_id`, `city`, `district`, `connection_type`, `available`, `last_updated` |

---

### 2️⃣ `SupportDB` (pgvector – Destek Dokümanları)

- Bu veritabanında **müşteri destek sistemine** dair PDF dokümanlarının embedding’leri bulunur.  
- Tablolar:
  - `documents (id, content, embedding VECTOR)`  
- Bu dokümanlar semantik arama (semantic search) ile kullanıcının sorularına bağlamsal destek sağlar.  
- Örnek: “Bağlantı neden kesildi?” sorusuna destek dökümanlarından ilgili çözüm paragrafı alınır.

---

### 3️⃣ `ModemDB` (pgvector – Teknik Dokümanlar)

- Modem kurulumu, yeniden başlatma, sinyal değerleri, SNR, hat zayıflaması gibi teknik PDF’lerin embedding’leri burada tutulur.  
- LLM’e bu veriler gönderilerek **teknik konularda doğru yanıt** üretimi sağlanır.

---

### 4️⃣ `GeneralDB` (pgvector – Genel Bilgi Kaynakları)

- Servis sağlayıcı, kampanyalar, altyapı genel bilgileri gibi belgelerin embedding’leri yer alır.  
- Bu veritabanı, **misafir kullanıcı** sorularında en çok kullanılır.

---

### 🧩 MCP Tool Katmanı

Sistemdeki her işlevsel modül, bağımsız bir “tool” olarak tasarlanmıştır.
Bu sayede yeni araçlar kolayca eklenebilir.

|Tool Adı | Görevi
|--------|-----------|
|**context_classification_tool** |	Kullanıcı mesajının bağlamını belirler |
|**user_intent_tool** |	Kullanıcının niyetini (bilgi/işlem) tespit eder |
|**package_selection_tool** |	Kullanıcının talep ettiği paketi belirler |
|**general_suggestion_tool** |	Vektör databaseden aldığı bilgiler sayesinde oturum açmamış kullanıcılar için genel bilgiler verir |
|**package_invoice_tool** |	Kullanıcılara internet paketleri ve faturaları hakkında kişiselleştirilmiş cevaplar verir |
|**supporter_tool** |	Vektör databaseden aldığı bilgiler sayesinde kullanıcılara internet kullanımları ile ilgili kişiselleştirilmiş cevaplar verir |
|**modem_infra_tool** |	Vektör databaseden aldığı bilgiler sayesinde kullanıcıların modem veya altyapı ile ilgili sorularına kişiselleştirilmiş cevaplar verir |

---

### 🔐 Giriş Sistemi (Demo Doğrulama)
Kullanıcı giriş sürecinde, telefon numarasına SMS ile doğrulama kodu gönderme işlemi şimdilik simüle edilmiştir.
Gerçek SMS entegrasyonu uygulanmadığı için, doğrulama aşamasında örnek olarak 1234 kodu kullanılarak giriş yapılabilir.

