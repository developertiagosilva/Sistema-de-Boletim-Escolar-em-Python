# Documentação do Projeto: Sistema de Boletim Escolar em Python

## 1. Visão geral do projeto

Este projeto é um **sistema de boletim escolar simples em Python**, desenvolvido em terminal (CLI) para fins didáticos. O programa permite:

- cadastrar alunos por nome,
- cadastrar duas notas por aluno,
- validar que cada nota está entre 0 e 10,
- calcular a média aritmética das duas notas,
- indicar se o aluno está **aprovado** ou **reprovado** (critério: média maior ou igual a 6,0).

O sistema apresenta um menu interativo com quatro opções: cadastrar aluno, cadastrar nota, listar alunos e sair. [web:49][web:50]

---

## 2. Objetivos acadêmicos

O objetivo principal do projeto é **consolidar conceitos básicos de programação em Python**, incluindo:

- uso de **funções** para organizar o código em blocos reutilizáveis,
- **estruturas de controle** (`if`, `elif`, `else`, `while`, `for`),
- **tratamento de exceções** (`try / except`) para entradas inválidas,
- **estruturas de dados** básicas: listas e dicionários,
- construção de um **menu interativo em linha de comando** (terminal).

---

## 3. Funcionalidades implementadas

### 3.1. Cadastrar aluno

- Solicita o nome do aluno.
- Chama a função de cadastro de notas.
- Armazena nome e média em um dicionário dentro da lista `alunos`.

### 3.2. Cadastrar nota

- Lê duas notas como `float`.
- Garante que cada nota esteja no intervalo [0, 10], repetindo a pergunta se o valor estiver fora dessa faixa.
- Calcula a média e exibe:
  - a média com duas casas decimais,
  - mensagem de “APROVADO” ou “REPROVADO”.

### 3.3. Listar alunos

- Percorre a lista `alunos` e exibe:
  - nome do aluno,
  - média,
  - situação (aprovado ou reprovado)  
    para cada registro.

### 3.4. Sair do sistema

- Encerra o loop principal do programa quando o usuário escolhe a opção 4.

---

## 4. Estrutura do código

### 4.1. Variáveis e estrutura de dados

```python
alunos = []
```

- `alunos` é uma **lista** que contém **dicionários**,
- cada dicionário representa um aluno e possui chaves como `"nome"` e `"media"`.
- Essa estrutura facilita a leitura, escrita e listagem organizada dos dados. [web:34][web:37]

### 4.2. Funções principais

- `menu()`  
  Exibe as opções do sistema (1 – Cadastrar aluno, 2 – Cadastrar nota, 3 – Listar, 4 – Sair).

- `cadastrar_nome()`  
  Lê o nome do aluno como `str` e o retorna.

- `cadastrar_notas()`
  - Lê duas notas como `float`.
  - Usa `while` para garantir que cada nota seja `0 <= nota <= 10`.
  - Calcula a média entre as duas notas.
  - Exibe a média e a situação (aprovado ou reprovado).
  - Usa `try / except ValueError` para tratar entrada não numérica.

---

## 5. Validação de entrada

### 5.1. Tipo de dado

- Quando o usuário digita algo que não é número (por exemplo, `"abc"`), o `float(input(...))` gera `ValueError`.
- O `except ValueError` captura esse erro, imprime mensagem de erro e retorna `None`.

### 5.2. Faixa de valor

- Para cada nota, o código verifica com:

  ```python
  while nota < 0 or nota > 10:
      print("A nota deve ser entre 0 e 10.")
      nota = float(input("Digite a nota: "))
  ```

- Isso garante que o programa só aceite notas no intervalo [0, 10]. [web:41][web:43]

---

## 6. Conceitos teóricos aplicados

Durante o desenvolvimento, foram revisados e aplicados os seguintes conceitos de programação em Python:

- **Tipos de dados básicos**  
  Uso de `str`, `float` e `int` para armazenar nomes, notas e opções de menu. [web:20]

- **Funções e modularização**  
  Divisão do código em funções (`menu`, `cadastrar_nome`, `cadastrar_notas`) para facilitar leitura, teste e reutilização. [web:20]

- **Estruturas de controle**
  - `if / elif / else` para tratar cada opção do menu.
  - `while` para repetir a leitura de notas até que estejam na faixa permitida.
  - `for` para percorrer a lista `alunos` na opção “Listar”.

- **Tratamento de exceções**  
  Uso de `try / except` para capturar erros de tipo de dado, mantendo o programa estável ao usuário digitar valores inválidos. [web:5][web:7]

- **Estruturas de dados básicas**
  - **Listas** para armazenar múltiplos alunos.
  - **Dicionários** para representar cada aluno com chave semântica (`"nome"`, `"media"`). [web:34][web:37]

---

## 7. Limitações e possíveis extensões

### 7.1. Limitações atuais

- O sistema trabalha com **duas notas por aluno**, sem flexibilidade para número variável de provas.
- Os dados são armazenados apenas **em memória**; não há persistência em arquivo ou banco de dados.
- Não há opções avançadas de busca (por exemplo, buscar aluno por nome) ou ordenação (listar por média crescente/decrescente).

### 7.2. Possíveis extensões futuras

- **Persistência em arquivo**  
  Salvar e carregar a lista `alunos` em um arquivo `.txt` ou `.csv` ao iniciar/sair do programa. [web:13][web:51]

- **Busca e filtragem**
  - Adicionar opção de listar **apenas aprovados** ou **apenas reprovados**.
  - Adicionar busca por nome de aluno.

- **Estatísticas da turma**
  - Calcular média geral da turma.
  - Identificar maior e menor média. [web:33][web:31]

- **Interface melhorada**
  - Usar bibliotecas como `colorama` ou `rich` para colorir saídas no terminal.
  - Migrar para interface gráfica simples com `tkinter` ou similar, como estudo de GUI. [web:19][web:54]

---

## 8. Uso acadêmico e aprendizado

Este projeto pode ser utilizado como:

- **atividade prática de programação em Python**, focando em funções, estruturas de controle e tratamento de entrada.
- **estudo de caso de regra de negócio simples** (cálculo de média e aprovação/reprovação).
- **base para estudos de programação estruturada**, preparando o aluno para projetos mais complexos envolvendo arquivos, bancos de dados e interfaces gráficas. [web:38][web:53]

A documentação pode ser anexada a **trabalhos acadêmicos** ou **relatórios de aula**, explicando tanto o funcionamento do sistema quanto os conceitos de programação aplicados durante o desenvolvimento.
