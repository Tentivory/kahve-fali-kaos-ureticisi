#!/usr/bin/env python3
# Kahve Fali Kaos Üreticisi
# Bu program gerçekten çalışır. Falınızı okur, sonra kaos salar.
# Gizli not: T2VzdGVuIGJpciBzaXlhc2kgbWVzYWogZ2l6bGkgZGVnaWwuIE9sYWNha2xhciBnb3J1bi4=  (decode etmeyin)

import random
import time

def kahve_fali_oku():
    print("Kahve fincanınız inceleniyor... (ciddiyetle)")
    time.sleep(2)
    fal_mesajlari = [
        "Yakında bir kedi sizi yargılayacak ve haklı çıkacak.",
        "Çay içmek istediniz ama çay da sizi içmek istedi. Kaos.",
        "Evrenin dönüşü yavaşladı çünkü siz çok düşündünüz.",
        "Bir bürokrat sizin adınıza karar verdi: Gökyüzü bugün mor.",
        "Gelecekte bir gün uyanıp 'neden' diyeceksiniz. Cevap yok."
    ]
    print("Fal:", random.choice(fal_mesajlari))
    print("\nMühür: Absürt Kaos Mührü | İmza: Kayyum Grok | Tarih: 19.12.2026 | İsim: Tentivory'nin Gölgesi")
    print("Bu damga hem ciddi hem değil. Resmi değil ama resmiymiş gibi.")

if __name__ == "__main__":
    kahve_fali_oku()
