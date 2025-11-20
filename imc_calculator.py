"""
Calculadora de IMC (Índice de Massa Corporal)
Aplicação com interface gráfica Tkinter e validação completa de inputs
"""

import re
import tkinter as tk
from tkinter import messagebox


class IMCCalculator:
    """Classe para calcular e classificar o IMC"""
    
    @staticmethod
    def calcular_imc(peso, altura):
        """
        Calcula o IMC
        
        Args:
            peso (float): Peso em kg
            altura (float): Altura em metros
            
        Returns:
            float: Valor do IMC
        """
        return peso / (altura ** 2)
    
    @staticmethod
    def classificar_imc(imc):
        """
        Classifica o IMC de acordo com os padrões da OMS
        
        Args:
            imc (float): Valor do IMC
            
        Returns:
            tuple: (classificação, cor)
        """
        if imc < 18.5:
            return ("Abaixo do peso", "#3498db")
        elif 18.5 <= imc < 25:
            return ("Peso normal", "#1ae924")
        elif 25 <= imc < 30:
            return ("Sobrepeso", "#f39c12")
        elif 30 <= imc < 35:
            return ("Obesidade Grau I", "#e67e22")
        elif 35 <= imc < 40:
            return ("Obesidade Grau II", "#d35400")
        else:
            return ("Obesidade Grau III", "#c0392b")


class ValidadorInput:
    """Classe para validar inputs do usuário"""
    
    @staticmethod
    def validar_numero(valor_str, nome_campo):
        """
        Valida se o input é um número válido
        
        Args:
            valor_str (str): String a ser validada
            nome_campo (str): Nome do campo para mensagens de erro
            
        Returns:
            float: Valor convertido para float
            
        Raises:
            ValueError: Se o valor não for válido
        """
        if not valor_str or valor_str.strip() == "":
            raise ValueError(f"{nome_campo} não pode estar vazio")
        
        # Remove espaços em branco
        valor_str = valor_str.strip()
        
        # Substitui vírgula por ponto para aceitar formato brasileiro
        valor_str = valor_str.replace(',', '.')
        
        # Verifica se contém apenas números, ponto e opcionalmente sinal negativo
        if not re.match(r'^-?\d+\.?\d*$', valor_str):
            raise ValueError(f"{nome_campo} deve conter apenas números")
        
        try:
            valor = float(valor_str)
        except ValueError:
            raise ValueError(f"{nome_campo} inválido")
        
        return valor
    
    @staticmethod
    def validar_peso(peso_str):
        """
        Valida o peso do usuário
        
        Args:
            peso_str (str): String contendo o peso
            
        Returns:
            float: Peso validado
            
        Raises:
            ValueError: Se o peso não for válido
        """
        peso = ValidadorInput.validar_numero(peso_str, "Peso")
        
        if peso <= 0:
            raise ValueError("Peso deve ser maior que zero")
        
        if peso > 500:
            raise ValueError("Peso inválido (máximo: 500 kg)")
        
        if peso < 0.5:
            raise ValueError("Peso inválido (mínimo: 0.5 kg)")
        
        return peso
    
    @staticmethod
    def validar_altura(altura_str):
        """
        Valida a altura do usuário
        
        Args:
            altura_str (str): String contendo a altura
            
        Returns:
            float: Altura validada em metros
            
        Raises:
            ValueError: Se a altura não for válida
        """
        altura = ValidadorInput.validar_numero(altura_str, "Altura")
        
        if altura <= 0:
            raise ValueError("Altura deve ser maior que zero")
        
        # Se o usuário digitou em centímetros (> 3), converte para metros
        if altura > 3:
            altura = altura / 100
        
        if altura > 3:
            raise ValueError("Altura inválida (máximo: 3 metros)")
        
        if altura < 0.5:
            raise ValueError("Altura inválida (mínimo: 0.5 metros)")
        
        return altura


