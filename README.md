# Calculadora de sub-redes IPv4

Aplicação simples de terminal para calcular informações de uma rede IPv4. O projeto foi feito em Python, sem bibliotecas externas e sem o módulo `ipaddress`. Os cálculos são realizados manualmente por operações sobre os bits do endereço e da máscara.

## Execução local

É necessário ter Python 3 instalado.

```bash
python3 src/backend/app.py
```

Informe um endereço IPv4, como `172.16.45.200`, e uma máscara em um dos formatos aceitos:

- Prefixo: `/20`
- Decimal pontuada: `255.255.240.0`

Digite `sair` no campo do endereço para encerrar. Entradas inválidas exibem uma mensagem de erro e permitem uma nova tentativa.

## Execução com Docker

```bash
docker compose run --rm calculadora-ipv4
```

## Informações exibidas

A aplicação apresenta o IP em binário, o prefixo, a máscara decimal e binária, o endereço da rede, o broadcast, a quantidade de hosts e a faixa de endereços utilizáveis.

Prefixos `/31` e `/32` seguem o tratamento solicitado no enunciado: respectivamente, dois hosts e um host, sem endereço de rede ou broadcast.

## Exemplo

Para `172.16.45.200` e `/20`, a rede é `172.16.32.0`, o broadcast é `172.16.47.255` e a faixa de hosts é `172.16.32.1 a 172.16.47.254`.
