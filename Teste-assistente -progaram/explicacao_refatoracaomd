# Explicação da Refatoração

## Código Original

```python
def c(l):
    t=0
    for i in range(len(l)):
        t=t+l[i]
    m=t/len(l)
    mx=l[0]
    mn=l[0]
    for i in range(len(l)):
        if l[i]>mx:
            mx=l[i]
        if l[i]<mn:
            mn=l[i]
    return t,m,mx,mn

x=[23,7,45,2,67,12,89,34,56,11]
a,b,c2,d=c(x)
print("total:",a)
print("media:",b)
print("maior:",c2)
print("menor:",d)
```

## Código Refatorado

```python
def calculate_statistics(numbers: list[float]) -> tuple[float, float, float, float]:
    """
    Calcula estatísticas básicas de uma lista de números.
    
    Args:
        numbers: Lista de números para análise
        
    Returns:
        Tupla contendo (total, média, máximo, mínimo)
    """
    total = sum(numbers)
    average = total / len(numbers)
    maximum = max(numbers)
    minimum = min(numbers)
    
    return total, average, maximum, minimum


def main() -> None:
    """Função principal para exibir estatísticas."""
    numbers = [23, 7, 45, 2, 67, 12, 89, 34, 56, 11]
    
    total, average, maximum, minimum = calculate_statistics(numbers)
    
    print(f"Total: {total}")
    print(f"Média: {average:.2f}")
    print(f"Maior: {maximum}")
    print(f"Menor: {minimum}")


if __name__ == "__main__":
    main()
```

## Melhorias Implementadas

### 1. **Nomenclatura Clara e Descritiva**
   
| Original | Refatorado | Motivo |
|----------|-----------|--------|
| `c()` | `calculate_statistics()` | Nome descritivo que explica o propósito |
| `l` | `numbers` | Deixa claro que é uma lista de números |
| `t` | `total` | Explícito sobre o que a variável armazena |
| `m` | `average` | Simples e intuitiva (média) |
| `mx` | `maximum` | Claro e sem ambiguidade |
| `mn` | `minimum` | Significado evidente |

### 2. **Type Hints (Anotações de Tipo)**

```python
def calculate_statistics(numbers: list[float]) -> tuple[float, float, float, float]:
```

- Melhora a **legibilidade** do código
- Facilita **detecção de erros** por ferramentas de análise estática
- Fornece **autocompletar** melhor em IDEs
- Documenta as **expectativas de entrada e saída**

### 3. **Docstring Completa**

```python
"""
Calcula estatísticas básicas de uma lista de números.

Args:
    numbers: Lista de números para análise
    
Returns:
    Tupla contendo (total, média, máximo, mínimo)
"""
```

- Explica o propósito da função
- Documenta parâmetros e retorno
- Acessível via `help()` ou pairings de IDE

### 4. **Uso de Funções Built-in (Pythônico)**

| Original | Refatorado | Vantagens |
|----------|-----------|-----------|
| Loop manual para soma | `sum(numbers)` | Mais rápido, mais legível |
| Loop manual para máximo | `max(numbers)` | Código reduzido, intuitivo |
| Loop manual para mínimo | `min(numbers)` | Código reduzido, intuitivo |

### 5. **Eliminação de Loops Desnecessários**

- **Antes**: 2 loops separados (um para soma, outro para min/max)
- **Depois**: Use de funções otimizadas que fazem uma única passagem
- **Benefício**: Melhor performance e menos código

### 6. **Estrutura Modular Melhorada**

- Separação entre **lógica de cálculo** e **execução principal**
- Função `main()` encapsula o fluxo de execução
- Guard `if __name__ == "__main__"` permite **importar o módulo** sem executar

### 7. **Formatação e Espaçamento**

- **F-strings modernas**: `f"Total: {total}"` em vez de concatenação
- **Formatação de números**: `.2f` para exibir média com 2 casas decimais
- **Espaçamento adequado**: Melhor leitura e organização

### 8. **Eliminação de Conflitos de Nomenclatura**

- A variável `c2` conflitava potencialmente com o nome da função `c()`
- Agora usa nomes descritivos que não geram ambiguidade

## Benefícios da Refatoração

✅ **Legibilidade**: Qualquer desenvolvedor entende o código instantaneamente  
✅ **Manutenibilidade**: Fácil de modificar, debugar ou estender  
✅ **Performance**: Menos loops, uso de funções otimizadas  
✅ **Profissionalismo**: Segue convenções PEP 8 do Python  
✅ **Reutilização**: Função pode ser importada e usada em outros módulos  
✅ **Documentação**: Código bem documentado com docstrings e type hints  

## Conclusão

Esta refatoração transforma código sucinto mas **pouco legível** em código **profissional e mantível**, sem alterar a funcionalidade original. É um exemplo prático de como boas práticas melhoram significativamente a qualidade do código.
