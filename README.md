<p align="center">
  <img src="media/icon.png" alt="" width="88" height="88">
</p>

<h1 align="center">Hootbu Tasks</h1>

<p align="center">
  <strong>Turn a pile of client messages into a roadmap you can tick off.</strong>
</p>

<p align="center">
  <a href="https://claude.com/claude-code"><img src="https://img.shields.io/badge/Claude%20Code-skill-d97757" alt="Claude Code skill"></a>
  <img src="https://img.shields.io/badge/platform-macOS-007ACC" alt="Platform: macOS">
  <img src="https://img.shields.io/badge/dependencies-none-2E7D32" alt="No dependencies">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-yellow" alt="License: MIT"></a>
</p>

<details>
<summary><b>🇹🇷&nbsp; Türkçe</b> &nbsp;</summary>
<br>

Müşteri on mesaj atar: biri web, biri mobil, biri ikisi birden, birinin cevabı da başkasında. Bu skill'e mesajları olduğu gibi yapıştırırsınız. Claude inceler, bakınca anlaşılan numaralı bir listeye çevirir, onayınızı alır ve işi yaparken biten adımları tikler.

<p align="center">
  <img src="docs/demo.gif" alt="Solda görev sitesi, sağda md dosyası. Claude bir adımı bitirince ikisinde de tikleniyor, siteden atılan tik de dosyaya yazılıyor." width="900">
</p>

## Ne yapar

- Her isteği tek kısa cümlelik adımlara böler. Dosya adı, kod, teknik gerekçe yok.
- Maddeleri `[Web]`, `[Mobil]` ya da ikisi birden diye etiketler, altına isteğin geçtiği cümleyi koyar.
- Yapabildiği her şeyi kendi üstlenir, gerçekten sizin yapmanız gerekenleri ayrıca işaretler.
- Listeyi size göstermeden önce iki agent'a kontrol ettirir: biri mesajlarla, diğeri projeyle karşılaştırır.
- Belirsiz kalanları cevaplayacak kişiye göre ayırır: müşteri, web geliştiricisi, tasarımcı.
- Listeyi masaüstüne md olarak kaydeder, tik atabildiğiniz bir sitede gösterir.

## Kurulum

```bash
git clone https://github.com/hootbu/hootbu-tasks.git ~/.claude/skills/hootbu-tasks
```

Claude Code'u yeniden başlatın.

## Kullanım

Mesajları komutla birlikte yapıştırın.

| Komut | Ne yapar |
|---|---|
| `/hootbu-tasks` | Listeyi çıkarır, onayınızı bekler, sonra uygular |
| `/hootbu-tasks --direkt` | Listeyi çıkarır, beklemeden işe başlar |

Her liste kendi klasöründe durur:

```
~/Desktop/Hootbu-Tasks/KafeApp_Task_12-03-2027/
├── gorevler.md
└── Siteyi Aç.command
```

Claude size sitenin linkini verir. Bilgisayarı yeniden başlattıysanız `Siteyi Aç.command` dosyasına çift tıklayın. Sitedeki “Bende olanlar” düğmesi yalnız size kalan adımları gösterir.

## Uyduğu kurallar

**Canlıya sormadan dokunmaz.** Mağazaya gönderme, fiyat, canlı veritabanı, veri silme ve başkasına mesaj atma `--direkt` ile bile onayınızı bekler. Hepsini hazırlar, en sonda tek seferde sorar.

**Bitmeyen iş tiklenmez.** Tik, adım gerçekten yapılıp kontrol edilince atılır.

**Sizin tikiniz geçerlidir.** Siteden tiklediğiniz adımı yapılmış sayar, geri almaz, ona bağlı işlere geçer.

**Size yazmadan önce dener.** Bir adımı size bırakmadan önce kendi erişimiyle yapılıp yapılamadığına bakar.

## Bilinmesi gerekenler

**macOS için yazıldı.** Yalnız Python 3 gerekir, paket kurulmaz.

**Site yalnız kendi bilgisayarınızda çalışır.** Sunucu `127.0.0.1:4747` adresini dinler, dışarıya kapalıdır.

**md biçimi önemlidir.** Site dosyayı satır satır okur. Elle düzenlerseniz numaraları ve `- [ ]` işaretlerini koruyun.

## Lisans

MIT © Emir Yorgun

<hr>
</details>

A client sends ten messages. One is about the web, one about the app, one about both, and one needs an answer from somebody else. Paste them in as they are. Claude works through them, turns them into a numbered list you understand at a glance, gets your approval, and ticks off each step as it finishes the work.

<p align="center">
  <img src="docs/demo-en.gif" alt="The task site on the left and the Markdown file on the right. When Claude finishes a step it is ticked in both, and a tick made on the site is written to the file." width="900">
</p>

## What it does

- Breaks each request into steps of one short sentence. No file names, code or technical reasoning.
- Tags items as web, mobile or both, and quotes the sentence the request came from.
- Takes on everything it can do itself and marks the steps that really need you.
- Has two agents check the list before you see it: one against the messages, one against the project.
- Sorts open questions by who can answer them: the client, the web developer, the designer.
- Saves the list to your desktop as Markdown and shows it on a site where you can tick things off.

## Install

```bash
git clone https://github.com/hootbu/hootbu-tasks.git ~/.claude/skills/hootbu-tasks
```

Restart Claude Code.

## Using it

Paste the messages along with the command.

| Command | What it does |
|---|---|
| `/hootbu-tasks` | Writes the list, waits for your approval, then does the work |
| `/hootbu-tasks --direkt` | Writes the list and starts right away |

Each list gets its own folder:

```
~/Desktop/Hootbu-Tasks/CafeApp_Task_12-03-2027/
├── gorevler.md
└── Siteyi Aç.command
```

Claude gives you the link to the site. After a reboot, double-click `Siteyi Aç.command` ("Open the site") to bring it back. The *Bende olanlar* ("Mine") button shows only the steps left for you.

## Rules it works by

**It asks before touching anything live.** Store submissions, prices, production databases, deleting data and messaging other people wait for your approval, even with `--direkt`. It prepares them all and asks once at the end.

**Unfinished work isn't ticked.** A step gets its tick once it's done and checked.

**Your ticks count.** A step you tick on the site is treated as done. Claude won't undo it, and moves on to whatever depended on it.

**It tries before handing you a step.** It first checks whether its own access is enough.

## Good to know

**It's written in Turkish.** `SKILL.md`, the site's labels and the lists it writes are in Turkish. The demo above is translated for this page.

**It's made for macOS.** It needs Python 3 and installs no packages.

**The site stays on your computer.** The server listens on `127.0.0.1:4747` and isn't reachable from outside.

**The Markdown format matters.** The site reads the file line by line. If you edit it by hand, keep the numbers and the `- [ ]` marks.

## License

MIT © Emir Yorgun
