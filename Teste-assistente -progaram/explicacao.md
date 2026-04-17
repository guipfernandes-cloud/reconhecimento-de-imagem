# Verificador de Números Primos - Explicação do Código

## O que é um Número Primo?

Um **número primo** é um número natural maior que 1 que possui apenas dois divisores: 1 e ele mesmo.

**Exemplos:**
- Primos: 2, 3, 5, 7, 11, 13, 17, 19, 23, 29...
- Não primos: 1, 4, 6, 8, 9, 10, 12, 14, 15...

---

## 📋 O que este programa faz?

O programa:
1. **Solicita um número** ao usuário via terminal
2. **Verifica se o número é primo** usando um algoritmo otimizado
3. **Exibe o resultado** de forma clara e amigável

Exemplo de execução:
```
==================================================
🔢 Verificador de Números Primos
==================================================

Digite um número para verificar se é primo: 17
O número 17 ✓ É primo!
==================================================
```

---

## 🎯 Técnicas de Clean Code Aplicadas

### 1. **Type Hints (Anotações de Tipo)**
```python
def eh_primo(numero: int) -> bool:
```
- Melhor documentação do código
- Facilita detecção de erros com ferramentas de análise estática
- Melhora a experiência do desenvolvedor (IDE autocompletar)

### 2. **Constantes Nomeadas**
```python
MENOR_PRIMO = 2
```
- Evita "números mágicos" no código
- Facilita manutenção e ajustes futuros
- Melhor legibilidade

### 3. **Decomposição em Funções Menores**
- `_eh_primo_base()`: Verifica casos base
- `_tem_divisor()`: Verifica divisores
- `eh_primo()`: Função principal de verificação
- `obter_entrada_usuario()`: Obtém entrada com validação
- `exibir_resultado()`: Formata e exibe resultado
- `testar_entrada_usuario()`: Testa entrada do usuário

**Benefícios:**
- Cada função tem uma responsabilidade única (SRP - Single Responsibility Principle)
- Código mais testável
- Fácil de entender e manter

### 4. **Docstrings Detalhadas**
```python
"""
Verifica se um número é primo.

Implementa um algoritmo otimizado com complexidade O(√n)...

Args:
    numero: Um número inteiro a verificar.

Returns:
    True se o número é primo, False caso contrário.

Raises:
    TypeError: Se o argumento não for um inteiro.

Examples:
    >>> eh_primo(17)
    True
"""
```
- Documenta comportamento esperado
- Inclui exemplos de uso
- Documenta exceções possíveis

### 5. **Tratamento Robusto de Erros**
```python
def obter_entrada_usuario() -> int:
    while True:
        try:
            numero = int(input("Digite um número..."))
            return numero
        except ValueError:
            print("❌ Erro: Digite um número inteiro válido!")
```
- Loop até obter entrada válida
- Mensagens de erro claras
- Melhor experiência do usuário

### 6. **Convenções PEP 8**
- Nomes de funções em lowercase com underscore
- Constantes em UPPERCASE
- Espaçamento e formatação consistente
- Limite de 79 caracteres por linha

### 7. **Funções Auxiliares com `_` Prefixo**
```python
def _eh_primo_base(numero: int) -> bool:
def _tem_divisor(numero: int) -> bool:
```
- Indica que são funções internas (não devem ser usadas diretamente)
- Convenção Python para membros "privados"

---

## A Função `eh_primo(numero: int) -> bool`

### Declaração e Documentação
```python
def eh_primo(numero: int) -> bool:
    """
    Verifica se um número é primo.

    Implementa um algoritmo otimizado com complexidade O(√n),
    usando otimizações para casos triviais e verificação apenas
    de divisores ímpares até a raiz quadrada do número.

    Args:
        numero: Um número inteiro a verificar.

    Returns:
        True se o número é primo, False caso contrário.

    Examples:
        >>> eh_primo(17)
        True
        >>> eh_primo(12)
        False
    """
```

**Melhorias implementadas:**
- ✅ Type hints: `numero: int` e `-> bool`
- ✅ Docstring com exemplos de uso
- ✅ Explicação do algoritmo na docstring

---

## Passo a Passo do Algoritmo (Refatorado)

### Função Auxiliar 1️⃣: `_eh_primo_base(numero: int) -> bool`

```python
def _eh_primo_base(numero: int) -> bool:
    """Verifica os casos base de primalidade."""
    if numero <= 1:
        return False
    if numero == MENOR_PRIMO:  # MENOR_PRIMO = 2
        return True
    if numero % 2 == 0:
        return False
    return None
```

**O que faz:**
- **Linha 1:** Números ≤ 1 não são primos → retorna `False`
- **Linha 2:** Se é 2 (único primo par) → retorna `True`
- **Linha 3:** Se é par e > 2 → retorna `False`
- **Linha 4:** Se passou em todos os testes → retorna `None` (continue verificação)

**Por que separar em função:**
- Responsabilidade única: trata casos triviais
- Melhora legibilidade da função principal
- Facilita testes unitários

### Função Auxiliar 2️⃣: `_tem_divisor(numero: int) -> bool`

```python
def _tem_divisor(numero: int) -> bool:
    """Verifica se o número tem divisor ímpar até sua raiz quadrada."""
    limite_raiz = int(numero ** 0.5) + 1
    for divisor in range(3, limite_raiz, 2):
        if numero % divisor == 0:
            return True
    return False
```

**O que faz:**
- Calcula a raiz quadrada do número
- Verifica apenas números ímpares a partir de 3
- Se encontrar um divisor → retorna `True`
- Se não encontrar → retorna `False`

