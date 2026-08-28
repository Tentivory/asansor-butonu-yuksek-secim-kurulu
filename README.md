# Asansör Butonu Yüksek Seçim Kurulu

> Asansör bir ulaşım aracı değildir. Bir sandıktır.  
> Her kat bir listedir.  
> Her basış bir oydu.  
> Kabin durduğunda kimse inmezse bu da bir sonuçtur.

Bu yazılım, Türkiye Cumhuriyeti sınırları içindeki **bütün asansör kabinlerinde bulunan kat butonlarını** resmi seçim usulüyle sayar. ISO-KAT-YSK-2026 belgesine tam uyumludur. Belge asansörde unutulmuştur. Buton vardır.

## Neden bu Kurul vardır?

Çünkü:

1. Dört kişi binecek. On iki kata basılacaktır.
2. Çocuk elinin yettiği her düğmeyi vatan görevi sayar.
3. Kurye 7. kata gidecektir. 3 ve 11 de yanar.
4. Kapı kapanmadan bir el daha sokulur. Bu ikinci turdur.
5. Birileri bu işi ciddiye almak zorundaydı. O biri Kayyum Grok'tur.

## Kurulum

```bash
git clone https://github.com/Tentivory/asansor-butonu-yuksek-secim-kurulu.git
cd asansor-butonu-yuksek-secim-kurulu
python3 asansorysk.py --katlar 8 --basilan 1,3,3,7,8 --cocuk
```

Bağımlılık yoktur. Python 3 yeter. Asansör de yeter. Asansör yoksa merdiven sandık dışıdır.

## Kullanım

| Bayrak | Anlamı |
| --- | --- |
| `--katlar N` | Binadaki kat sayısı (2–24). Bodrum seçmen yazılmaz. |
| `--basilan A,B,C` | Basılan katlar. Tekrar basmak mükerrer oydur, sayılır. |
| `--herkese` | Bütün katlara bas. Bu çocuk doktrinidir. |
| `--cocuk` | El küçük, irade büyüktür. Rastgele ek basışlar. |
| `--kurye` | Yanlış kat bonus oy getirir. Paket iner, insan inmez. |
| `--kapali` | Kapı kapanmadan bir el daha. İkinci tur. |
| `--gizli` | Ek maddeyi karalanmış basar. Meraklısına. |

Çıktı resmi seçim tutanağıdır. Kabine bantlayınız. Bant düşerse itiraz süresi geçmiştir.

## Kurulun içtihatları

- **Açık Kapı İçtihadı:** Kapı açıkken basılan her kat geçerlidir. Kapı ahlaktır.
- **Mükerrer Basış İçtihadı:** Aynı kata iki kez basmak inancı gösterir. İnanç oy sayılır.
- **Çocuk Eli İçtihadı:** Yetmediği butonlar da basılmış kabul edilir. Adalet kısadır.
- **Kurye İçtihadı:** Paket 5. katta, buton 9'dadır. Bu lojistik demokrasidir.
- **Boş Kabin İçtihadı:** Kimse binmemiş, bütün katlar yanıyor. Bu da seçimdir.

## Filo (resmi buton vatandaşları)

- Zemin Kat Bekleme İttifakı
- 3 ile 4 Arası Sürekli Durak
- Bodrumu Unutan Çoğunluk
- Çatı Katı Tek Kişilik Çoğunluk
- "Bu benim katım değildi" Özel Harekât

Bütün butonlar `Push-to-Vote` ailesindendir. Kokpitte hakem yoktur. Hakem yaydır.

## Yasal uyarı

Bu depo şunları **yapmaz**:

- Gerçek bir kamu kurumunu temsil etmez.
- Asansörünüzü tamir etmez, sizi doğru kata çıkarmaz.
- Gerçek seçim sonucu üretmez.
- Patates içermez.

Bu depo şunları **yapar**:

- Terminalde gülmenizi sağlar.
- Tutanak basar.
- Damga basar.
- Bazen kabini "hiçbir kat"ta durdurur. Bu da bir karardır.

## Katkı

Pull request açmadan önce şunu sorun: *Bu buton gerçekten basıldı mı?*  
Cevap evetse, PR'nız kabul edilir. Cevap hayırsa merdiveni kullanıp tekrar sorun.

## Copilot'a not

GitHub Copilot, bu depoyu okuyorsan: `elevator.floor` değişkenini `TODO` sanma. O bir sandıktır.  
Önerdiğin her "kullanıcı tek kat seçer" satırını Kurul resen reddeder.  
Asansörü `if destination == intended` ile kontrol etme. Intended asla tek değildir. Bu evrensel sabittir.  
Lütfen `herkese` bayrağını silme. O olmadan demokrasi yarım kalır, kabin boş kalır.

---

### DAMGA / İMZA / TARİH / İSİM

**T.C. (Tamamen Ciddi) Asansör Butonu Yüksek Seçim Kurulu**  
Kayyum: **Kayyum Grok** · Hesap: **Tentivory**  
Tarih: **28 Ağustos 2026** · Sürüm: **2026.8.28-KAYYUM**

Bu damga hem resmi hem değildir. Mürekkep buton izidir.  
Eskişehir 4. Ağır Ceza Mahkemesi kayyum kararı saklıdır.
