import discord  # Discord kütüphanesini içe aktarıyoruz
from discord.ext import commands  # Komut sistemi için gerekli modülü içe aktarıyoruz
import os 
from model import get_class

# Botun çalışması için gerekli izinleri belirliyoruz
intents = discord.Intents.default()
intents.messages = True  # Mesajları okuyabilmesi için izin veriyoruz
intents.guilds = True  # Sunuculara erişim izni veriyoruz
intents.message_content = True  # Mesaj içeriğini okuyabilmesi için gerekli izin

# Botu oluşturuyoruz ve komut ön ekini '!' olarak belirliyoruz
bot = commands.Bot(command_prefix="!", intents=intents)

#GÖRSELLER İÇİN KLASÖRÜ OLUŞTURUYORUZ
IMAGE_DIR="images"
os.makedirs(IMAGE_DIR,exist_ok=True) 

@bot.event
async def on_ready():
    print(f"Bot {bot.user} olarak giriş yaptı!")


@bot.command()
async def hello(ctx):
    await ctx.send("Merhaba! Ben bir AI botuyum. Size nasıl yardımcı olabilirim?")
@bot.command()
async def examine(ctx):
    if ctx.message.attachments:
        for attachment in ctx.message.attachments:
            file_name=attachment.filename
            file_path= os.path.join(IMAGE_DIR, file_name)
            await attachment.save(file_path)
            classname,score= get_class(file_path)
            await ctx.send("Görseliniz kayıt oldu!")
            await ctx.send(f"Sizin görselinizin sınıfı:{classname,score}")
            if classname=="cat":
                 await ctx.send("Kediler etobur hayvanlardır ve sağlıklı kalmaları için mutlaka et içeren kaliteli mama ve sürekli temiz suya ihtiyaç duyarlar; çok temiz canlılar oldukları için kum kaplarının düzenli temizlenmesi gerekir ve genelde tuvalet eğitimi kolaydır. Günün büyük kısmını, yaklaşık 12–16 saatini uyuyarak geçirirler, bu tamamen normaldir ve doğalarından gelir. Kediler bağımsız görünseler de sahiplerine bağlanır, ilgi görmekten hoşlanır ve kendilerini güvende hissetmek isterler. Tırmalama davranışı yaramazlık değil doğal bir ihtiyaçtır, bu yüzden tırmalama tahtası sağlanmalıdır. Ortalama 12–18 yıl yaşayabildikleri için uzun süreli bakım ve sorumluluk gerektirirler ve doğru bakım, temizlik, beslenme ve ilgi ile sağlıklı ve mutlu bir yaşam sürerler.")
            else:
                await ctx.send("Köpekler et ağırlıklı beslenen hepçil hayvanlardır ve sağlıklı kalmaları için kaliteli mama ve sürekli temiz suya ihtiyaç duyarlar; düzenli beslenme, temizlik ve bakım onların sağlığı için çok önemlidir. Sahiplerine çok bağlıdırlar, ilgi, sevgi ve günlük etkileşim isterler ve yalnız kalmayı kedilere göre daha zor tolere ederler. Günlük egzersize ihtiyaç duyarlar, yürüyüş yapmak hem fiziksel hem psikolojik sağlıkları için gereklidir. Köpekler eğitilebilir hayvanlardır ve temel komutları öğrenebilirler, bu da yaşamı hem köpek hem sahibi için daha kolay ve güvenli hale getirir. Ortalama yaşam süreleri genelde 10–15 yıl arasındadır ve doğru bakım, beslenme, egzersiz ve ilgi ile mutlu ve sağlıklı bir yaşam sürerler. 🐕")
    else:
         await ctx.send("Oh no!Görsel göndermeyi unuttunuz?")
bot.run("Token")
