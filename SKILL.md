---
name: hootbu-tasks
description: "Müşteriden, ekipten ya da kullanıcıdan gelen istekleri inceleyip kısa, numaralı bir yol haritasına çevirir; masaüstünde tik atılabilen bir site ve md dosyasıyla takip eder. Her projede çalışır. Kullanıcı /hootbu-tasks yazdığında ya da görev listesi, müşteri mesajı, toplu istek verip 'planla', 'görevleri çıkar', 'yol haritası yap' dediğinde kullan. --direkt ile çağrılırsa planı yazar ve izin beklemeden işe başlar."
---

# Hootbu Tasks

Kullanıcı, skill'i çalıştıran geliştiricidir. İstekler çoğunlukla başkasından gelir: müşteri, uygulama sahibi, ekip arkadaşı. Kimin kim olduğunu mesajdan, projeden ve memory'den çıkar. Listedeki "siz" her zaman kullanıcıdır, müşteri değil.

| Çağrı | Davranış |
|---|---|
| `/hootbu-tasks` | Planı çıkar, göster, onay bekle, sonra uygula |
| `/hootbu-tasks --direkt` | Planı çıkar, göster, beklemeden uygula |

İstek verilmeden çağrılırsa istekleri iste ve dur.

## Akış

1. **İncele.** Mesajların tamamını, eklerini ve projenin ilgili yerlerini oku. Her istek için: ne isteniyor, şu an ne durumda, web mi mobil mi, kim yapabilir.
2. **Taslağı yaz.** Aşağıdaki biçimde.
3. **İki agent'a kontrol ettir.** Aynı anda aç, ikisine de ham mesajları, taslağı ve proje yolunu ver. İkisi de yalnız okur, hiçbir şeyi değiştirmez.
   - Biri taslağı mesajlarla karşılaştırır: atlanan, yanlış anlaşılan, uydurulan istek var mı.
   - Diğeri taslağı projeyle karşılaştırır: adımlar uygulanabilir mi, sıra doğru mu, zaten yapılmış iş var mı, web/mobil ayrımı ve "sizin yapmanız gereken" işaretleri doğru mu.

   Bulguları kendin doğrula, haklı olanları taslağa işle.
4. **Eksikleri sor.** Kapsamı değiştiren bir belirsizlik ya da eklemeye değer bir öneri varsa AskUserQuestion ile kullanıcıya sor. Cevabı başkasındaysa `Sorulacaklar`a yaz. `--direkt` modunda sorma: belirsizi `Sorulacaklar`a yaz, ona bağlı olmayan her şeyi yap.
5. **Kaydet ve göster.** md'yi yaz, siteyi aç, listeyi chat'te aynı biçimde ver, altına site linkini koy.
6. **Onay.** Bayraksız modda dur ve onay bekle. Değişiklik istenirse md'yi de güncelle.
7. **Uygula.** Her adım gerçekten bitince hemen tikle. Yapılmayan ya da doğrulanmayan adımı tikleme.

## Kim yapar

Eldeki araç ve erişimle yapılabilen her şeyi kendin yap: kod, Firebase, App Store Connect, Play Console, formlar, ayarlar. Bir işi kullanıcıya yazmadan önce erişimi gerçekten dene ya da kontrol et. Yalnız onun yapabileceği adımları işaretle: hesap sahibi yetkisi, kimlik doğrulama, ödeme, imza, fiziksel cihaz gibi.

Kullanıcının adımı yolu kapatmıyorsa bekleme, kalanı bitir ve ona kalanları sonda topluca söyle. Yolu kapatıyorsa ve yapılacak başka iş kalmadıysa dur, iste.

## Canlıyı etkileyen adımlar

Mağazaya sürüm gönderme ve yayınlama, fiyat değişikliği, canlı veritabanı, veri silme, başkasına mesaj gönderme gibi geri dönüşü zor adımlar:

- Listede açıkça yaz ("canlıya alınacak", "incelemeye gönderilecek").
- `--direkt` modunda son tuşa kadar hazırla, diğer işleri bitir, sonra bunların hepsi için tek seferde AskUserQuestion ile onay al. `--direkt` bu adımlar için onay değildir.
- Bayraksız modda listenin onayı, listede açıkça yazan canlı adımları kapsar. Listede olmayan için ayrıca sor.

