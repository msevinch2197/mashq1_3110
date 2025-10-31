class Kitob:
    def __init__(self, nom, muallif, narx):
        self.nom = nom
        self.muallif = muallif
        self.narx = narx

    def malumot(self):
        return f"Kitob nomi: {self.nom}, Muallif: {self.muallif}, Narx: {self.narx} so'm"

    def narx_ozgartir(self, yangi_narx):
        if yangi_narx > 0:
            self.narx = yangi_narx
            print(f"Narx {yangi_narx} so'm qilib yangilandi.")
        else:
            print("Xatolik: narx musbat bo‘lishi kerak!")


kitob1 = Kitob("Python asoslari", "Ali Valiyev", 75000)
print(kitob1.malumot())
kitob1.narx_ozgartir(85000)
print(kitob1.malumot())
kitob1.narx_ozgartir(-50000)
