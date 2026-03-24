import random
import os
import time
from typing import List, Set, Tuple

class OyunMotoru:
    def __init__(self, kelime: str, zorluk_carpani: int):
        self.secilen_kelime: str = kelime.upper()
        self.kalan_hak: int = 7
        self.zorluk_carpani: int = zorluk_carpani
        self.girilen_harfler: Set[str] = set()
        self.tahmin_edilen_kelime: List[str] = ["_"] * len(self.secilen_kelime)
        self.baslangic_zamani: float = 0.0
        self.mesaj: str = ""

    def ekrani_temizle(self) -> None:
        os.system('cls' if os.name == 'nt' else 'clear')

    def durumu_yazdir(self) -> None:
        self.ekrani_temizle()
        print("=" * 40)
        print("       GELİŞMİŞ KELİME OYUNU")
        print("=" * 40)
        print(f"İpucu: Kelime {len(self.secilen_kelime)} harfli.\n")
        
        if self.mesaj:
            print(f">>> {self.mesaj}\n")
            
        print(f"Kelime: {' '.join(self.tahmin_edilen_kelime)}")
        print(f"Denenen Harfler: {', '.join(sorted(self.girilen_harfler)) if self.girilen_harfler else 'Yok'}")
        print(f"Kalan Hak: {self.kalan_hak}")
        print("-" * 40)

    def puan_hesapla(self, gecen_sure: float) -> int:
        taban_puan = len(self.secilen_kelime) * 10
        hak_bonusu = self.kalan_hak * 15
        zaman_cezasi = int(gecen_sure * 2)
        toplam_puan = ((taban_puan + hak_bonusu) * self.zorluk_carpani) - zaman_cezasi
        return max(0, toplam_puan)

    def baslat(self) -> None:
        self.baslangic_zamani = time.time()

        while self.kalan_hak > 0 and "".join(self.tahmin_edilen_kelime) != self.secilen_kelime:
            self.durumu_yazdir()
            girdi = input("Bir harf girin (veya tam kelime tahmini yapın): ").strip().upper()

            if not girdi:
                self.mesaj = "Geçersiz giriş yaptınız!"
                continue

            if len(girdi) > 1:
                self._tam_kelime_kontrol(girdi)
            else:
                self._harf_kontrol(girdi)

        self.bitir()

    def _tam_kelime_kontrol(self, tahmin: str) -> None:
        if tahmin == self.secilen_kelime:
            self.tahmin_edilen_kelime = list(self.secilen_kelime)
            self.mesaj = "Harika! Tek seferde bildiniz."
        else:
            self.kalan_hak -= 2
            self.mesaj = "Hatalı kelime tahmini! 2 Hakkınız gitti."

    def _harf_kontrol(self, harf: str) -> None:
        if harf in self.girilen_harfler:
            self.mesaj = "Bu harfi zaten denediniz!"
            return

        self.girilen_harfler.add(harf)

        if harf in self.secilen_kelime:
            self.mesaj = "Doğru harf!"
            for i, h in enumerate(self.secilen_kelime):
                if h == harf:
                    self.tahmin_edilen_kelime[i] = harf
        else:
            self.kalan_hak -= 1
            self.mesaj = "Yanlış harf!"

    def bitir(self) -> None:
        self.ekrani_temizle()
        gecen_sure = time.time() - self.baslangic_zamani
        
        print("=" * 40)
        if "".join(self.tahmin_edilen_kelime) == self.secilen_kelime:
            kazanilan_puan = self.puan_hesapla(gecen_sure)
            print("🏆 TEBRİKLER, KAZANDINIZ! 🏆")
            print(f"Doğru Kelime: {self.secilen_kelime}")
            print(f"Çözüm Süresi: {gecen_sure:.1f} saniye")
            print(f"Toplam Skor: {kazanilan_puan} Puan")
        else:
            print("💀 MAALESEF KAYBETTİNİZ 💀")
            print(f"Doğru Kelime: {self.secilen_kelime}")
            print("Skor: 0 Puan")
        print("=" * 40)

class VeriYoneticisi:
    @staticmethod
    def kelimeleri_yukle(dosya_adi: str = "kelimeler.txt") -> List[str]:
        try:
            with open(dosya_adi, "r", encoding="utf-8") as dosya:
                return [satir.strip().upper() for satir in dosya.readlines() if satir.strip()]
        except FileNotFoundError:
            print(f"Hata: '{dosya_adi}' bulunamadı!")
            return []

    @staticmethod
    def kelime_sec(havuz: List[str]) -> Tuple[str, int]:
        kisa_kelimeler = [k for k in havuz if len(k) <= 6]
        orta_kelimeler = [k for k in havuz if 7 <= len(k) <= 9]
        uzun_kelimeler = [k for k in havuz if len(k) >= 10]

        print("1 - Kolay (Kısa kelimeler, Çarpan: x1)")
        print("2 - Orta (Orta uzunlukta kelimeler, Çarpan: x2)")
        print("3 - Zor (Uzun ve karmaşık kelimeler, Çarpan: x3)")
        
        while True:
            secim = input("Lütfen bir zorluk seviyesi seçin (1/2/3): ").strip()
            
            if secim == '1' and kisa_kelimeler:
                return random.choice(kisa_kelimeler), 1
            elif secim == '2' and orta_kelimeler:
                return random.choice(orta_kelimeler), 2
            elif secim == '3' and uzun_kelimeler:
                return random.choice(uzun_kelimeler), 3
            else:
                print("Hatalı seçim veya bu zorlukta kelime yok. Lütfen tekrar deneyin.")

if __name__ == "__main__":
    havuz = VeriYoneticisi.kelimeleri_yukle()
    
    if havuz:
        os.system('cls' if os.name == 'nt' else 'clear')
        print("Kelime Havuzu Yüklendi! Toplam Kelime:", len(havuz), "\n")
        
        secilen_kelime, zorluk_carpani = VeriYoneticisi.kelime_sec(havuz)
        
        oyun = OyunMotoru(secilen_kelime, zorluk_carpani)
        oyun.baslat()
    else:
        print("Oyun başlatılamıyor. Lütfen kelimeler.txt dosyasını kontrol edin.")