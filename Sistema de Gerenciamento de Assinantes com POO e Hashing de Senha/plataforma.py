from assinante import Assinante

class Plataforma:

    def __int__(self):
        self.assinantes = []

    def cadastrar_assinantes(self, assinantes):
        self.assinantes.append(assinantes)

    def listar_assinantes(self):
        for a in self.assinantes:
            print(a.exibir_dados())

    def cancelar_assinatura(self, id_conta):
        for a in self.assinantes:
            if a.id_conta == id_conta:
                self.assinantes.remove(a)
                return True
            return False