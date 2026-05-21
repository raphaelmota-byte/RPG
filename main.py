# OBJETIVO: criar um RPG com POO
import random 
class Personagem:
    def __init__(self , nome , forca , mana , sorte , vida , resist_fisica , resist_mag) -> None:
        self.nome = nome
        self.forca = forca
        self.mana = mana
        self.sorte = sorte
        self.vida = vida
        self.resist_fisica = resist_fisica
        self.resist_mag = resist_mag
        
        
    def atacar(self , alvo):
        if not self.estar_vivo():
           return f"{self.nome} está morto e não pode realizar essa ação "
            
        if not alvo.estar_vivo():
           return f"{self.nome} já está morto "
       
        if not alvo.esquivar():
            dano_sofrido = alvo.receber_dano_fis(self.forca)
            return f"{self.nome} retirou {dano_sofrido} de vida do(a) {alvo.nome}"
        else:
            return f"{alvo.nome} desviou do ataque"
       
    def esquivar(self):
        prob_n_esquiva = random.randint(1 , 100)
        if prob_n_esquiva <= self.sorte:
            return True
        return False
        
    def estar_vivo(self):
        if self.vida <= 0:
            self.vida = 0
            return False
        return True
        
    def receber_dano_fis(self , dano):
        dano_final_fis = max(0 , (dano - self.resist_fisica))
        self.vida -= dano_final_fis
        if self.vida < 0:
            self.vida = 0
        return dano_final_fis
            
        
    def receber_dano_mag(self , dano):
        dano_final_mag = max(0 , (dano - self.resist_mag))
        self.vida -= dano_final_mag
        if self.vida < 0:
            self.vida = 0
        return dano_final_mag
    
    # def total_dano(self ):
    #     dano_total = 0
        
    #     danos = {  
    #              "dano_final_mag" : self.receber_dano_mag() ,
    #              "dano_final_fis" : self.receber_dano_fis()
    #             }
        
    #     for i in danos.keys():
    #         dano_total += i
            
    #     self.vida -= dano_total
            
    #     return dano_total
            
        
        
        
            
        
    def __str__(self):
        return f" {self.nome} - Força: {self.forca} - Mana: {self.mana} - Sorte: {self.sorte} - Vida: {self.vida}"
        
        
personagens = {
    "fael" : Personagem("fael" , 10 , 5 , 50 , 100 ,1 , 1  ) ,
    "gb" : Personagem("gb" , 100, 5 , 3 , 100 ,1 , 1)
     }


if not personagens :
    print("sem personagem disponível")
    
else:
    fael = personagens.get("fael")
    gb = personagens.get("gb")
    print(gb.atacar(fael))
    print(fael.atacar(gb))
    print(fael)