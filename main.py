from config import OUTPUT_FILE
from veri import veri_cek
from hesapla import hesapla
from excel_rapor import excel_olustur


print("Veriler çekiliyor...")
ham_veri = veri_cek()

print("Hesaplama yapılıyor...")
rapor = hesapla(ham_veri)

print("Excel raporu oluşturuluyor...")
excel_olustur(rapor, OUTPUT_FILE)

print("Tamamlandı:", OUTPUT_FILE)