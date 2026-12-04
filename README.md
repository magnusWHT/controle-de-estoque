# Sistema de Controle de Estoque

Projeto desenvolvido em Python para a atividade **“Controle de Estoque de uma Loja”**. O objetivo é praticar o uso de listas, estruturas condicionais, laços de repetição e funções.

## Funcionalidades

- **Adicionar produto:** cadastra nome, preço e quantidade.
- **Consultar produto:** exibe os dados e o valor total daquele produto em estoque.
- **Remover produto:** exclui o produto e suas informações correspondentes.
- **Listar produtos:** mostra todos os produtos em uma tabela.
- **Ordenar listagem:** permite ordenar por nome (A–Z) ou por preço (menor para maior).
- **Atualizar quantidade:** altera a quantidade de um produto cadastrado.
- **Resumo do estoque:** mostra o número de produtos cadastrados, o total de unidades e o valor total do estoque.

## Tecnologias e conceitos

- Python 3
- Listas (`append`, `pop` e acesso por índice)
- Laços `while` e `for`
- Condicionais `if`, `elif` e `else`
- Funções
- `zip()` e `sorted()`
- Tratamento de erros com `try` e `except`

## Como executar

1. Instale o Python 3, caso ainda não tenha instalado.
2. Baixe ou clone este repositório.
3. Abra o terminal na pasta do projeto.
4. Execute:

```bash
python controle_estoque.py
```

Em alguns sistemas, pode ser necessário usar `python3`:

```bash
python3 controle_estoque.py
```

## Como os dados são armazenados

O projeto utiliza três listas paralelas:

```python
estoque = ["engrenagem", "eixo", "mancal"]
precos = [50.00, 120.25, 78.50]
quantidades = [10, 5, 3]
```

Os dados que possuem o mesmo índice pertencem ao mesmo produto. Por exemplo, o produto na posição `0` de `estoque` tem seu preço na posição `0` de `precos` e sua quantidade na posição `0` de `quantidades`.

Ao adicionar ou remover um produto, as três listas são atualizadas na mesma posição para preservar essa relação.

Na ordenação, o programa cria uma lista de tuplas com `zip()` e ordena os registros juntos. Assim, o preço e a quantidade continuam associados ao produto correto, sem alterar a ordem original das três listas.

## Validações

- Não permite cadastrar nome vazio ou produto duplicado.
- Não aceita preço negativo ou entrada que não seja numérica.
- Não aceita quantidade negativa ou entrada que não seja um número inteiro.
- Informa quando um produto não é encontrado.

## Estrutura do repositório

```text
controle-de-estoque/
├── controle_estoque.py
└── README.md
```

## Observação

Os dados ficam armazenados apenas na memória durante a execução. Ao fechar o programa, as alterações feitas são perdidas. O uso de banco de dados ou arquivos para persistência não faz parte desta versão da atividade.

---

Desenvolvido como exercício de lógica de programação e manipulação de listas em Python.
