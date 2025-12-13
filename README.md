# A* Pathfinding Visualizer

Um visualizador baseado em Python para o algoritmo A* de busca de caminhos, utilizando `pygame`. Essa ferramenta permite visualizar em tempo real os passos do algoritmo A*, com a capacidade de interagir colocando paredes, definindo posições de início/fim e vendo o progresso da busca do algoritmo.

## Funcionalidades

- **Grade Interativa**: Use o mouse para colocar paredes, definir pontos de início e fim.
- **Visualização A\***: Acompanhe o processo de busca do algoritmo passo a passo.
- **Geração de Labirinto**: Gere labirintos aleatórios ou estruturas de labirinto usando o **algoritmo DFS**.
- **Função de Reset**: Redefina a grade e todos os parâmetros para uma nova busca.
- **Controle da Busca**: Inicie e pause a busca A*, coloque paredes e controle a grade por eventos de teclado e mouse.

## Requisitos

- Python 3.x
- Biblioteca `pygame` (pode ser instalada via `pip install pygame`)

## Instalação

1. Clone o repositório ou baixe os arquivos do projeto.
2. Instale as dependências:

    ```bash
    pip install pygame
    ```

3. Execute o visualizador:

    ```bash
    python main.py
    ```

## Controles

### Controles do Mouse

- **Clique Esquerdo (1)**: Defina a posição de início ou arraste para colocar paredes.
- **Clique Direito (3)**: Defina a posição de fim.
- **Arraste do Mouse**: Ao colocar paredes, segure e arraste para colocar múltiplas paredes.

### Controles de Teclado

- **`W`**: Alterna entre o modo de colocação de paredes. Clique com o botão esquerdo para colocar paredes ou definir a posição de início.
- **`R`**: Redefine a grade e limpa todas as paredes, posições de início e fim.
- **`SPACE`**: Gere um labirinto aleatório utilizando DFS e atualize a grade.
- **`A`**: Alterna a animação da busca A*. Inicia a busca A* e visualiza os passos do algoritmo.
- **`E`**: Gere paredes aleatórias na grade.
- **`Q`**: Sai do aplicativo.

## Como Funciona

- O algoritmo A* é acionado ao pressionar a tecla `A`. A busca será animada passo a passo, mostrando as listas de nós abertos e fechados, além do caminho final quando a busca for concluída.
- A grade pode ser redefinida a qualquer momento com a tecla `R`.
