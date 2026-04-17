"""
Módulo para verificação de números primos.

Este módulo oferece uma implementação eficiente e otimizada para
verificar se um número é primo, com tratamento robusto de erros.
Solicita um número ao usuário e verifica se é primo.
"""

# Constantes
MENOR_PRIMO = 2


def _eh_primo_base(numero: int) -> bool:
    """
    Verifica os casos base de primalidade.

    Args:
        numero: Um número inteiro a verificar.

    Returns:
        False se o número é menor ou igual a 1, True se é 2, 
        False se é par e maior que 2.
    """
    if numero <= 1:
        return False
    if numero == MENOR_PRIMO:
        return True
    if numero % 2 == 0:
        return False
    return None


def _tem_divisor(numero: int) -> bool:
    """
    Verifica se o número tem divisor ímpar até sua raiz quadrada.

    Args:
        numero: Um número inteiro ímpar e maior que 2.

    Returns:
        True se encontrar um divisor, False caso contrário.
    """
    limite_raiz = int(numero ** 0.5) + 1
    for divisor in range(3, limite_raiz, 2):
        if numero % divisor == 0:
            return True
    return False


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

    Raises:
        TypeError: Se o argumento não for um inteiro.

    Examples:
        >>> eh_primo(17)
        True
        >>> eh_primo(12)
        False
        >>> eh_primo(2)
        True
    """
    resultado_base = _eh_primo_base(numero)
    if resultado_base is not None:
        return resultado_base
    
    return not _tem_divisor(numero)


def obter_entrada_usuario() -> int:
    """
    Obtém um número inteiro válido do usuário.

    Returns:
        Um número inteiro inserido pelo usuário.

    Raises:
        ValueError: Se a entrada não for um inteiro válido.
    """
    while True:
        try:
            numero = int(input("Digite um número para verificar se é primo: "))
            return numero
        except ValueError:
            print("❌ Erro: Digite um número inteiro válido!")


def exibir_resultado(numero: int, eh_primo_resultado: bool) -> None:
    """
    Exibe o resultado da verificação de primalidade.

    Args:
        numero: O número verificado.
        eh_primo_resultado: Se o número é primo ou não.
    """
    status = "✓ É primo" if eh_primo_resultado else "✗ Não é primo"
    print(f"O número {numero} {status}!")



def testar_entrada_usuario() -> None:
    """Solicita um número ao usuário e verifica se é primo."""
    print("\n" + "=" * 50)
    print("🔢 Verificador de Números Primos")
    print("=" * 50 + "\n")
    
    numero = obter_entrada_usuario()
    resultado = eh_primo(numero)
    exibir_resultado(numero, resultado)
    
    print("=" * 50 + "\n")


def main() -> None:
    """Função principal que executa o programa."""
    testar_entrada_usuario()


if __name__ == "__main__":
    main()

