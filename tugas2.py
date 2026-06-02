class petarung:
    def init(self, name, job, skills, hp,max_hp, hero_type="hero"):
        self.name = name
        self.job = job
        self.skills = skills
        self.hp = hp
        self.max_hp = max_hp
        self.type = hero_type
        self.rage_mode = False   # mode rage

        if self.name == "Raib":
            print(f"\n{self.name} mengaktifkan sarung tangan bulannya 🌙")
        elif self.name == "Seli":
            print(f"\n{self.name} mengaktifkan sarung tangan Mataharinya ☀️")
        elif self.name == "Ali":
            print(f"\n{self.name} mengaktif kan sarung tangan buminya 🌏")
        else:
            print(f"\n{self.name} telah siap bertarung 🔥")
        

    def is_alive(self):
        if self.hp > 0:
            print(f"\n🟢 {self.name} Masih hidup, hp tersisa {self.hp}")
        else:
            print(f"\n☠️HP TERSISA: {self.hp} HP! {self.name} telah K.O")
            
    
    def power(self, power):
        if self.hp <= 0:
            print(f"☠️ {self.name} sudah mati, tidak bisa terkena damage lagi!")
            return

        # rage mode
        if self.type == "boss" and self.hp < self.max_hp / 2 and not self.rage_mode:
            print("🌑 SI TANPA MAHKOTA MENGAKTIFKAN TEKNIK KEGELAPAN MALAM 👿 !!")
            self.rage_mode = True

        self.hp -= power

        if self.hp < 0:
            self.hp = 0

        print(f" 💥 {self.name} terkena damage ({power})")

        if self.hp == 0:
            print(f"🚫 {self.name} Telah kalah!")

       

    def serangan(self, musuh, power ):
        if self.hp <= 0:
            print(f"\n{self.name} telah mati, tidak bisa menyerang 🚫")
            return
        

        if self.type == "boss" and self.rage_mode:
            power *= 2
            print(f"{self.name} menyerang {musuh.name} dalam RAGE MODE dengan {self.skills}!")
            print(f"{musuh.name} terkena {power} damage!")
        else:
            print(f"\n{self.name} menyerang {musuh.name} dengan {self.skills} !")
        musuh.power(power)

    
    def teknik_pemulihan(self, teman):
        if teman.hp <= 0:
            print(f"\n{teman.name} sudah mati, tidak bisa disembuhkan")
        else:
            heal = 40
            teman.hp += heal
            print(f"\n🧪 {self.name} memulihkan {teman.name}, HP:{teman.hp}")



Raib = petarung("Raib", "Healer","pemulihan 🧪", 100,100)
Seli = petarung("Seli", "Mage","sambaran petir ⚡️", 100,100)
Ali = petarung("Ali","Fighter", "pukulan berdentum 🤜🏻 💥", 100,100)
si_tanpa_mahkota = petarung("SI tanpa mahkota", "Tank & Fighter", "pukulan berdentum 🤜🏻 💥", 500 ,500, "boss")
fala_tara_tana = petarung("Fala Tara Tana II","Mage", "Sambaran petir ⚡️", 100,100, "normal")
tamus = petarung("Tamus", "Fighter","pukulan berdentum 🤜🏻 💥",100,100, "normal")

Ali.serangan(fala_tara_tana,40)
Seli.serangan(tamus,40)
fala_tara_tana.serangan(Seli,30)
Ali.serangan(tamus,40)
tamus.serangan(Ali,30)
Seli.serangan(fala_tara_tana,40)
fala_tara_tana.serangan(Raib,30)
Ali.serangan(tamus,40)
Ali.is_alive()
Raib.is_alive()
Seli.is_alive()
tamus.is_alive()
fala_tara_tana.is_alive()
Ali.serangan(fala_tara_tana,40)
Raib.teknik_pemulihan(Ali)
Raib.teknik_pemulihan(Ali)
Raib.teknik_pemulihan(Seli)
Raib.teknik_pemulihan(Seli)
si_tanpa_mahkota.serangan(Ali,40)
si_tanpa_mahkota.serangan(Raib,40)
Raib.teknik_pemulihan(Seli)
Raib.teknik_pemulihan(Ali)
si_tanpa_mahkota.serangan(Seli,40)
Ali.serangan(si_tanpa_mahkota,40)
Raib.teknik_pemulihan(Seli)
si_tanpa_mahkota.serangan(Ali,40)
Raib.teknik_pemulihan(Ali)
Raib.teknik_pemulihan(Ali)
Seli.serangan(si_tanpa_mahkota,40)
si_tanpa_mahkota.serangan(Seli,40)
Raib.teknik_pemulihan(Raib)
Raib.teknik_pemulihan(Raib)
Ali.serangan(si_tanpa_mahkota,40)
Seli.serangan(si_tanpa_mahkota,40)
Ali.serangan(si_tanpa_mahkota,40)
si_tanpa_mahkota.serangan(Ali,40)
Seli.serangan(si_tanpa_mahkota,40)
Ali.serangan(si_tanpa_mahkota,40)
Seli.serangan(si_tanpa_mahkota,40)
Ali.is_alive()
Seli.is_alive()
si_tanpa_mahkota.is_alive()
si_tanpa_mahkota.serangan(Ali,40)
si_tanpa_mahkota.serangan(Seli,40)
Ali.serangan(si_tanpa_mahkota,40)
Ali.serangan(si_tanpa_mahkota,40)
Seli.serangan(si_tanpa_mahkota,40)
Seli.serangan(si_tanpa_mahkota,40)
Ali.serangan(si_tanpa_mahkota,40)
Ali.serangan(si_tanpa_mahkota,40)