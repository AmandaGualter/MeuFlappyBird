# Meu Flappy Bird - Trabalho ADS Uninter

## 📝 Descrição
Um jogo estilo Flappy Bird desenvolvido em Python utilizando a biblioteca Pygame. 
O projeto foca na aplicação de conceitos de Programação Orientada a Objetos (POO).

## 🚀 Como Rodar
1. Instale as dependências: `pip install -r requirements.txt`
2. Execute o jogo: `python main.py`

## 🛠️ Arquitetura e Conceitos de OO
O projeto foi desenvolvido utilizando os pilares da **Orientação a Objetos**:
- **Herança:** A classe abstrata `Entity` serve de base para `Player` e `Enemy`.
- **Polimorfismo:** O método `move()` é sobrescrito para ditar comportamentos diferentes (gravidade para o player e movimento horizontal para os obstáculos).
- **Encapsulamento:** Uso de constantes e organização em módulos (pastas).
- **Máquina de Estados:** Controle de fluxo entre Menu, Jogo e Game Over.

## 🕹️ Comandos
- **S**: Iniciar jogo (no Menu)
- **Espaço**: Pular
- **R**: Reiniciar (no Game Over)
- **M**: Voltar ao Menu