# Calculadora de IMC 🏥

Aplicação completa para cálculo do Índice de Massa Corporal (IMC) com interface gráfica em Tkinter e validação robusta de inputs do usuário.

## 📋 Sobre o Projeto

Esta calculadora de IMC foi desenvolvida em Python com interface gráfica intuitiva usando Tkinter. A aplicação calcula o IMC do usuário baseado no peso e altura fornecidos, classificando o resultado de acordo com os padrões da Organização Mundial da Saúde (OMS).

## ✨ Funcionalidades

- **Interface Gráfica Intuitiva**: Design limpo e amigável usando Tkinter
- **Validação Completa de Inputs**:
  - Verificação de campos vazios
  - Validação de valores numéricos
  - Conversão automática de vírgula para ponto
  - Conversão automática de centímetros para metros (quando aplicável)
  - Verificação de ranges válidos (peso: 0.5-500kg, altura: 0.5-3m)
  - Tratamento de erros com mensagens claras
- **Cálculo Preciso**: Fórmula padrão do IMC: peso / (altura²)
- **Classificação Automática**: Classifica o IMC em 6 categorias
- **Tabela de Referência**: Exibe os ranges de classificação diretamente na interface
- **Teclas de Atalho**: Pressione Enter para calcular

## 📊 Classificação do IMC

| IMC | Classificação |
|-----|---------------|
| < 18,5 | Abaixo do peso |
| 18,5 - 24,9 | Peso normal |
| 25,0 - 29,9 | Sobrepeso |
| 30,0 - 34,9 | Obesidade Grau I |
| 35,0 - 39,9 | Obesidade Grau II |
| ≥ 40,0 | Obesidade Grau III |

## 🚀 Como Usar

### Pré-requisitos

- Python 3.6 ou superior
- Tkinter (geralmente incluído na instalação padrão do Python)

### Instalação

1. Clone ou baixe este repositório:
```bash
git clone <url-do-repositorio>
cd imc-project
```

2. Verifique se o Tkinter está instalado:
```bash
python -m tkinter
```

Se uma janela aparecer, o Tkinter está instalado corretamente.

### Executando a Aplicação

```bash
python imc_calculator.py
```

Ou no Linux/Mac:
```bash
python3 imc_calculator.py
```

### Uso da Interface

1. **Digite seu peso** no campo "Peso (kg)" (exemplo: 70 ou 70,5)
2. **Digite sua altura** no campo "Altura (m)" (exemplo: 1,75 ou 175)
   - Aceita valores em metros (1.75) ou centímetros (175)
   - A conversão é automática
3. **Clique em "CALCULAR IMC"** ou pressione Enter
4. O resultado será exibido com o valor do IMC e sua classificação
5. Use o botão **"Limpar"** para realizar um novo cálculo

## 🎨 Estrutura do Código

O projeto é organizado em três classes principais:

### `IMCCalculator`
Responsável pelos cálculos e classificações:
- `calcular_imc()`: Calcula o IMC usando a fórmula padrão
- `classificar_imc()`: Classifica o IMC em 6 categorias com cores

### `ValidadorInput`
Gerencia toda a validação de dados do usuário:
- `validar_numero()`: Valida se o input é numérico
- `validar_peso()`: Valida o peso com ranges específicos
- `validar_altura()`: Valida a altura e converte de cm para m quando necessário

### `IMCApp`
Interface gráfica com Tkinter:
- `criar_widgets()`: Cria todos os elementos da interface
- `calcular()`: Processa o cálculo com validação
- `limpar()`: Limpa campos e resultados

## 🛡️ Validações Implementadas

- ✅ Campos não podem estar vazios
- ✅ Apenas números são aceitos (com vírgula ou ponto)
- ✅ Peso deve estar entre 0,5 kg e 500 kg
- ✅ Altura deve estar entre 0,5 m e 3 m
- ✅ Conversão automática de centímetros para metros
- ✅ Mensagens de erro claras e específicas
- ✅ Tratamento de exceções robusto

## 💡 Exemplos de Uso

**Entrada válida:**
- Peso: 70 ou 70,5 ou 70.5
- Altura: 1,75 ou 1.75 ou 175

**Entradas inválidas tratadas:**
- Campos vazios
- Letras ou caracteres especiais
- Valores negativos
- Valores fora dos ranges válidos

## 🎯 Recursos Adicionais

- **Design Responsivo**: Interface com dimensões fixas para melhor experiência
- **Cores Informativas**: Cada classificação tem uma cor específica
- **Tabela de Referência**: Sempre visível para consulta rápida
- **Atalhos de Teclado**: Tecla Enter para calcular rapidamente

## 📝 Notas

- O IMC é uma medida de referência e não substitui avaliação médica profissional
- Os valores de classificação seguem os padrões da OMS
- A aplicação aceita tanto vírgula quanto ponto como separador decimal
- Alturas acima de 3 metros são convertidas automaticamente de centímetros para metros

## 🤝 Contribuições

Sugestões e melhorias são bem-vindas! Sinta-se à vontade para abrir issues ou pull requests.

## 📄 Licença

Este projeto é de código aberto e está disponível para uso educacional e pessoal.

---

Desenvolvido com ❤️ usando Python e Tkinter
