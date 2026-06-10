class Municipio:

    def __init__(self, codigo, nome, estado, regiao, populacao,
                 cobertura_4g, cobertura_fibra, velocidade_media, operadoras):
        self.codigo = str(codigo)
        self.nome = str(nome)
        self.estado = str(estado)
        self.regiao = str(regiao)

        try:
            self.populacao = int(populacao)
        except:
            self.populacao = 0

        try:
            self.cobertura_4g = float(cobertura_4g)
        except:
            self.cobertura_4g = 0.0

        try:
            self.cobertura_fibra = float(cobertura_fibra)
        except:
            self.cobertura_fibra = 0.0

        try:
            self.velocidade_media = float(velocidade_media)
        except:
            self.velocidade_media = 0.0

        try:
            self.operadoras = int(operadoras)
        except:
            self.operadoras = 0

    def indice_conectividade(self):
        velocidade_norm = min(self.velocidade_media / 100.0 * 100, 100)
        indice = (self.cobertura_4g * 0.35 +
                  self.cobertura_fibra * 0.35 +
                  velocidade_norm * 0.30)
        return round(indice, 2)

    def __str__(self):
        return (f"[{self.codigo}] {self.nome}/{self.estado} ({self.regiao}) | "
                f"Pop: {self.populacao:,} | "
                f"4G: {self.cobertura_4g:.1f}% | "
                f"Fibra: {self.cobertura_fibra:.1f}% | "
                f"Vel: {self.velocidade_media:.1f} Mbps | "
                f"Operadoras: {self.operadoras} | "
                f"Indice: {self.indice_conectividade():.1f}")
