# -*- coding: utf-8 -*-
"""
O que é o Fury?
O Fury é a Internal Developer Platform (IDP) proprietária do Mercado Livre.
Ele atua como uma camada entre os desenvolvedores e a infraestrutura multicloud
(Kubernetes), padronizando e automatizando o ciclo de vida do software — da
criação do repositório e controle de acesso até o build, testes e deploy.

Sobre este script:
Como o Fury é uma plataforma interna e fechada, este arquivo é uma simulação
conceitual do Fury CLI criada para a disciplina de Gerência de Configuração (UCS),
ilustrando controle de acesso (InnerSource), Shift Left e entrega padronizada.
"""

import os
import sys
import time

# Forca o terminal do Windows a aceitar acentos corretamente (UTF-8)
if os.name == "nt":
    os.system("chcp 65001 > nul")
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

VERDE = "\033[92m"
AMARELO = "\033[93m"
VERMELHO = "\033[91m"
AZUL = "\033[94m"
CIANO = "\033[96m"
NEGRITO = "\033[1m"
RESET = "\033[0m"

def digitar(texto, delay=0.04):
    for letra in texto:
        sys.stdout.write(letra)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def passo(tag, msg, tempo=0.7):
    print(f"  {AZUL}->{RESET} {CIANO}[{tag}]{RESET} {msg}...", end="", flush=True)
    time.sleep(tempo)
    print(f" {VERDE}[OK]{RESET}")

print(f"\n{NEGRITO}=== SIMULAÇÃO: DIA A DIA DE UM DEV JAVA NO FURY CLI ==={RESET}\n")
input("Pressione ENTER para criar o microsserviço (Fase 1: Na máquina do Dev)...")

# FASE 1: 2.1, 2.2 e 2.3
print(f"\n{NEGRITO}dev-java@meli:~${RESET} ", end="")
digitar("fury create-app pagamentos-ucs --lang java --visibility internal")
time.sleep(0.4)

passo("2.1 Fury CLI", "Padronizando ambiente local e criando repositório Git (Internal)")
passo("2.2 Artifact Repos", "Baixando bibliotecas compartilhadas e dependências oficiais")
passo("2.3 Official SDKs", "Configurando comunicação padrão com serviços da plataforma")
print(f"{VERDE}{NEGRITO}[OK] Ambiente pronto! Dev focado 100% no código de negócio.{RESET}\n")

input("Pressione ENTER para tentar commitar código com senha esquecida (2.9 Shift Left)...")

# FASE 2: 2.9 Shift Left (Pre-commit hook)
print(f"\n{NEGRITO}dev-java@meli:~/pagamentos-ucs${RESET} ", end="")
digitar("git commit -m 'feat: integra pix'")
time.sleep(0.4)

print(f"  {AZUL}->{RESET} {CIANO}[2.9 Shift Left]{RESET} Rodando pre-commit hooks locais...", end="", flush=True)
time.sleep(1.0)
print(f" {VERMELHO}[BLOQUEADO]{RESET}")
print(f"\n{VERMELHO}{NEGRITO}[X] ALERTA DE SEGURANÇA:{RESET} Chave de API detectada em 'PixConfig.java:42'.")
print(f"{AMARELO}Ação:{RESET} Problema barrado ainda na máquina do dev, antes de ir pro repositório!\n")

input("Pressione ENTER após corrigir o código e disparar o deploy (Fase 3: Esteira até Produção)...")

# FASE 3: 2.4, 2.5, 2.6, 2.7 e 2.8
print(f"\n{NEGRITO}dev-java@meli:~/pagamentos-ucs${RESET} ", end="")
digitar("fury deploy --scope prod")
time.sleep(0.4)

passo("2.4 Release Process", "Executando pipeline CI/CD e validações de qualidade")
passo("2.5 Building System", "Compilando Java e empacotando artefato executável")
passo("2.6 Compute Service", "Alocando containers otimizados no Kubernetes (EKS)")
passo("2.7 Deployment Service", "Publicando via Blue-Green Deployment (zero downtime)")
passo("2.8 Logging Service", "Logs centralizados e observabilidade ativa em produção")
print(f"\n{VERDE}{NEGRITO}[OK] Versão v1.0.0 no ar com rastreabilidade total!{RESET}\n")