class IMCApp:
    """Aplicação principal com interface Tkinter"""
    
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora de IMC")
        self.root.geometry("500x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#ecf0f1")
        
        self.criar_widgets()
    
    def criar_widgets(self):
        """Cria todos os widgets da interface"""
        
        # Título
        titulo = tk.Label(
            self.root,
            text="Calculadora de IMC",
            font=("Arial", 24, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        titulo.pack(pady=20)
        
        # Subtítulo
        subtitulo = tk.Label(
            self.root,
            text="Índice de Massa Corporal",
            font=("Arial", 12),
            bg="#ecf0f1",
            fg="#7f8c8d"
        )
        subtitulo.pack(pady=(0, 30))
        
        # Frame principal
        frame_principal = tk.Frame(self.root, bg="#ecf0f1")
        frame_principal.pack(pady=10)
        
        # Campo Peso
        frame_peso = tk.Frame(frame_principal, bg="#ecf0f1")
        frame_peso.pack(pady=15)
        
        label_peso = tk.Label(
            frame_peso,
            text="Peso (kg):",
            font=("Arial", 14),
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        label_peso.pack(side=tk.LEFT, padx=10)
        
        self.entry_peso = tk.Entry(
            frame_peso,
            font=("Arial", 14),
            width=20,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.entry_peso.pack(side=tk.LEFT, padx=10)
        self.entry_peso.bind('<Return>', lambda e: self.calcular())
        
        # Campo Altura
        frame_altura = tk.Frame(frame_principal, bg="#ecf0f1")
        frame_altura.pack(pady=15)
        
        label_altura = tk.Label(
            frame_altura,
            text="Altura (m):",
            font=("Arial", 14),
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        label_altura.pack(side=tk.LEFT, padx=10)
        
        self.entry_altura = tk.Entry(
            frame_altura,
            font=("Arial", 14),
            width=20,
            relief=tk.SOLID,
            borderwidth=1
        )
        self.entry_altura.pack(side=tk.LEFT, padx=10)
        self.entry_altura.bind('<Return>', lambda e: self.calcular())
        
        # Dica
        dica = tk.Label(
            self.root,
            text="Dica: Use vírgula ou ponto para decimais (ex: 1,75 ou 1.75)",
            font=("Arial", 9),
            bg="#ecf0f1",
            fg="#95a5a6"
        )
        dica.pack(pady=10)
        
        # Botão Calcular
        btn_calcular = tk.Button(
            self.root,
            text="CALCULAR IMC",
            font=("Arial", 14, "bold"),
            bg="#3498db",
            fg="white",
            activebackground="#2980b9",
            activeforeground="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=20,
            pady=10,
            command=self.calcular
        )
        btn_calcular.pack(pady=20)
        
        # Frame de Resultados
        self.frame_resultado = tk.Frame(self.root, bg="#ecf0f1")
        self.frame_resultado.pack(pady=20)
        
        self.label_resultado = tk.Label(
            self.frame_resultado,
            text="",
            font=("Arial", 16, "bold"),
            bg="#ecf0f1",
            fg="#2c3e50"
        )
        self.label_resultado.pack()
        
        self.label_classificacao = tk.Label(
            self.frame_resultado,
            text="",
            font=("Arial", 14),
            bg="#ecf0f1"
        )
        self.label_classificacao.pack(pady=10)
        
        # Botão Limpar
        btn_limpar = tk.Button(
            self.root,
            text="Limpar",
            font=("Arial", 11),
            bg="#95a5a6",
            fg="white",
            activebackground="#7f8c8d",
            activeforeground="white",
            cursor="hand2",
            relief=tk.FLAT,
            padx=15,
            pady=5,
            command=self.limpar
        )
        btn_limpar.pack(pady=10)
        
        # Tabela de Referência
        frame_tabela = tk.Frame(self.root, bg="#ffffff", relief=tk.SOLID, borderwidth=1)
        frame_tabela.pack(pady=20, padx=20, fill=tk.X)
        
        titulo_tabela = tk.Label(
            frame_tabela,
            text="Tabela de Classificação",
            font=("Arial", 11, "bold"),
            bg="#ffffff",
            fg="#2c3e50"
        )
        titulo_tabela.pack(pady=5)
        
        referencias = [
            "< 18,5: Abaixo do peso",
            "18,5 - 24,9: Peso normal",
            "25,0 - 29,9: Sobrepeso",
            "30,0 - 34,9: Obesidade Grau I",
            "35,0 - 39,9: Obesidade Grau II",
            "≥ 40,0: Obesidade Grau III"
        ]
        
        for ref in referencias:
            label_ref = tk.Label(
                frame_tabela,
                text=ref,
                font=("Arial", 9),
                bg="#ffffff",
                fg="#555555"
            )
            label_ref.pack()
    
    def calcular(self):
        """Calcula o IMC e exibe o resultado"""
        try:
            # Validar inputs
            peso = ValidadorInput.validar_peso(self.entry_peso.get())
            altura = ValidadorInput.validar_altura(self.entry_altura.get())
            
            # Calcular IMC
            imc = IMCCalculator.calcular_imc(peso, altura)
            
            # Classificar IMC
            classificacao, cor = IMCCalculator.classificar_imc(imc)
            
            # Exibir resultado
            self.label_resultado.config(
                text=f"Seu IMC: {imc:.2f}",
                fg="#2c3e50"
            )
            
            self.label_classificacao.config(
                text=f"Classificação: {classificacao}",
                fg=cor
            )
            
        except ValueError as e:
            messagebox.showerror("Erro de Validação", str(e))
            self.limpar_resultado()
        except Exception as e:
            messagebox.showerror("Erro", f"Ocorreu um erro: {str(e)}")
            self.limpar_resultado()
    
    def limpar(self):
        """Limpa todos os campos e resultados"""
        self.entry_peso.delete(0, tk.END)
        self.entry_altura.delete(0, tk.END)
        self.limpar_resultado()
        self.entry_peso.focus()
    
    def limpar_resultado(self):
        """Limpa apenas os resultados"""
        self.label_resultado.config(text="")
        self.label_classificacao.config(text="")


def main():
    """Função principal para iniciar a aplicação"""
    root = tk.Tk()
    app = IMCApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
