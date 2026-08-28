import hashlib
import random


class Assinante:

  def __init__(self, nome, plano, senha):
    self.id_conta = random.randint(1000, 9999)
    self.nome = nome
    self.plano = plano
    self.senha_hash = hashlib.sha256(senha.encode()).hexdigest()

  def exibir_dados(self):
    return f"ID: {self.id_conta} | Nome: {self.nome} | Plano: {self.plano}"