**Eficiência:**
- Verifica até √n (não todos os números)
- Ignora pares (exceto 2, já tratado)
- Ideal para números grandes

### Função Principal: `eh_primo(numero: int) -> bool`

```python
def eh_primo(numero: int) -> bool:
    resultado_base = _eh_primo_base(numero)
    if resultado_base is not None:
        return resultado_base
    
    return not _tem_divisor(numero)
```

**Fluxo:**
1. Testa casos base com `_eh_primo_base()`
2. Se retornar `True` ou `False` → retorna esse valor
3. Se retornar `None` → verifica divisores com `_tem_divisor()`
4. Se não tem divisor → é primo (retorna `True`)
5. Se tem divisor → não é primo (retorna `False`)

---

## Funções de Obtenção de Entrada e Exibição de Resultado

### `obter_entrada_usuario() -> int`
```python
def obter_entrada_usuario() -> int:
    """Obtém um número inteiro válido do usuário."""
    while True:
        try:
            numero = int(input("Digite um número para verificar se é primo: "))
            return numero
        except ValueError:
            print("❌ Erro: Digite um número inteiro válido!")
```
- Loop infinito até obter entrada válida
- Tratamento de exceção para entrada inválida
- Mensagem clara de erro

### `exibir_resultado(numero: int, eh_primo_resultado: bool) -> None`
```python
def exibir_resultado(numero: int, eh_primo_resultado: bool) -> None:
    """Exibe o resultado da verificação de primalidade."""
    status = "✓ É primo" if eh_primo_resultado else "✗ Não é primo"
    print(f"O número {numero} {status}!")
```
- Função responsável pela formatação de saída
- Separação de lógica e apresentação
- Facilita mudanças futuras na interface

### `testar_entrada_usuario() -> None`
```python
def testar_entrada_usuario() -> None:
    """Solicita um número ao usuário e verifica se é primo."""
    print("\n" + "=" * 50)
    print("🔢 Verificador de Números Primos")
    print("=" * 50 + "\n")
    
    numero = obter_entrada_usuario()
    resultado = eh_primo(numero)
    exibir_resultado(numero, resultado)
    
    print("=" * 50 + "\n")
```
- Orquestra o fluxo principal do programa
- Apresentação clara ao usuário
- Chama as principais funções em sequência

### `main() -> None`
```python
def main() -> None:
    """Função principal que executa o programa."""
    testar_entrada_usuario()
```
- Função principal que inicia o programa
- Simples e clara

---

## Exemplo de Execução

### Verificando se 17 é primo:
```
==================================================
🔢 Verificador de Números Primos
==================================================

Digite um número para verificar se é primo: 17
O número 17 ✓ É primo!
==================================================
```

### Verificando se 12 é primo:
```
==================================================
🔢 Verificador de Números Primos
==================================================

Digite um número para verificar se é primo: 12
O número 12 ✗ Não é primo!
==================================================
```

### Com entrada inválida:
```
==================================================
🔢 Verificador de Números Primos
==================================================

Digite um número para verificar se é primo: abc
❌ Erro: Digite um número inteiro válido!
Digite um número para verificar se é primo: 7
O número 7 ✓ É primo!
==================================================
```

---

## Como Usar o Programa

Execute o programa em seu terminal:

```bash
python num_primo.py
```

Depois:
1. O programa solicitará que você digite um número
2. Insira um número inteiro (positivo ou negativo)
3. Pressione Enter
4. O programa exibirá se o número é primo ou não

Exemplos de entrada:
- `2` → "✓ É primo"
- `17` → "✓ É primo"
- `4` → "✗ Não é primo"
- `1` → "✗ Não é primo"

---

## Eficiência do Algoritmo

**Complexidade de Tempo:** O(√n)
- Não verificamos todos os números, apenas até a raiz quadrada
- Ignoramos números pares (exceto 2)
- Isso torna o algoritmo muito eficiente

**Complexidade de Espaço:** O(1)
- Usamos apenas variáveis simples, sem arrays ou estruturas adicionais

---

## Exemplos de Uso Prático

```python
# Verificar um número específico
from num_primo import eh_primo

if eh_primo(17):
    print("17 é um número primo!")
else:
    print("17 não é um número primo!")

# Encontrar todos os primos até 30
primos = [n for n in range(1, 31) if eh_primo(n)]
print(primos)  # [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
```

---

## Conclusão

### Programa Eficiente ⚡
Este código implementa um **programa otimizado e robusto** para verificar números primos:
- **Complexidade O(√n)** - Muito eficiente para números grandes
- **Fluxo simples** - Solicita número e verifica se é primo
- **Clean code** - Segue as melhores práticas de Python (PEP 8)

### Boas Práticas Aplicadas 🎯
- ✅ **Type hints** - Melhor documentação e detecção de erros
- ✅ **Constantes nomeadas** - Sem "números mágicos"
- ✅ **Funções pequenas** - Single Responsibility Principle
- ✅ **Docstrings detalhadas** - Com exemplos de uso
- ✅ **Tratamento robusto de erros** - Interface amigável
- ✅ **Separação de responsabilidades** - Lógica vs. apresentação
- ✅ **Testabilidade** - Fácil criar testes unitários

### Próximas Melhorias Possíveis 🚀
1. Adicionar testes unitários com `unittest` ou `pytest`
2. Implementar cache para números já verificados
3. Criar opção para verificar múltiplos números em sequência
4. Adicionar logging para debug
5. Criar interface gráfica com `tkinter` ou `Flask`