## Biçim

Klasör: `~/Desktop/Hootbu-Tasks/<ProjeAdı>_Task_<GG-AA-YYYY>/`, içinde `gorevler.md`. Proje adı boşluksuz. Klasör varsa: aynı isteklerin devamıysa onu güncelle, ayrı bir işse sonuna `_2` ekle. Var olan listeyi silme.

```markdown
# Örnek Uygulama · 05.03.2027

## Ödeme

### 1- [Mobil] Yıllık paketin fiyatının ödeme ekranında görünmesi isteniyor (sizden yardım gereken madde)
> "yıllık paket seçilince fiyat çıkmıyor"
- [ ] 1.1- Ödeme ekranındaki fiyat alanı düzeltilecek.
- [ ] 1.2- Mağazadaki sözleşme onaylanacak. (burası sizin yapmanız gereken kısım)
- [ ] 1.3- İşlem bitti.

## Genel

### 2- [Web] [Mobil] Destek adresinin değişmesi isteniyor
> "destek mailini yenisiyle değiştirelim"
- [ ] 2.1- Adres web sitesinde ve uygulamada değiştirilecek.
- [ ] 2.2- İşlem bitti.

## Sorulacaklar

### Ayşe Hanım (müşteri)
- [ ] S1- Yeni destek adresi hangisi olacak? (2. madde)

### Web geliştiricisi
- [ ] S2- Destek adresi web'de tek yerden mi geliyor? (2. madde)
```

Script bu biçimi okur, işaretleri harfi harfine kullan:

- Numaralar gruplar boyunca devam eder, tekrar etmez.
- Etiket `[Web]`, `[Mobil]` ya da ikisi. Başka alan gerekiyorsa `[Mağaza]`, `[Sunucu]` gibi.
- `(sizden yardım gereken madde)` başlıkta, `(burası sizin yapmanız gereken kısım)` adımda. Biri varsa diğeri de vardır.
- Alıntı mesajdan birebir, tek kısa cümle. Yazılı mesaj yoksa koyma.
- Son adım "İşlem bitti.", sonuç kontrol edilince tiklenir.
- `Sorulacaklar` soruyu cevaplayabilecek kişiye göre ayrılır: müşteri, web geliştiricisi, tasarımcı. Soru, olduğu gibi iletilebilecek açıklıkta yazılır. Soru yoksa bölümü koyma.
- Başlığa ✅ elle yazma, script koyar.

**Dil:** Kullanıcı bakınca hemen anlamalı. Adım tek kısa cümle, ne yapılacağını söyler. Dosya adı, kod, kütüphane adı, teknik gerekçe yok. Madde başına çoğunlukla 2-5 adım.

Chat'te aynı liste `- [ ]` olmadan, `1- ...` ve altında girintili `1.1- ...` olarak verilir.

## Site ve tikler

```bash
python3 ~/.claude/skills/hootbu-tasks/scripts/tasks.py open "<klasör>"
python3 ~/.claude/skills/hootbu-tasks/scripts/tasks.py tick "<klasör>" 1.1 1.2
python3 ~/.claude/skills/hootbu-tasks/scripts/tasks.py untick "<klasör>" 1.2
```

- `open` md'yi denetler, siteyi başlatır, linki yazar ve klasöre `Siteyi Aç.command` koyar. Hata verirse md'yi düzelt. Tarayıcıyı kendin açma, linki ver.
- Tikleri yalnız `tick`/`untick` ile değiştir. Site iki saniyede bir yenilenir.
- Kullanıcı da siteden tik atar ve md güncellenir. İşe başlarken, bir adımı bitirince ve md'yi düzenlemeden hemen önce md'yi yeniden oku: onun attığı tikleri geri alma, tiklediği kendi adımını yapılmış say ve ona bağlı işlere geç.

## Bitiş

Kısa yaz: ne bitti, kullanıcıya ne kaldı, kime ne sorulacak, site linki.
