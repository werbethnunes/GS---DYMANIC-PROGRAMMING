# FUTURALL - Sistema de Seleção de Candidatos

### Identificação do Grupo

-   **Turma:** 2ESS
-   **Alunos:**
    -   Bento Rangel - RM559124
    -   Thamiris Almeida - RM559155
    -   Werbeth Nunes - RM559067

------------------------------------------------------------------------

### Contexto

Dentro do tema **Future at Work**, criamos a **FUTURALL**,
uma plataforma fictícia voltada para processos modernos de trabalho.
Como parte dessa proposta, desenvolvemos um sistema simples que faz a
**seleção automática de candidatos**, simulando como ferramentas
tecnológicas podem apoiar decisões em empresas.

A ideia é mostrar, de forma prática, como diferentes perfis podem ser
comparados e priorizados de acordo com as exigências de cada vaga.

------------------------------------------------------------------------

### Descrição do Sistema

O programa analisa candidatos e vagas, calcula uma pontuação de
compatibilidade e gera uma lista final com os selecionados.

Cada candidato possui:

-   Nome
-   Conjunto de habilidades
-   Experiência

E cada vaga possui:

-   Skills desejadas
-   Peso da experiência
-   Nome da vaga

O código compara todos os candidatos com todas as vagas e escolhe os
mais compatíveis para cada uma.

------------------------------------------------------------------------

### Funcionamento

1.  O sistema compara o perfil de cada candidato com o que a vaga pede.
2.  Uma pontuação é calculada com base nas habilidades e na
    experiência.
3.  Os candidatos mais adequados são escolhidos automaticamente.
4.  A saída no terminal mostra algo assim:

```{=html}
    C4 (Clara) -> Analista Cloud  (score 8)
    C2 (Pietro) -> Backend Júnior  (score 4)
    C7 (Rafael) -> Front-end Júnior  (score 4)
    C1 (Amanda) -> Dados Júnior (score 3)
```
------------------------------------------------------------------------

### Vagas Criadas

-   Dados Júnior
-   Backend Júnior
-   Analista Cloud
-   Front-end Júnior

### Candidatos

Oito candidatos (C1 a C8) foram cadastrados, cada um com habilidades
diferentes.

------------------------------------------------------------------------

### Arquivo do Projeto

-   `futurall.py`

------------------------------------------------------------------------

### Execução

    python futurall.py

------------------------------------------------------------------------

### Global Solution - DYNAMIC PROGRAMMING

2º Ano - Engenharia de Software FIAP
