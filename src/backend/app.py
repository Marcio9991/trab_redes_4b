# Calculadora de informações de redes IPv4.
class CalculadoraIPv4:
    # Inicializa e prepara o endereço e a máscara.
    def __init__(self, endereco, mascara):
        self.endereco = endereco.strip()
        self.mascara_informada = mascara.strip()
        self.octetos_ip = self._validar_ipv4(self.endereco)
        self.ip_inteiro = self._octetos_para_inteiro(self.octetos_ip)
        self.prefixo = self._obter_prefixo(self.mascara_informada)
        self.mascara_inteiro = self._criar_mascara(self.prefixo)
        self.octetos_mascara = self._inteiro_para_octetos(self.mascara_inteiro)

    # Valida um endereço IPv4 e retorna seus octetos.
    def _validar_ipv4(self, endereco):
        partes = endereco.split(".")
        if len(partes) != 4:
            raise ValueError("O endereço IPv4 deve conter quatro octetos.")

        octetos = []
        for parte in partes:
            if parte == "" or not parte.isdigit():
                raise ValueError("O endereço IPv4 contém um octeto inválido.")
            valor = int(parte)
            if valor < 0 or valor > 255:
                raise ValueError("Cada octeto deve estar entre 0 e 255.")
            octetos.append(valor)
        return octetos

    # Obtém o prefixo a partir da máscara informada.
    def _obter_prefixo(self, mascara):
        if mascara.startswith("/") or mascara.isdigit():
            valor = mascara[1:] if mascara.startswith("/") else mascara
            if valor == "" or not valor.isdigit():
                raise ValueError("O prefixo deve ser um número entre /0 e /32.")
            prefixo = int(valor)
            if prefixo > 32:
                raise ValueError("O prefixo deve estar entre /0 e /32.")
            return prefixo

        octetos = self._validar_ipv4(mascara)
        mascara_inteira = self._octetos_para_inteiro(octetos)
        bits = format(mascara_inteira, "032b")
        if "01" in bits:
            raise ValueError("A máscara possui bits 1 não contíguos.")
        return bits.count("1")

    # Cria a máscara de rede usando o prefixo.
    def _criar_mascara(self, prefixo):
        if prefixo == 0:
            return 0
        return (0xFFFFFFFF << (32 - prefixo)) & 0xFFFFFFFF

    # Converte os octetos em um número inteiro de 32 bits.
    def _octetos_para_inteiro(self, octetos):
        valor = 0
        for octeto in octetos:
            valor = (valor << 8) | octeto
        return valor

    # Converte um inteiro de 32 bits em quatro octetos.
    def _inteiro_para_octetos(self, valor):
        return [
            (valor >> 24) & 255,
            (valor >> 16) & 255,
            (valor >> 8) & 255,
            valor & 255,
        ]

    # Formata um número no padrão decimal de IPv4.
    def _formatar_ip(self, valor):
        return ".".join(str(octeto) for octeto in self._inteiro_para_octetos(valor))

    # Formata um número no padrão binário de IPv4.
    def _formatar_binario(self, valor):
        octetos = self._inteiro_para_octetos(valor)
        return ".".join(format(octeto, "08b") for octeto in octetos)

    # Calcula a rede, o broadcast, os hosts e a faixa de endereços.
    def calcular(self):
        rede = self.ip_inteiro & self.mascara_inteiro
        quantidade_enderecos = 1 << (32 - self.prefixo)

        if self.prefixo <= 30:
            broadcast = rede + quantidade_enderecos - 1
            hosts = quantidade_enderecos - 2
            faixa = f"{self._formatar_ip(rede + 1)} a {self._formatar_ip(broadcast - 1)}"
            rede_texto = self._formatar_ip(rede)
            broadcast_texto = self._formatar_ip(broadcast)
        elif self.prefixo == 31:
            broadcast = None
            hosts = 2
            faixa = f"{self._formatar_ip(rede)} a {self._formatar_ip(rede + 1)}"
            rede_texto = "não há"
            broadcast_texto = "não há"
        else:
            broadcast = None
            hosts = 1
            faixa = self._formatar_ip(self.ip_inteiro)
            rede_texto = "não há"
            broadcast_texto = "não há"

        return {
            "ip_binario": self._formatar_binario(self.ip_inteiro),
            "prefixo": f"/{self.prefixo}",
            "mascara_decimal": self._formatar_ip(self.mascara_inteiro),
            "mascara_binario": self._formatar_binario(self.mascara_inteiro),
            "rede": rede_texto,
            "broadcast": broadcast_texto,
            "hosts": hosts,
            "faixa": faixa,
        }

    # Exibe os resultados calculados no terminal.
    def exibir_resultado(self):
        resultado = self.calcular()
        print(f"\nEndereço IP (binário)      : {resultado['ip_binario']}")
        print(f"Máscara (prefixo)          : {resultado['prefixo']}")
        print(f"Máscara (decimal)          : {resultado['mascara_decimal']}")
        print(f"Máscara (binário)          : {resultado['mascara_binario']}")
        print(f"Endereço da rede           : {resultado['rede']}")
        print(f"Endereço de broadcast      : {resultado['broadcast']}")
        print(f"Quantidade de hosts        : {resultado['hosts']}")
        print(f"Faixa de hosts             : {resultado['faixa']}\n")


# Controla a entrada e a execução da aplicação.
def main():
    print("Calculadora de sub-redes IPv4")
    print("Digite 'sair' no endereço para encerrar.\n")

    while True:
        endereco = input("Endereço IPv4: ").strip()
        if endereco.lower() == "sair":
            print("Programa encerrado.")
            break

        mascara = input("Máscara (/prefixo ou decimal): ").strip()
        try:
            calculadora = CalculadoraIPv4(endereco, mascara)
            calculadora.exibir_resultado()
        except ValueError as erro:
            print(f"Erro: {erro}\n")


# Inicia o programa quando o arquivo é executado diretamente.
if __name__ == "__main__":
    main()
