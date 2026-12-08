# Explicação objetiva do código

## Inicialização

O programa começa neste trecho:

```python
if __name__ == "__main__":
    main()
```

Quando `app.py` é executado diretamente, a função `main()` é chamada.

A função `main()` solicita os dados e mantém o programa funcionando:

```python
while True:
    endereco = input("Endereço IPv4: ").strip()
```

O comando `input()` recebe o texto do terminal. O `strip()` remove espaços extras. Para encerrar, o usuário digita `sair`:

```python
if endereco.lower() == "sair":
    break
```

## Criação da classe

Os dados são enviados para a classe principal:

```python
calculadora = CalculadoraIPv4(endereco, mascara)
```

O construtor prepara os valores:

```python
def __init__(self, endereco, mascara):
    self.octetos_ip = self._validar_ipv4(self.endereco)
    self.ip_inteiro = self._octetos_para_inteiro(self.octetos_ip)
    self.prefixo = self._obter_prefixo(self.mascara_informada)
    self.mascara_inteiro = self._criar_mascara(self.prefixo)
```

Primeiro, o IP é validado. Depois, o endereço e a máscara são convertidos para valores de 32 bits.

## Validação do IPv4

O método `_validar_ipv4()` separa o endereço pelos pontos:

```python
partes = endereco.split(".")
if len(partes) != 4:
    raise ValueError("O endereço IPv4 deve conter quatro octetos.")
```

Depois, verifica cada octeto:

```python
if parte == "" or not parte.isdigit():
    raise ValueError("O endereço IPv4 contém um octeto inválido.")

valor = int(parte)
if valor < 0 or valor > 255:
    raise ValueError("Cada octeto deve estar entre 0 e 255.")
```

Assim, o programa recusa endereços incompletos, textos e valores acima de `255`.

## Validação da máscara

O método `_obter_prefixo()` aceita `/24` e também `24`:

```python
if mascara.startswith("/") or mascara.isdigit():
    valor = mascara[1:] if mascara.startswith("/") else mascara
    prefixo = int(valor)
    if prefixo > 32:
        raise ValueError("O prefixo deve estar entre /0 e /32.")
    return prefixo
```

Se a máscara for decimal, ela é convertida para binário:

```python
bits = format(mascara_inteira, "032b")
if "01" in bits:
    raise ValueError("A máscara possui bits 1 não contíguos.")
return bits.count("1")
```

O trecho procura `01`. Essa sequência indica que apareceu um bit `1` depois de um bit `0`, o que não é permitido em uma máscara válida.

## Conversão para número

O método `_octetos_para_inteiro()` junta os quatro octetos em um número de 32 bits:

```python
valor = 0
for octeto in octetos:
    valor = (valor << 8) | octeto
return valor
```

O deslocamento `<< 8` abre espaço para o próximo octeto. O operador `|` adiciona esse octeto ao valor.

O método `_inteiro_para_octetos()` faz o caminho inverso e separa o número em quatro partes.

## Cálculo da rede

O endereço da rede é calculado com `AND` bit a bit:

```python
rede = self.ip_inteiro & self.mascara_inteiro
```

Os bits da rede são mantidos e os bits dos hosts são zerados.

A quantidade total de endereços é calculada assim:

```python
quantidade_enderecos = 1 << (32 - self.prefixo)
```

Isso representa `2` elevado à quantidade de bits disponíveis para hosts.

## Broadcast e hosts

Para prefixos de `/0` até `/30`, o código calcula:

```python
broadcast = rede + quantidade_enderecos - 1
hosts = quantidade_enderecos - 2
```

O primeiro endereço é a rede e o último é o broadcast. Por isso, os dois são retirados da quantidade de hosts.

A faixa utilizável é calculada assim:

```python
faixa = f"{self._formatar_ip(rede + 1)} a {self._formatar_ip(broadcast - 1)}"
```

## Prefixos `/31` e `/32`

O código trata esses prefixos separadamente:

```python
elif self.prefixo == 31:
    hosts = 2
    rede_texto = "não há"
    broadcast_texto = "não há"
else:
    hosts = 1
    rede_texto = "não há"
    broadcast_texto = "não há"
```

Uma rede `/31` possui dois hosts. Uma rede `/32` possui um host. Nos dois casos, o programa não apresenta endereço de rede nem broadcast.

## Exibição dos resultados

O método `calcular()` organiza os valores em um dicionário. Depois, `exibir_resultado()` imprime cada informação:

```python
resultado = self.calcular()
print(f"Endereço da rede           : {resultado['rede']}")
print(f"Endereço de broadcast      : {resultado['broadcast']}")
print(f"Quantidade de hosts        : {resultado['hosts']}")
```

## Tratamento de erros

As validações usam `ValueError`. A função `main()` captura esse erro:

```python
try:
    calculadora = CalculadoraIPv4(endereco, mascara)
    calculadora.exibir_resultado()
except ValueError as erro:
    print(f"Erro: {erro}\n")
```

Assim, uma entrada inválida mostra a mensagem e permite que o usuário tente novamente.

## Docker

O `Dockerfile` copia e executa o programa:

```dockerfile
FROM python:3.12-slim
WORKDIR /app
COPY app.py .
CMD ["python", "app.py"]
```

O `docker-compose.yml` mantém o terminal interativo:

```yaml
services:
  calculadora:
    build: ./src/backend
    stdin_open: true
    tty: true
```

As opções `stdin_open` e `tty` permitem digitar o IP e a máscara dentro do contêiner.
