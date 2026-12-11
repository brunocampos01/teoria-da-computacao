# Teoria da Computação
![License](https://img.shields.io/badge/Code%20License-MIT-blue.svg)
![UFSC](https://img.shields.io/badge/UFSC-Teoria_da_Computação-blue.svg)


## Theory of Computation
A teoria da computação é dividida em 3 partes:
- Teoria da computabilidade
- Teoria da complexidade
- Teoria dos autômatos e linguagens: usa técnica para reconhecer padrões, define gramáticas.


## Chomsky's Hierarchy

<img src="images/hierarquia.png" align="center" height=auto width=60%/>

<br/>

## Regular Languages
São as linguagens mais simples na Hierarquia de Chomsky.
<br/>
Exemplos:
- Analisador léxico
- Pesquisar por ocorrência de um padrão em uma palavra

### Regular Expressions
Expressão regular (ER) é outra forma de representar linguagens regulares.


## Context-Free Languages
São linguagens mais poderosas que as linguagens regulares.
<br/>
Exemplos:
- Analisador sintático
- Processador de texto

## Finite Automata
- É um modelo computacional que reconhece classes de linguagens regulares. Para fazer isso, só mantém o estado atual.

<img src="images/automato.png" align="center" height=auto width=40%/>

<br/>

#### Exemplo de AFD
<img src="images/afd.png" align="center" height=auto width=70%/>

<br/>

#### Exemplo de AFND
<img src="images/afnd.png" align="center" height=auto width=70%/>

<br/>

## Turing Machine
Alan Turing criou a _Turing Machine_ para compreender a computabilidade.

> Note: Computador quântico não invalida a tese de Church-Turing

#### Representation
<img src="images/turing_machine_def.png" align="center" height=auto width=50%/>

- Fita infinita é dividida em células
- Cabeçote lê e escreve símbolos na fita
- Cabeçote move para a esquerda e para a direita exatamente uma posição
- Cabeçote armazena um estado
- Células da fita contêm exatamente um símbolo
- Células não inicialmente preenchidas possuem um símbolo de vazio

#### Turing Machine Example
<img src="images/turing_machine.png" align="center" height=auto width=70%/>

<br/>

[Aqui](exercicios/mestrado/turing_machine/resolucao_maquina_turing.pdf) tem um exemplo de resolução de questões sobre _Turing Machine_.


## Pumping Lemma
O Pumping Lemma serve para provar que uma linguagem **não** é regular (ou não é livre de contexto). Ele não serve para provar que uma linguagem é regular.

## Repository Structure
```
conteudos/grad/        slides das aulas de Introdução à Informática (graduação)
conteudos/mestrado/    slides de Teoria da Computação (mestrado)
exercicios/grad/       listas de exercícios e soluções (graduação)
exercicios/mestrado/   listas, autômatos e máquinas de Turing (mestrado)
  automata/            autômatos finitos (.jff)
  turing_machine/      máquinas de Turing (.jff) e resoluções
  suffix-automata/     trabalho 1: Cellphone Typing com trie (Python e C++)
images/                figuras usadas neste README
```

## Usage
- Abrir os arquivos `.jff` (autômatos e máquinas de Turing) com o JFLAP, que está no repo:
  ```bash
  java -jar exercicios/mestrado/JFLAP7.1.jar
  ```
- Rodar o trabalho de Cellphone Typing (Python 3.8+):
  ```bash
  cd exercicios/mestrado/suffix-automata
  python cellphone_typing.py < input.txt
  python -m unittest cellphone_typing_tests
  ```
- Compilar a versão em C++:
  ```bash
  g++ -O2 -o suggest_letters suggest_letters.cpp
  ```

## References
- [1] Michael Sipser, Introduction to the Theory of Computation


---

<p  align="left">
	<br/>
	<a href="mailto:brunocampos01@gmail.com" target="_blank"><img src="https://raw.githubusercontent.com/brunocampos01/brunocampos01/main/images/email.png" width="30">
	</a>
	<a href="https://stackoverflow.com/users/8329698/bruno-campos" target="_blank"><img src="https://raw.githubusercontent.com/brunocampos01/brunocampos01/main/images/stackoverflow.png" width="30">
	</a>
	<a href="https://www.linkedin.com/in/brunocampos01" target="_blank"><img src="https://raw.githubusercontent.com/brunocampos01/brunocampos01/main/images/linkedin.png" width="30">
	</a>
	<a href="https://github.com/brunocampos01" target="_blank"><img src="https://raw.githubusercontent.com/brunocampos01/brunocampos01/main/images/github.png" width="30"></a>
	<a href="https://medium.com/@brunocampos01" target="_blank"><img src="https://raw.githubusercontent.com/brunocampos01/brunocampos01/main/images/medium.png" width="30">
	</a>
    <a rel="license" href="http://creativecommons.org/licenses/by-sa/4.0/"><img alt="Creative Commons License" style="border-width:0" src="https://i.creativecommons.org/l/by-sa/4.0/88x31.png" align="right" />
    </a>
    <br/>
</p>
