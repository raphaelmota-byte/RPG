# OBJETIVO: criar um RPG com POO
import random 
class Personagem:
    def __init__(self , nome , forca , poder_mag  ,mana , sorte , vida , resist_fisica , resist_mag) -> None:
        self.nome = nome
        self.forca = forca
        self.poder_mag = poder_mag
        self.mana = mana
        self.sorte = sorte
        self.vida = vida
        self.resist_fisica = resist_fisica
        self.resist_mag = resist_mag
        self.vida_maxima = vida
        
        
    def atacar(self , alvo , dano=None):
        
        if dano is None:
            dano = self.forca
        
        if not self.estar_vivo():
           return f"{self.nome} está morto e não pode realizar essa ação "
            
        if not alvo.estar_vivo():
           return f"{self.nome} já está morto "
       
        if not alvo.esquivar():
            dano_sofrido = alvo.receber_dano_fis(dano)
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
            
    def __str__(self):
        return f" {self.nome} - Força: {self.forca} - Força Mágica: {self.poder_mag} - Mana: {self.mana} - Sorte: {self.sorte} - Vida: {self.vida: .2f}"
        
class Guerreiro(Personagem):
    def classe(self):
        return f"Guerreiro"
    
    def ataque_guerreiro(self , alvo):
        amplificacao = 1.1
        amplificacao_min = max(1 , amplificacao)
        furia = self.forca * amplificacao_min
        return self.atacar(alvo , furia)
        
    def vitalidade_espartana(self):
        vitalidade = 0.1
        valor_sobrevida = round(1.1 * self.vida_maxima , 2)
        saude_inical = self.vida
        self.vida += round(self.vida_maxima*vitalidade , 2)
        saude_restaurada = round(self.vida - saude_inical , 2)
     
    
        if self.vida > self.vida_maxima and  (self.vida > valor_sobrevida) :
            self.vida = valor_sobrevida
            saude_restaurada = round(self.vida - saude_inical , 2)
            return f"O Guerreiro atingiu a saúde completa, logo restaurou apenas  {saude_restaurada}"
        
        return f"{self.nome} usou a vitalidade espartana e recuperou {saude_restaurada:.2f}"
            
        
    def __str__(self):
        return f"{self.classe()} - {super().__str__()} "
      
      
      
    
class Mago(Personagem):
    def classe(self):
        return "Mago"
        
    def ataque_magico(self , alvo):
        amplificacao_mag = 1.1
        amplificacao_min = max(1 , amplificacao_mag)
        ataque_do_sabio = self.poder_mag * amplificacao_min
        return self.atacar(alvo , ataque_do_sabio)
        
        
        
        
    def __str__(self):
        return f"{self.classe()} - {super().__str__()} "
      
      
      
      
      
      
        
personagens = {
    "fael" : Guerreiro(
        nome="LEPRA",
        forca=10,
        poder_mag=5,
        mana=10,
        sorte=00,
        vida=100,
        resist_fisica=0,
        resist_mag=1 ) ,
        

     "gb" : Mago(
        nome="Devorador de cu's",
        forca=10,
        poder_mag=10,
        mana=10,
        sorte=0,
        vida=100,
        resist_fisica=0,
        resist_mag=1 ) ,
        
    
    }



if not personagens :
    print("sem personagem disponível")
    
else:
    fael = personagens.get("fael")
    gb = personagens.get("gb")
    
    if gb is None or fael is None:
        print("Existe jogadores inválidos, verifique o nome da variável")
    else:
        #print(fael.ataque_guerreiro(gb))
        #print(fael.vitalidade_espartana())
        print(fael)
        print(gb)
        print(gb.ataque_magico(fael))
    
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